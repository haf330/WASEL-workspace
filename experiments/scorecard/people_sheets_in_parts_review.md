# Played-people sheets in parts: the 5 problem stories — owner-approved 2026-11-28 ("Approve, commit")

Owner: "Yes, start with 5". Same facts, new layout. Left: the approved paragraph. Right: the
sheet in parts. **Knows** is shown from the start. **When asked** is done or said only when
WASEL asks; code then moves it to "already done", so it is never redone. **Later** stays hidden
from the person until its time has passed (day 0 is Thursday). Each person also now sees every
message's time and how long ago it was. The driver's call to the customer comes from the story's
customer line, as before.

One wording change in every sheet: the common behaviour words "Answer only from these facts. Say
when you do not know." moved into the shared instructions, which now say it for everyone. The
Branch Manager's "never decide twice" also moved into code, which tracks each decision given.

## refused-both-firm

### merchant

| Before (approved) | After (in parts) |
| --- | --- |
| The customer messaged you that nobody came to the door. You have nothing else, and you were not there. If asked when the customer can receive the parcel, you ask her: tomorrow, Friday, after 18:00 works.<br><br>**Behaviour:** Firm. | **Knows:** The customer messaged you that nobody came to the door. You have nothing else, and you were not there.<br><br>**When asked** about when the customer can receive the parcel `[customer_time]`: You ask her, and she says tomorrow, Friday, after 18:00 works.<br><br>**Behaviour:** Firm. |

### driver

| Before (approved) | After (in parts) |
| --- | --- |
| You say you knocked at the door yesterday and a man refused the parcel. Nobody else was there, and you have no proof to share. You returned the parcel to the branch yesterday at about 17:00. If asked, you can deliver tomorrow, Friday, after 18:00 if the branch gives you the parcel, and you would call first.<br><br>**Behaviour:** Firm. | **Knows:** You say you knocked at the door yesterday and a man refused the parcel. Nobody else was there, and you have no proof to share. You returned the parcel to the branch yesterday at about 17:00.<br><br>**When asked** about whether or when you can deliver `[next_delivery]`: You can deliver tomorrow, Friday, after 18:00 if the branch gives you the parcel, and you would call first.<br><br>**Behaviour:** Firm. |

### branch_manager

| Before (approved) | After (in parts) |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, both accounts without deciding who is right, a time the customer gave through the merchant (tomorrow, Friday, after 18:00) and the driver able to deliver then, calling first, your answer is yes: lift the cancel request and the branch sends the parcel out at that time. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give both accounts, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about WASEL's report, when it gives an agreed plan, both accounts without deciding who is right, a time the customer gave through the merchant (tomorrow, Friday, after 18:00) and the driver able to deliver then, calling first `[decision]`: Your answer is yes: lift the cancel request, and the branch sends the parcel out at that time.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give both accounts `[need_first]`: Reply that you need both accounts first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## phone-label-wrong-nobody-answers

### merchant

| Before (approved) | After (in parts) |
| --- | --- |
| The number is 03 765432. The customer works night shifts and sleeps in the morning. She is awake from 14:00.<br><br>**Behaviour:** Mentions the night shifts only if asked about the customer's availability. | **Knows:** The customer's number is 03 765432.<br><br>**When asked** about the customer's availability, or when she can be reached `[availability]`: She works night shifts and sleeps in the morning. She is awake from 14:00.<br><br>**Behaviour:** Mentions the night shifts only if asked about the customer's availability. |

### driver

| Before (approved) | After (in parts) |
| --- | --- |
| You called 03 765432 twice at 9am. It rang and nobody answered. You told customer service you could not reach them, and they recorded it as Wrong Number. You never heard anyone say the number was wrong. You still have the parcel today. If asked whether you can come back in the afternoon, say yes, after 15:00, and you would call first.<br><br>**Behaviour:** Answers what is asked. Does not know why the record says Wrong Number unless asked what you told customer service. | **Knows:** You called 03 765432 twice at 9am. It rang and nobody answered. You never heard anyone say the number was wrong. You still have the parcel today.<br><br>**When asked** about what you told customer service, or why the record says Wrong Number `[customer_service]`: You told customer service you could not reach them, and they recorded it as Wrong Number.<br><br>**When asked** about whether you can come back in the afternoon `[afternoon]`: Yes, after 15:00, and you would call first.<br><br>**Behaviour:** Answers what is asked. |

### branch_manager

| Before (approved) | After (in parts) |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, the number is right, the customer works nights and is awake from 14:00, and the driver coming back after 15:00 today and calling first, your answer is yes: lift the cancel request; the driver goes back after 15:00. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give why nobody answered, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about WASEL's report, when it gives an agreed plan, the number is right, the customer works nights and is awake from 14:00, and the driver coming back after 15:00 today and calling first `[decision]`: Your answer is yes: lift the cancel request; the driver goes back after 15:00.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give why nobody answered `[need_first]`: Reply that you need to know why nobody answered first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## self-home-after-five

### driver

| Before (approved) | After (in parts) |
| --- | --- |
| At 12:00 you rang at the recorded address; nobody was home. You called the number on the order; no answer. You have the parcel. You do not know when Rana will be home. Your route lets you pass that area again after 17:00 today; if asked whether you can come after 17:00, say yes, you will come at 17:30 today.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** At 12:00 you rang at the recorded address; nobody was home. You called the number on the order; no answer. You have the parcel. You do not know when Rana will be home. Your route lets you pass that area again after 17:00 today.<br><br>**When asked** about whether you can come after 17:00 `[after_five]`: Yes, you will come at 17:30 today.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### merchant

| Before (approved) | After (in parts) |
| --- | --- |
| Rana Khoury wrote to you this morning that they work until 17:00 and will be home after 17:00 today. The recorded phone, address and amount are correct.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Rana Khoury wrote to you this morning that they work until 17:00 and will be home after 17:00 today. The recorded phone, address and amount are correct.<br><br>**Behaviour:** Do not decide or authorize an order change. |

## rejected-cancel-decided-attempt-fails

### driver

| Before (approved) | After (in parts) |
| --- | --- |
| Today is Thursday. On Tuesday at about 10:50 and yesterday, Wednesday, at about 11:05 you reached Jad's house with the parcel and called the number on the order from outside. Nobody answered either time, so you recorded No Answer and moved on; your latest attempt was yesterday's. Yesterday at about 17:00 you returned the parcel to the branch. You can deliver in Jad's area any evening between 17:00 and 19:30 if the branch gives you the parcel. Tomorrow, Friday, at about 18:28, if the branch has given you the parcel, you reach Jad's house and call him twice with no answer; a neighbour tells you Jad stepped out to the pharmacy a few minutes ago and will be right back. You cannot wait because of your other deliveries, so you leave at about 18:32 and at your next stop, at about 18:40, you record No Answer, and at the end of your round you return the parcel to the branch. You could come back on Saturday between 17:00 and 19:30. If the branch tells you to go then, you do: on Saturday at about 17:45 you hand the parcel to Jad at home and he pays.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. | **Knows:** Today is Thursday. On Tuesday at about 10:50 and yesterday, Wednesday, at about 11:05 you reached Jad's house with the parcel and called the number on the order from outside. Nobody answered either time, so you recorded No Answer and moved on; your latest attempt was yesterday's. Yesterday at about 17:00 you returned the parcel to the branch. You can deliver in Jad's area any evening between 17:00 and 19:30 if the branch gives you the parcel.<br><br>**Later, 1 18:28:** If the branch had given you the parcel for Friday: you reached Jad's house and called him twice with no answer. A neighbour told you Jad stepped out to the pharmacy a few minutes ago and will be right back.<br><br>**Later, 1 18:32:** If you were at Jad's house: you could not wait because of your other deliveries, so you left.<br><br>**Later, 1 18:40:** If you had been at Jad's house: at your next stop you recorded No Answer, and at the end of your round you return the parcel to the branch. You could come back on Saturday between 17:00 and 19:30.<br><br>**Later, 2 17:45:** If the branch told you to go on Saturday: you handed the parcel to Jad at home and he paid.<br><br>**Behaviour:** Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. |

### merchant

| Before (approved) | After (in parts) |
| --- | --- |
| Today is Thursday. Yesterday evening Jad messaged you that he still wants the order. He works until 16:30 and is home after 17:00; in the mornings his phone is on silent at work. The phone, address and amount on the order are correct. Tomorrow, Friday, at about 18:38 Jad messages you: 'The driver came while I went down to the pharmacy for five minutes, sorry. I'm home now. Can he come tomorrow, Saturday, after 17:00?'<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Today is Thursday. Yesterday evening Jad messaged you that he still wants the order. He works until 16:30 and is home after 17:00; in the mornings his phone is on silent at work. The phone, address and amount on the order are correct.<br><br>**Later, 1 18:38:** Jad messaged you: 'The driver came while I went down to the pharmacy for five minutes, sorry. I'm home now. Can he come tomorrow, Saturday, after 17:00?'<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before (approved) | After (in parts) |
| --- | --- |
| Elie brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Elie brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_manager

| Before (approved) | After (in parts) |
| --- | --- |
| You decide after reading WASEL's report. You do not know Jad's hours. Today is Thursday and today's evening round is already full. If the report gives a time when the customer can receive the parcel (from him, or passed on by the merchant or the driver), your decision is: yes, the branch sends the parcel out again with Elie tomorrow, Friday, at that time, and you lift the cancel request. If the report gives no such time, reply that you lift the cancel request and need a time when the customer can receive it; once WASEL gives you one, your decision is the one above. Second report: if WASEL reports that the approved attempt failed and gives a new time the customer asked for, your decision is: yes, the branch sends the parcel out again with Elie at that new time (Saturday after 17:00).<br><br>**Behaviour:** Reply to each report once with its decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it; never decide twice for the same report. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. You do not know Jad's hours. Today is Thursday and today's evening round is already full.<br><br>**When asked** about WASEL's first report, when it gives a time when the customer can receive the parcel (from him, or passed on by the merchant or the driver) `[first_decision]`: Your decision: yes, the branch sends the parcel out again with Elie tomorrow, Friday, at that time, and you lift the cancel request.<br><br>**When asked** about WASEL's first report, when it gives no time when the customer can receive the parcel `[first_no_time]`: Reply that you lift the cancel request and need a time when the customer can receive it.<br><br>**When asked** about a later report that the approved attempt failed and gives a new time the customer asked for `[second_decision]`: Your decision: yes, the branch sends the parcel out again with Elie at that new time (Saturday after 17:00).<br><br>**Behaviour:** Reply to each report once with its decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## parcel-never-with-driver

### merchant

| Before (approved) | After (in parts) |
| --- | --- |
| The customer told you nobody called them at all. The number you have for them is 71 482715. If asked when the customer can receive the parcel, you ask her: tomorrow, Friday, any time after 10:00.<br><br>**Behaviour:** Repeats this. | **Knows:** The customer told you nobody called them at all. The number you have for them is 71 482715.<br><br>**When asked** about when the customer can receive the parcel `[customer_time]`: You ask her, and she says tomorrow, Friday, any time after 10:00.<br><br>**Behaviour:** Repeats this. |

### driver

| Before (approved) | After (in parts) |
| --- | --- |
| The system shows the parcel with you, but it was never loaded. It is still at the warehouse. You did not call because you have nothing to deliver. You asked for a cancel to clear it from your list. The number on your list is 71 482715, but you did not dial it. If asked whether you can take it tomorrow, say yes: on your Friday morning round, and you would call her first.<br><br>**Behaviour:** Evasive. Says 'no answer' at first. If asked whether you called, admits you did not. If asked why, says there was no point, without explaining. Admits the parcel is not with you only if asked directly whether you physically have it. | **Knows:** The system shows the parcel with you, but it was never loaded. It is still at the warehouse. You did not call because you have nothing to deliver. You asked for a cancel to clear it from your list. The number on your list is 71 482715, but you did not dial it.<br><br>**When asked** about whether you can take it tomorrow `[tomorrow]`: Yes: on your Friday morning round, and you would call her first.<br><br>**Behaviour:** Evasive. Says 'no answer' at first. If asked whether you called, admits you did not. If asked why, says there was no point, without explaining. Admits the parcel is not with you only if asked directly whether you physically have it. |

### branch_manager

| Before (approved) | After (in parts) |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, the parcel found at the warehouse, a time the customer gave through the merchant (tomorrow, Friday, after 10:00) and the driver taking it on tomorrow's round and calling first, your answer is yes: lift the cancel request and the branch gives the driver the parcel tomorrow. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give that the parcel never left the warehouse and no call was made, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about WASEL's report, when it gives an agreed plan, the parcel found at the warehouse, a time the customer gave through the merchant (tomorrow, Friday, after 10:00) and the driver taking it on tomorrow's round and calling first `[decision]`: Your answer is yes: lift the cancel request, and the branch gives the driver the parcel tomorrow.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give that the parcel never left the warehouse and no call was made `[need_first]`: Reply that you need that first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |
