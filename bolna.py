#!/usr/bin/env python3
"""Small helper for the Airtel agent. Keys are read from .env and never printed.

python3 bolna.py me              key check and balance
python3 bolna.py get ID          show an agent, with secrets hidden
python3 bolna.py push            create the agent, or update it if agent/agent_id.txt exists
"""
import json, pathlib, sys, urllib.error, urllib.request
ROOT = pathlib.Path(__file__).parent
API = "https://api.bolna.ai"

def env():
    out = {}
    for line in (ROOT / ".env").read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().strip("'\"")
    n = "".join(c for c in out.get("TRANSFER_NUMBER", "") if c.isdigit())
    if len(n) == 10:
        n = "91" + n
    if n:
        out["TRANSFER_NUMBER"] = "+" + n
    return out

ENV = env()

def hide(text):
    for k, v in ENV.items():
        if len(v) > 5:
            text = text.replace(v, "${" + k + "}")
    return text

def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + ENV["BOLNA_API_KEY"], "Content-Type": "application/json", "User-Agent": "airtel-agent-script"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(hide(f"{method} {path} failed {e.code}: {e.read().decode()[:1500]}"))

def body():
    a = ROOT / "agent"
    cfg = json.loads((a / "config.json").read_text())
    prompt = (a / "prompt.md").read_text()
    task = cfg["task"]
    task["task_config"]["call_cancellation_prompt"] = (a / "hangup.md").read_text()
    tools, params = [], {}
    for f in ("verify_account", "check_outage", "run_line_test", "raise_ticket", "transfer_call"):
        t = json.loads((a / "tools" / (f + ".json")).read_text())
        params[t["name"]] = t.pop("value")
        tools.append(t)
    task["tools_config"]["api_tools"] = {"tools": tools, "tools_params": params}
    for lang in task["tools_config"]["multilingual_config"]["languages"].values():
        lang["system_prompt"] = prompt
    full = {"agent_config": {"agent_name": cfg["agent_name"], "agent_welcome_message": (a / "welcome.txt").read_text().strip(), "tasks": [task]},
            "agent_prompts": {"task_1": {"system_prompt": prompt}}}
    text = json.dumps(full)
    for k in ("CLASS_KEY", "TRANSFER_NUMBER"):
        if not ENV.get(k):
            sys.exit(k + " is empty in .env")
        text = text.replace("${" + k + "}", ENV[k])
    return json.loads(text)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "me":
        me = call("GET", "/user/me")
        print({k: me[k] for k in ("wallet", "concurrency") if k in me} or list(me))
    elif cmd == "get":
        print(hide(json.dumps(call("GET", "/v2/agent/" + sys.argv[2]), indent=1, ensure_ascii=False)))
    elif cmd == "push":
        idf = ROOT / "agent" / "agent_id.txt"
        if idf.exists():
            call("PUT", "/v2/agent/" + idf.read_text().strip(), body())
            print("updated", idf.read_text().strip())
        else:
            r = call("POST", "/v2/agent", body())
            idf.write_text(r["agent_id"] + "\n")
            print("created", r["agent_id"])
    else:
        print(__doc__)
