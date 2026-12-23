# Airtel internet support: a voice agent

Shreya Malu, Section B, MRS 4, 23 December 2026

Asha answers "my internet is not working" calls in English and Hindi. She checks who is calling, finds the cause, and raises a ticket only after a clear yes. If someone asks for a person, or a check fails twice, she gives a short summary, says she is transferring the call, and the call ends by itself.

- **Bolna agent ID:** `f99f049c-f3c5-42cb-802f-fb1c8103385c`
- **Call link:** https://shreyamalu-eng.github.io/mrs4-voice-agent-/
- **Recording:** [70 seconds](docs/demo-call-60s.m4a) (starts after the greeting, long pauses shortened, line noise removed) and the [full call](docs/demo-call-full.m4a)
- **Deck:** [submit/airtel-deck.pptx](submit/airtel-deck.pptx)
- **Voice call transcripts and speed:** [submit/voice-tests.md](submit/voice-tests.md)
- **Test set and results:** [submit/eval-set.csv](submit/eval-set.csv)

## How a call works

```mermaid
flowchart TD
  A[Greet, say it is an AI] --> B[verify_account: mobile + last 4 digits]
  B -->|fails twice| H[Share nothing. Summary, transfer line, call ends]
  B -->|data left is 0| D[Say data is used up and the plan date, offer a billing ticket]
  B -->|data left| C[check_outage by pincode]
  C -->|outage| E[Say the cause and fix time]
  C -->|no outage| F[run_line_test]
  F --> G[Self-fix step]
  G -->|fixed| Z[Close the call]
  G -->|still down| I[Read the summary, ask for a clear yes]
  I -->|yes| J[raise_ticket, read the ID slowly]
  I -->|no| K[No ticket]
  J --> Z
```

## Parts

| Part | Choice |
|---|---|
| Speech to text | Soniox v6, listening for Hindi and English together |
| Language model | Gemma 4 26B, temperature 0.2 |
| Text to speech | ElevenLabs Turbo v2.5 |
| Tools | [verify_account](agent/tools/verify_account.json), [check_outage](agent/tools/check_outage.json), [run_line_test](agent/tools/run_line_test.json), [raise_ticket](agent/tools/raise_ticket.json) |

Prompt: [agent/prompt.md](agent/prompt.md). Settings: [agent/config.json](agent/config.json).

I first picked GPT-4.1 mini, but it stops working on 31 December 2026. GPT-5.4 mini said some replies twice. Gemma did not, and it costs less.

## Run it

Put `BOLNA_API_KEY` and `CLASS_KEY` in a file called `.env`. It is never uploaded. Then run `python3 bolna.py push`.

## Known limits

- The transfer is spoken only, as the class update asked. Asha says she is transferring, then the call ends. Nobody is connected.
- Voice tests used a computer voice. Real accents and noise are not tested yet.
- The support API is a class sandbox. Tickets are not saved.
