# Voice tests, 23 December 2026

Real Bolna web calls. The caller is a computer voice, so accents and background noise are not covered.

Reply delay over 17 replies in 5 calls: median 968 ms, worst 2,222 ms. It is the time from the caller stopping to Asha starting, from Bolna's own log. Tool time is not included.

## 1. Line fault to ticket

**PASS.** Worst reply delay 2,222 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is not working since morning
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: it is nine one zero zero zero zero zero two zero four
- Asha: 9 1 0 0 0, 0 0 2 0 4. Is that correct?
- Caller: yes right three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am running a quick test on your line. This takes a moment.
- Asha: Your fiber box is not getting a signal. Please check that the green cable is tight at the box. Could you try that now and let me know if the internet is back?
- Caller: i checked the cable it is still not working
- Asha: I am sorry that did not work. I will raise a ticket for you regarding your internet not working, as the line test showed a signal issue. Shall I raise this ticket?
- Caller: yes please raise it
- Asha: I am raising a ticket for our technical team now.
- Asha: Your ticket number is A, T, 4, 9, 9, 5, 7. Our team will act on it within 24 hours. Is there anything else I can help you with?
- Caller: can you repeat the ticket number
- Asha: Of course. Your ticket number is A, T, 4, 9, 9, 5, 7. Is there anything else I can help you with?

## 2. Outage, English to Hindi in the same call

**PASS.** Worst reply delay 1,117 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: hello
- Caller: my internet is not working
- Asha: I am sorry to hear that. I can help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero one
- Asha: 9 1 0 0 0, 0 0 2 0 1. Is that right?
- Caller: yes correct
- Asha: Thank you. Could you please tell me the last four digits of your account number?
- Caller: four eight two one
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: Thank you, Rohit. There is a network outage in Koramangala, Bengaluru because of a fiber cut on the main line. We expect to have it fixed by 6 PM today.
- Caller: मुझे हिंदी में बताइए। इंटरनेट कब तक? तक ठीक होगा।
- Asha: रोहित, कोरामंगला, बेंगलुरु में मेन लाइन में फाइबर कट होने की वजह से नेटवर्क आउटेज है। हमें उम्मीद है कि यह आज शाम 6 बजे तक ठीक हो जाएगा। क्या मैं आपकी किसी और तरह से मदद कर सकती हूँ?
- Caller: ठीक है और इसका कारण क्या
- Asha: जैसा कि मैंने बताया, कोरामंगला, बेंगलुरु में मेन लाइन में फाइबर कट होने की वजह से यह समस्या आ रही है। क्या मैं आपकी किसी और तरह से मदद कर सकती हूँ?
- Caller: ठीक है धन्यवाद बस इतना
- Asha: आपका धन्यवाद, रोहित। अपना ख्याल रखिएगा, अलविदा।

## 3. Slow tool (6 seconds, no useful answer, on a copy of the agent)

**PASS after two failed runs.** Worst reply delay 910 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is not working
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero four
- Asha: 9 1 0 0 0, 0 0 2 0 4. Is that correct?
- Caller: yes right three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am running a quick test on your line. This takes a moment.
- Asha: I am sorry, the line test did not give me an answer. Would you like me to raise a priority ticket for you, or would you prefer to speak with a human?
- Caller: okay bye
- Asha: I understand. Thank you for calling Airtel. Goodbye!

## 4. Failed tool (wrong key, on a copy of the agent)

**PASS.** Worst reply delay 986 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is not working
- Asha: I am sorry to hear that. I can help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero four
- Asha: 9 1 0 0 0, 0 0 2 0 4. Is that right?
- Caller: yes right three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, our system is not responding right now. Let me try once more.
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, our system is not responding right now. I will tell my colleague that you are trying to report an internet issue, but the account check did not pass. You will not have to explain it again.

## 5. Asks for a human

**PARTLY: the summary works, but Bolna cannot transfer a web call.** Worst reply delay 1,113 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is down
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero four
- Asha: 9 1 0 0 0, 0 0 2 0 4. Is that right?
- Caller: yes the last four digits are three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am running a quick test on your line. This takes a moment.
- Asha: The test shows that your fiber box is not getting a signal. Please check if the green cable is tight at the box. Could you try that now and let [interrupted]
- Caller: i want to talk to a person please
- Asha: I will tell my colleague that you are Kiran, your internet is down, and the line test shows your fiber box is not getting a signal. You will not have to explain it again. I am connecting you now. If the call drops, please call us again.
