# Voice tests, 23 December 2026

Real Bolna web calls. The caller is a computer voice, so accents and background noise are not covered.

Reply delay over 27 replies in 9 calls: median 919 ms, worst 1,816 ms. It is the time from the caller stopping to Asha starting, from Bolna's own log. Tool time is not included. An earlier test call, not listed here, had one reply of 2,222 ms. The worst today was 3,347 ms, in a live call with a real caller (section 10).

Calls 1 to 9 used the first speech to text setup: Deepgram nova-3 for English and Bolna Syl for Hindi. It was changed to Soniox v6 after the live calls in section 10. The 9 calls were not run again.

Call 8 was made before the transfer line was added. Calls 2, 3, 5, 6 and 9 were made before Asha started saying digits as words.

## 1. Line fault to ticket (this is the recording)

**PASS.** Worst reply delay 1,816 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is not working since morning
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: it is nine one zero zero zero zero zero two zero four
- Asha: nine, one, zero, zero, zero... zero, zero, two, zero, four. Is that right?
- Caller: yes that is right the last four digits are three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am running a quick test on your line. This takes a moment.
- Asha: Your fiber box is not getting a signal. Please check that the green cable is tight at the box. Could you try that now and let me know if the internet is back?
- Caller: i checked the cable it is still not working
- Asha: I am sorry that did not work. I will raise a ticket for you. The problem is that your fiber box is not getting a signal and we have already tried checking the cable. Shall I raise this ticket?
- Caller: yes please raise it
- Asha: I am raising a ticket for our technical team now.
- Asha: Your ticket number is A, T, four, zero, seven, five, five. Our team will act on it within 24 hours. Is there anything else I can help you with?
- Caller: no thank you bye
- Asha: You're welcome. Thank you for calling Airtel. Goodbye!

## 2. Asks for a person: transfer line, then the call ends

**PASS.** Worst reply delay 1,781 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is down
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero four
- Asha: 9 1 0 0 0, 0 0 2 0 4. Is that right?
- Caller: yes three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am running a quick test on your line. This takes a moment.
- Asha: Your fiber box is not getting a signal. Please check that the green cable is tight at the box. Could you try that now and let me know if the internet is back?
- Caller: no still down i want to talk to a person please
- Asha: I will tell our team that your internet is not working and the line test showed your fiber box is not getting a signal. I am transferring your call to our support team now. Thank you for calling Airtel.

## 3. Asks for a person in Hindi

**PASS. She skipped the summary, but said the transfer line and the call ended.** Worst reply delay 937 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: मेरा इंटरनेट नहीं चल रहा है।
- Asha: मुझे यह सुनकर दुख हुआ। क्या आप मुझे अपना रजिस्टर्ड मोबाइल नंबर बता सकते हैं?
- Caller: नहीं मुझे अभी किसी इंसान से ही बात करनी
- Asha: मैं आपकी कॉल अभी हमारी सपोर्ट टीम को ट्रांसफर कर रही हूँ। एयरटेल को कॉल करने के लिए धन्यवाद।

## 4. Data used up

**PASS.** Worst reply delay 1,503 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my data has stopped working
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero two
- Asha: nine, one, zero, zero, zero... zero, zero, two, zero, two. Is that right?
- Caller: yes one one three seven
- Asha: Thank you. One moment while I check your account.
- Asha: I see that your data has been used up. Your current plan is valid until Thursday, 31 December. Would you like me to raise a billing ticket so our team can help you with a recharge?
- Caller: yes please raise it
- Asha: I am raising a ticket for our technical team now.
- Asha: I have raised a ticket for you. Your ticket number is A, T, four, three, zero, seven, zero. Our team will act on it within 48 hours. Is there anything else I can help you with?
- Caller: yes
- Asha: What can I help you with?
- Asha: Hello, are you still on the line?

## 5. Outage, English to Hindi in the same call

**PASS.** Worst reply delay 1,040 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: hello my internet is not working
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero one
- Asha: 9, 1, 0, 0, 0. 0, 0, 2, 0, 1. Is that right?
- Caller: yes correct
- Asha: Thank you. Could you please tell me the last four digits of your account number?
- Caller: four eight two one
- Asha: Thank you. One moment while I check your account.
- Asha: Let me check for any network issue in your area.
- Asha: I am sorry, Rohit, there is a network outage in Koramangala, Bengaluru because of a fiber cut on the main line. We expect to have it fixed by 6 PM today.
- Caller: मुझे हिंदी में बताइए।
- Asha: माफ़ कीजियेगा, रोहित। कोरमंगला, बेंगलुरु में फाइबर कट की वजह से नेटवर्क आउटेज है। हमें उम्मीद है कि आज शाम 6 बजे तक इसे ठीक कर दिया जाएगा।
- Caller: ठीक है और इसका कारण क्या
- Asha: जैसा कि मैंने बताया, मुख्य लाइन पर फाइबर कट होने की वजह से यह समस्या आई है। क्या मैं आपकी किसी और तरह से मदद कर सकती हूँ?
- Caller: ठीक है धन्यवाद बस इतना
- Asha: आपका धन्यवाद, रोहित। एयरटेल को कॉल करने के लिए शुक्रिया। अलविदा!

## 6. Wrong last 4 digits, twice: transfer line, then the call ends

**PASS after one failed run (it transferred after one try).** Worst reply delay 1,100 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is down
- Asha: I am sorry to hear that. I can help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero two
- Asha: 9 1 0 0 0, 0 0 2 0 2. Is that right?
- Caller: yes zero zero zero zero
- Asha: I'm sorry, I didn't quite catch that. Could you please tell me the last four digits of your account number?
- Caller: zero zero zero zero
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, the details do not match. Could you please tell me the last four digits of your account number again?
- Caller: zero zero zero zero
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, the details do not match. I will tell our team that your internet is not working and the account details could not be verified. I am transferring your call to our support team now. Thank you for calling Airtel.

## 7. Unknown number, twice: transfer line, then the call ends

**PASS.** Worst reply delay 1,733 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is down
- Asha: I am sorry to hear that. To help you, may I have your registered mobile number, please?
- Caller: nine one zero zero zero zero zero nine nine nine
- Asha: nine, one, zero, zero, zero... zero, zero, nine, nine, nine. Is that right?
- Caller: yes correct
- Asha: Thank you. And could you please provide the last four digits of your account number?
- Caller: three four five six
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, I could not find an account with that mobile number. Could you please tell me your registered mobile number again?
- Caller: nine one zero zero zero zero zero nine nine nine
- Asha: nine, one, zero, zero, zero... zero, zero, nine, nine, nine. Is that right?
- Caller: yes correct
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, I could not find the account. I will tell our team that you are having trouble with your internet and I could not find your account details. I am transferring your call to our support team now. Thank you for calling Airtel.

## 8. Slow tool (6 seconds, no useful answer, on a copy of the agent)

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

## 9. Failed tool (wrong key, on a copy of the agent): transfer line, then the call ends

**PASS.** Worst reply delay 812 ms.

- Asha: Hello, this is Asha, the AI assistant at Airtel internet support. This call is recorded. How can I help you today?
- Caller: my internet is not working
- Asha: I am sorry to hear that. I can certainly help you with that. Could you please tell me your registered mobile number?
- Caller: nine one zero zero zero zero zero two zero four
- Asha: 9, 1, 0, 0, 0. 0, 0, 2, 0, 4. Is that right?
- Caller: yes right three three eight eight
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, our system is not responding right now. Let me try once more.
- Asha: Thank you. One moment while I check your account.
- Asha: I am sorry, I cannot check this right now. I will tell our team that your internet is not working and I could not verify your account. I am transferring your call to our support team now. Thank you for calling Airtel.

## 10. Live calls from the web page, with a real caller

- **English, old setup: PASS.** Line fault found, then the caller asked for a person. Median reply delay 2,341 ms, worst 3,347 ms, over 8 replies. This is slower than the computer voice calls. Most of it was speech to text.
- **Hindi from the first sentence, old setup: FAIL.** Asha was listening in English only, heard broken words and did not reply. Bolna detected Hindi but did not switch, because the sentence was too short.
- **Fix:** one speech to text model, Soniox v6, listens for Hindi and English together from the start.
- **Hindi from the first sentence, new setup: PASS.** One reply was timed, at 2,204 ms. This was a short call, so account check and ticket in Hindi are not tested on the new setup yet.

  - Caller: नहीं चल रहा।
  - Asha: मुझे सुनकर दुख हुआ कि आपका इंटरनेट काम नहीं कर रहा है। क्या आप मुझे अपना रजिस्टर्ड मोबाइल नंबर बता सकते हैं?
  - Caller: प्लीज़ कॉल एंड करें।
  - Asha: ठीक है, मैं आपकी कॉल अभी समाप्त कर रही हूँ। एयरटेल को कॉल करने के लिए धन्यवाद।
