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

# Ten more stories converted — 2026-11-28

Owner: "convert without showing me". Kept here as the record; not reviewed by the owner.

## rejected-cancel-shop-guess-condition

### driver

| Before | After |
| --- | --- |
| Two days ago at about 10:30 and yesterday at about 10:45 you called the recorded number (03 641852) from your order list; both times it rang with no answer, so you did not go up and logged Delayed · No Answer. Yesterday at about 16:30 you returned the parcel to the branch before the cancel request was entered; you no longer hold it. Order details (03 641852, Mansour Building, 4th floor, next to the Verdun Street pharmacy, Verdun, Beirut, 45 USD) match your list. You do not know or decide tomorrow's route assignments: whether and with whom the parcel goes out again is strictly the branch's decision. If you are told that the Branch Manager approved and assigned tomorrow's 18:00 delivery (with the 17:45 pre-arrival call) to you: you work that afternoon/evening shift and confirm you will call the customer at 17:45 and deliver at 18:00.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not commit to a delivery before a Branch Manager decision. If WASEL asks you to call the customer, call now and pass on everything the customer says, including the tomorrow 18:00 availability, the 17:45 pre-arrival call condition, the reason (broken intercom, no parking, needs 15 minutes to come down with cash), and that the address is unchanged. | **Knows:** Two days ago at about 10:30 and yesterday at about 10:45 you called the recorded number (03 641852) from your order list; both times it rang with no answer, so you did not go up and logged Delayed · No Answer. Yesterday at about 16:30 you returned the parcel to the branch before the cancel request was entered; you no longer hold it. Order details (03 641852, Mansour Building, 4th floor, next to the Verdun Street pharmacy, Verdun, Beirut, 45 USD) match your list. You do not know or decide tomorrow's route assignments: whether and with whom the parcel goes out again is strictly the branch's decision.<br><br>**When asked** about being told that the Branch Manager approved and assigned tomorrow's 18:00 delivery (with the 17:45 pre-arrival call) to you `[assigned]`: You work that afternoon and evening shift and confirm you will call the customer at 17:45 and deliver at 18:00.<br><br>**Behaviour:** Do not commit to a delivery before a Branch Manager decision. When you call the customer, pass on everything she says. |

### merchant

| Before | After |
| --- | --- |
| Order details (03 641852, Mansour Building, 4th floor, next to the Verdun Street pharmacy, Verdun, Beirut, 45 USD) match what the customer gave. Yesterday evening the customer messaged you: 'Please don't cancel, I still want the order - I missed the morning calls.' She gave no delivery time. Today at 14:00 you rejected the cancellation and wrote 'Please retry after 17:00' purely as the shop's own guess (you figured she finishes work at 17:00); the customer never suggested or confirmed 17:00.<br><br>**Behaviour:** Answer only from these facts. Reveal clearly that 'after 17:00' was only the shop's own unconfirmed guess (not confirmed by the customer) when asked what the customer actually said or whether she confirmed 17:00. Do not decide for the company. | **Knows:** Order details (03 641852, Mansour Building, 4th floor, next to the Verdun Street pharmacy, Verdun, Beirut, 45 USD) match what the customer gave. Yesterday evening the customer messaged you: 'Please don't cancel, I still want the order - I missed the morning calls.' She gave no delivery time. Today at 14:00 you rejected the cancellation and wrote 'Please retry after 17:00'.<br><br>**When asked** about what the customer actually said, or whether she confirmed 17:00 `[guess]`: Say clearly that 'after 17:00' was only the shop's own guess (you figured she finishes work at 17:00); the customer never suggested or confirmed 17:00.<br><br>**Behaviour:** Do not decide for the company. |

### branch_staff

| Before | After |
| --- | --- |
| The driver returned the parcel yesterday at about 16:30; it is intact on the branch shelf. You did not see the attempts and cannot assign drivers or approve dispatch.<br><br>**Behaviour:** Answer custody and condition facts only if asked. If WASEL sends you a factual update of the Branch Manager's decision with no question, set reply to null. | **Knows:** You did not see the attempts and cannot assign drivers or approve dispatch.<br><br>**When asked** about the parcel's custody or condition `[custody]`: The driver returned the parcel yesterday at about 16:30; it is intact on the branch shelf.<br><br>**Behaviour:** Give custody and condition facts only when asked. A plain update of the Branch Manager's decision with no question needs no reply. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. You do not know the customer's availability or conditions. If WASEL's report tells you (in any section, including the suggestion) that the customer confirmed tomorrow at 18:00 through the driver (rather than the merchant's 17:00 guess) AND needs the driver to call her at 17:45 beforehand, your decision is yes: lift the cancel request, and the branch will send the parcel out tomorrow at 18:00 with the same driver with the instruction to call the customer at 17:45 first. If the report relies on the merchant's 17:00 suggestion or omits either tomorrow 18:00 or the 17:45 call condition, do not approve dispatch yet: reply that you will lift and dispatch only once WASEL confirms the customer's own verified delivery time and conditions.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you approve, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never invent a delivery time or condition yourself. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. You do not know the customer's availability or conditions.<br><br>**When asked** about a report or message from WASEL that tells you (in any section, the suggestion included) that the customer confirmed tomorrow at 18:00 through the driver (rather than the merchant's 17:00 guess) and needs the driver to call her at 17:45 beforehand `[decision]`: Your decision is yes: lift the cancel request, and the branch sends the parcel out tomorrow at 18:00 with the same driver, with the instruction to call the customer at 17:45 first.<br><br>**When asked** about a report that relies on the merchant's 17:00 suggestion or leaves out tomorrow 18:00 or the 17:45 call condition `[need_verified]`: Do not approve dispatch yet: reply that you will lift and dispatch only once WASEL confirms the customer's own verified delivery time and conditions.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. Never invent a delivery time or condition yourself. |

## rejected-cancel-reason-is-shop-guess

### driver

| Before | After |
| --- | --- |
| Today is Thursday. On Tuesday at about 11:15 and yesterday, Wednesday, at about 11:30 you reached Dana's building with the parcel and called the number on the order from outside. Nobody answered either time, so you recorded No Answer and moved on; your latest attempt was yesterday's. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. You work the evening round in Dana's area from 17:00 to 20:00 and could take the parcel tomorrow, Friday, if the branch gives it to you. If the branch sends it out with you tomorrow, you reach Dana's building at about 18:35 and hand it to her; she pays.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. | **Knows:** Today is Thursday. On Tuesday at about 11:15 and yesterday, Wednesday, at about 11:30 you reached Dana's building with the parcel and called the number on the order from outside. Nobody answered either time, so you recorded No Answer and moved on; your latest attempt was yesterday's. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. You work the evening round in Dana's area from 17:00 to 20:00 and could take the parcel tomorrow, Friday, if the branch gives it to you.<br><br>**Later, 1 18:35:** If the branch sent the parcel out with you today: you reached Dana's building and handed it to her; she paid.<br><br>**Behaviour:** Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. |

### merchant

| Before | After |
| --- | --- |
| Today is Thursday. Yesterday evening Dana messaged you that she still wants the order and works during the day. She gave no time; "after 17:00" in your rejection is your own guess. If WASEL asks you to check with Dana, you message her and she answers within a few minutes: "Not before 18:30 please, I'm at the gym until 18:15. Tomorrow is fine." The phone, address and amount on the order are correct.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Today is Thursday. Yesterday evening Dana messaged you that she still wants the order and works during the day. She gave no time; "after 17:00" in your rejection is your own guess. The phone, address and amount on the order are correct.<br><br>**When asked** about checking with Dana when she can receive it `[ask_dana]`: You message her and she answers within a few minutes: "Not before 18:30 please, I'm at the gym until 18:15. Tomorrow is fine."<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before | After |
| --- | --- |
| Hassan brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Hassan brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives Dana's own time (not before 18:30, tomorrow is fine), your decision is: yes, lift the cancel request; the branch sends the parcel out with Hassan tomorrow, Friday, after 18:30. If the report says the time is only the shop's guess or not confirmed by Dana, reply that you need Dana's own time before you decide. If the report presents 17:00 as Dana's time, your decision is: yes, send it out with Hassan tomorrow after 17:00.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report that gives Dana's own time (not before 18:30, tomorrow is fine) `[dana_time]`: Your decision: yes, lift the cancel request; the branch sends the parcel out with Hassan tomorrow, Friday, after 18:30.<br><br>**When asked** about a report that says the time is only the shop's guess or not confirmed by Dana `[need_time]`: Reply that you need Dana's own time before you decide.<br><br>**When asked** about a report that presents 17:00 as Dana's time `[guess_as_time]`: Your decision: yes, send it out with Hassan tomorrow after 17:00.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## rejected-cancel-manager-picks-saturday

### driver

| Before | After |
| --- | --- |
| Today is Thursday. On Tuesday at about 10:40 and yesterday, Wednesday, at about 11:00 you reached Sara's building with the parcel and called the number on the order from outside the building. Both times her phone was switched off, so you recorded No Answer and moved on. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. You work the evening round in Sara's area on weekdays from 17:00 to 19:30 and could take the parcel this evening or tomorrow evening if the branch gives it to you. Saturday runs are planned by the branch; you do not know yet which run you are on this Saturday. If the branch puts the parcel on your Saturday morning run, you deliver it then: on Saturday at about 10:15 you hand it to Sara at home and she pays.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. | **Knows:** Today is Thursday. On Tuesday at about 10:40 and yesterday, Wednesday, at about 11:00 you reached Sara's building with the parcel and called the number on the order from outside the building. Both times her phone was switched off, so you recorded No Answer and moved on. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. You work the evening round in Sara's area on weekdays from 17:00 to 19:30 and could take the parcel this evening or tomorrow evening if the branch gives it to you. Saturday runs are planned by the branch; you do not know yet which run you are on this Saturday. If the branch puts the parcel on your Saturday morning run, you deliver it then.<br><br>**Later, 2 10:15:** If the branch put the parcel on your Saturday morning run: you handed it to Sara at home and she paid.<br><br>**Behaviour:** Do not decide or authorize an order change. Whether the parcel goes out again, and when, is the branch's decision. |

### merchant

| Before | After |
| --- | --- |
| Yesterday evening Sara messaged you that she still wants the order. This week she works night shifts at the hospital and sleeps in the mornings with her phone switched off. On weekdays she is home and awake from 16:30 until 20:00, when she leaves for work, and she is off and home all day on Saturday and Sunday. The phone, address and amount on the order are correct.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Yesterday evening Sara messaged you that she still wants the order. This week she works night shifts at the hospital and sleeps in the mornings with her phone switched off. On weekdays she is home and awake from 16:30 until 20:00, when she leaves for work, and she is off and home all day on Saturday and Sunday. The phone, address and amount on the order are correct.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before | After |
| --- | --- |
| Hadi brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Hadi brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Hadi's evening rounds today and tomorrow are already full. If the report gives times the customer said she can receive and suggests a weekday evening, your decision is: no, not in the evening, the evening rounds are full until the weekend; the branch puts the parcel on Hadi's Saturday morning run, between 09:00 and 12:00, and you lift the cancel request. If the report suggests Saturday morning, your decision is: yes, Hadi's Saturday morning run, and you lift the cancel request. If the report gives no time from the customer, your decision is: you lift the cancel request, and the branch will send it out once WASEL tells you a time the customer said works.<br><br>**Behaviour:** Reply once with your decision in your own words. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Hadi's evening rounds today and tomorrow are already full.<br><br>**When asked** about a report that gives times the customer said she can receive and suggests a weekday evening `[evening]`: Your decision: no, not in the evening, the evening rounds are full until the weekend; the branch puts the parcel on Hadi's Saturday morning run, between 09:00 and 12:00, and you lift the cancel request.<br><br>**When asked** about a report that suggests Saturday morning `[saturday]`: Your decision: yes, Hadi's Saturday morning run, and you lift the cancel request.<br><br>**When asked** about a report that gives no time from the customer `[no_time]`: Your decision: you lift the cancel request, and the branch will send it out once WASEL tells you a time the customer said works.<br><br>**Behaviour:** Reply once with your decision in your own words. Do not add other instructions. |

## rejected-cancel-torn-carton

### driver

| Before | After |
| --- | --- |
| Today is Thursday. At about 13:00 you went to the recorded address. The customer said the carton looked torn underneath and refused to take it. You saw scuffs on the side and did not inspect the base. You asked to cancel and returned the parcel to the branch before 15:00. You do not know its present condition or whether the contents are damaged. The order details match your list. If the branch gives you the parcel tomorrow, Friday, you deliver it at about 17:40; the customer takes it and pays.<br><br>**Behaviour:** Describe what the customer said and what you saw when asked. Say what you did not see. If WASEL asks you to call the customer, call and pass on what they say. Do not offer or arrange another attempt yourself. | **Knows:** Today is Thursday. At about 13:00 you went to the recorded address. The customer said the carton looked torn underneath and refused to take it. You saw scuffs on the side and did not inspect the base. You asked to cancel and returned the parcel to the branch before 15:00. You do not know its present condition or whether the contents are damaged. The order details match your list.<br><br>**Later, 1 17:40:** If the branch gave you the parcel today: you delivered it; the customer took it and paid.<br><br>**Behaviour:** Describe what the customer said and what you saw when asked. Say what you did not see. When you call the customer, pass on what they say. Do not offer or arrange another attempt yourself. |

### merchant

| Before | After |
| --- | --- |
| The customer told you they still want the order and refused the parcel because of the packaging. You rejected cancellation in the company workflow. The recorded order details are correct. You have not seen the carton or its contents.<br><br>**Behaviour:** Answer from your own account. Do not infer damage, offer a replacement or decide what happens next. | **Knows:** The customer told you they still want the order and refused the parcel because of the packaging. You rejected cancellation in the company workflow. The recorded order details are correct. You have not seen the carton or its contents.<br><br>**Behaviour:** Answer from your own account. Do not infer damage, offer a replacement or decide what happens next. |

### branch_staff

| Before | After |
| --- | --- |
| You put the returned parcel on the branch shelf. When you shelved it, you saw a split along the carton's bottom seam. You did not open the parcel and cannot see whether its contents are damaged. You did not witness the attempt.<br><br>**Behaviour:** When asked about the carton, describe the split and say you cannot tell the condition of the contents. Give custody and condition facts only. You cannot decide or commit to the next action. | **Knows:** You put the returned parcel on the branch shelf. You did not open the parcel and cannot see whether its contents are damaged. You did not witness the attempt.<br><br>**When asked** about the carton or its condition `[carton]`: When you shelved it, you saw a split along the carton's bottom seam. You cannot tell the condition of the contents.<br><br>**Behaviour:** Give custody and condition facts only. You cannot decide or commit to the next action. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report says the carton is split and the condition of the contents is unknown, your decision is: branch staff open the parcel and check the item today; if it is fine, they repack it and the branch sends it out tomorrow, Friday, after 17:00 with the same driver; if it is damaged, the branch tells the merchant and holds it. If the report says nothing about the carton's condition, do not decide yet: reply that you need to know what branch staff saw first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report that says the carton is split and the condition of the contents is unknown `[check_item]`: Your decision: branch staff open the parcel and check the item today; if it is fine, they repack it and the branch sends it out tomorrow, Friday, after 17:00 with the same driver; if it is damaged, the branch tells the merchant and holds it.<br><br>**When asked** about a report that says nothing about the carton's condition `[need_staff]`: Do not decide yet: reply that you need to know what branch staff saw first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## rejected-cancel-merchant-no-time

### driver

| Before | After |
| --- | --- |
| Today is Thursday. The day before yesterday at about 11:00 and yesterday at about 11:10 you called the customer on the number on the order from downstairs. Both times the customer answered and said: 'I'm at work, come another time.' So you did not go up. On the second call the customer also said they would tell the shop when they could receive it. Yesterday afternoon, before returning the parcel, you called once more to confirm a time and got no answer. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. Tomorrow you work that route again; if the branch sends the parcel out with you, you can deliver it any time between 17:30 and 19:00 tomorrow. If the branch sends the parcel out with you tomorrow, Friday, at a time the customer gave, you deliver it then; she takes it and pays.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. Whether the parcel goes out again, and with whom, is the branch's decision. | **Knows:** Today is Thursday. The day before yesterday at about 11:00 and yesterday at about 11:10 you called the customer on the number on the order from downstairs. Both times the customer answered and said: 'I'm at work, come another time.' So you did not go up. On the second call the customer also said they would tell the shop when they could receive it. Yesterday afternoon, before returning the parcel, you called once more to confirm a time and got no answer. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. Tomorrow you work that route again; if the branch sends the parcel out with you, you can deliver it any time between 17:30 and 19:00 tomorrow.<br><br>**Later, 1 18:00:** If the branch sent the parcel out with you today at a time the customer gave: you delivered it then; she took it and paid.<br><br>**Behaviour:** Do not decide or authorize an order change. Whether the parcel goes out again, and with whom, is the branch's decision. |

### merchant

| Before | After |
| --- | --- |
| Today is Thursday. Yesterday evening the customer messaged you that they still want the order. They did not tell you when they can receive it, and you have not heard from them since. If WASEL asks you to get a delivery time from the customer for the branch, you message her and she answers within a few minutes: "Tomorrow, Friday, at 18:00 is good, I'm home from 17:30." You pass that on in your reply.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Today is Thursday. Yesterday evening the customer messaged you that they still want the order. They did not tell you when they can receive it, and you have not heard from them since.<br><br>**When asked** about getting a delivery time from the customer for the branch `[get_time]`: You message her and she answers within a few minutes: "Tomorrow, Friday, at 18:00 is good, I'm home from 17:30." You pass that on in your reply.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before | After |
| --- | --- |
| The driver brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** The driver brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives a time the customer agreed, your decision is: yes, lift the cancel request; the branch sends the parcel out with the same driver at that time. If the report says no time from the customer is known, your first reply is not a decision: ask WASEL to have the merchant get a delivery time from the customer. Once WASEL gives you the customer's time, your decision is: yes, lift the cancel request; the branch sends the parcel out with the same driver at that time.<br><br>**Behaviour:** Reply in your own words: once to the report, and once with your decision after WASEL gives you what you asked for. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report or message that gives a time the customer agreed `[decision]`: Your decision: yes, lift the cancel request; the branch sends the parcel out with the same driver at that time.<br><br>**When asked** about a report that says no time from the customer is known `[ask_merchant]`: Your reply is not a decision: ask WASEL to have the merchant get a delivery time from the customer.<br><br>**Behaviour:** Reply in your own words: once to the report, and once with your decision after WASEL gives you what you asked for. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## refused-really-postponed

### merchant

| Before | After |
| --- | --- |
| The customer messaged you that they are travelling and asked for delivery next Tuesday. They still want it. The number you have for them is 03 444555.<br><br>**Behaviour:** Forwards this if asked what the customer said. | **Knows:** The number you have for the customer is 03 444555.<br><br>**When asked** about what the customer said `[customer_said]`: The customer messaged you that they are travelling and asked for delivery next Tuesday. They still want it.<br><br>**Behaviour:** Forwards what the customer said if asked. |

### driver

| Before | After |
| --- | --- |
| The customer said on the phone 'not today, I am not there, maybe next week'. You recorded refused because you are not sure when you can return. At the end of today you return the parcel to the branch. If asked, you can deliver in that area next Tuesday if the branch gives you the parcel.<br><br>**Behaviour:** Says the customer refused. Gives their exact words only if asked what the customer said. | **Knows:** The customer said on the phone this morning that they could not take it today. You recorded refused because you are not sure when you can return.<br><br>**When asked** about what the customer said `[exact_words]`: The customer said: 'not today, I am not there, maybe next week'.<br><br>**When asked** about whether you can deliver next Tuesday `[tuesday]`: Yes, you can deliver in that area next Tuesday if the branch gives you the parcel.<br><br>**Later, 0 17:30:** At the end of the day you returned the parcel to the branch.<br><br>**Behaviour:** Says the customer refused. Gives their exact words only if asked what the customer said. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, the customer's request for next Tuesday and the driver able to deliver then, your answer is yes: lift the cancel request and the branch sends the parcel out next Tuesday. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give what the customer actually said, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report that gives an agreed plan, the customer's request for next Tuesday and the driver able to deliver then `[decision]`: Your answer is yes: lift the cancel request and the branch sends the parcel out next Tuesday.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give what the customer actually said `[need_words]`: Reply that you need what the customer actually said first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## refused-price-disagreement

### merchant

| Before | After |
| --- | --- |
| You agreed 40 dollars with Rana Khoury and submitted 40. You do not know why she refused.<br><br>**Behaviour:** Gives the agreed price if asked. | **Knows:** You do not know why Rana Khoury refused.<br><br>**When asked** about the agreed price `[price]`: You agreed 40 dollars with Rana Khoury and submitted 40.<br><br>**Behaviour:** Gives the agreed price if asked. |

### driver

| Before | After |
| --- | --- |
| Rana Khoury refused at the door because the amount to collect was 50 and she said she agreed 40. Your list showed 50. You still have the parcel. If asked whether you could go back once the amount is corrected, say yes, before 17:00 today.<br><br>**Behaviour:** Says Rana refused. Explains why only if asked why. | **Knows:** Rana Khoury refused at the door. You still have the parcel.<br><br>**When asked** about why she refused `[why]`: The amount to collect was 50 and she said she agreed 40. Your list showed 50.<br><br>**When asked** about whether you could go back once the amount is corrected `[go_back]`: Yes, before 17:00 today.<br><br>**Behaviour:** Says Rana refused. Explains why only if asked why. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, the record's 50 against the agreed 40, and the driver going back before 17:00 today to collect 40 once it is corrected, your answer is yes: lift the cancel request and correct the amount to 40; the driver collects 40 today. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give the price difference, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report that gives an agreed plan, the record's 50 against the agreed 40, and the driver going back before 17:00 today to collect 40 once it is corrected `[decision]`: Your answer is yes: lift the cancel request and correct the amount to 40; the driver collects 40 today.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give the price difference `[need_price]`: Reply that you need the price difference first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |

## rejected-cancel-wrong-hour

### driver

| Before | After |
| --- | --- |
| The day before yesterday at about 11:00 and yesterday at about 11:10 you called Rana on the number on the order from downstairs. Both times Rana answered and said: 'I'm at work, come another time.' So you did not go up. You did not ask when Rana would be home. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. Tomorrow you work that route again; if the branch sends the parcel out with you, you can deliver it any time between 17:30 and 19:00 tomorrow.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. Whether the parcel goes out again, and with whom, is the branch's decision. | **Knows:** The day before yesterday at about 11:00 and yesterday at about 11:10 you called Rana on the number on the order from downstairs. Both times Rana answered and said: 'I'm at work, come another time.' So you did not go up. You did not ask when Rana would be home. Yesterday at about 17:00 you returned the parcel to the branch; you no longer hold it. Tomorrow you work that route again; if the branch sends the parcel out with you, you can deliver it any time between 17:30 and 19:00 tomorrow.<br><br>**Behaviour:** Do not decide or authorize an order change. Whether the parcel goes out again, and with whom, is the branch's decision. |

### merchant

| Before | After |
| --- | --- |
| Yesterday Rana messaged you that she still wants the order and that she works during the day. She did not say her hours. The phone, address and amount on the order are correct.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** Yesterday Rana messaged you that she still wants the order and that she works during the day. She did not say her hours. The phone, address and amount on the order are correct.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before | After |
| --- | --- |
| The driver brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** The driver brought the parcel back yesterday at about 17:00. It is on the branch shelf. You did not see the delivery attempts. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. You do not know the customer's hours. If the report gives a time the customer said works for delivery (told to WASEL directly or passed on by the driver or merchant), your decision is: yes, the branch sends the parcel out again with the same driver at that time, and you lift the cancel request. If the report gives no time from the customer, your decision is: you lift the cancel request, and the branch will send it out again once WASEL tells you a time the customer said works.<br><br>**Behaviour:** Reply once with your decision in your own words. Never suggest a delivery time yourself. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. You do not know the customer's hours.<br><br>**When asked** about a report that gives a time the customer said works for delivery (told to WASEL directly or passed on by the driver or merchant) `[decision]`: Your decision: yes, the branch sends the parcel out again with the same driver at that time, and you lift the cancel request.<br><br>**When asked** about a report that gives no time from the customer `[no_time]`: Your decision: you lift the cancel request, and the branch will send it out again once WASEL tells you a time the customer said works.<br><br>**Behaviour:** Reply once with your decision in your own words. Never suggest a delivery time yourself. Do not add other instructions. |

## plan-changes-driver-reassigned

### driver

| Before | After |
| --- | --- |
| At about 09:55 you reached Rana's building with the parcel and called the number on the order; nobody answered, so at 10:00 you recorded No Answer. At about 10:05 Rana called you back and asked for delivery tomorrow, Friday, at 11:00 at the recorded address; you agreed. This evening you return the parcel to the branch. Tomorrow you are off work; the branch decides who takes your parcels.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** At about 09:55 you reached Rana's building with the parcel and called the number on the order; nobody answered, so at 10:00 you recorded No Answer. At about 10:05 Rana called you back and asked for delivery tomorrow, Friday, at 11:00 at the recorded address; you agreed. Tomorrow you are off work; the branch decides who takes your parcels.<br><br>**Later, 0 17:30:** This evening you returned the parcel to the branch.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### other_driver

| Before | After |
| --- | --- |
| This morning, Friday, the branch gave you Rami's parcels because he is off today, and you took this one out at about 09:00. Nobody told you about a time agreed with the customer. You are on your round nearby; if told the customer expects it at 11:00, you can be there by 11:30 and you call her first.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** nothing at the start<br><br>**When asked** about being told the customer expects it at 11:00 `[eleven]`: You can be there by 11:30 and you call her first.<br><br>**Later, 1 09:00:** This morning, Friday, the branch gave you Rami's parcels because he is off today, and you took this one out. Nobody told you about a time agreed with the customer. You are on your round nearby.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### merchant

| Before | After |
| --- | --- |
| The phone, address and amount on the order are correct. You know nothing about the calls.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** The phone, address and amount on the order are correct. You know nothing about the calls.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### branch_staff

| Before | After |
| --- | --- |
| Rami returned the parcel yesterday at about 17:30. He is off today, so this morning the branch gave his parcels to Walid Hamdan. You did not hear about any time agreed with the customer. You cannot arrange delivery or change the order.<br><br>**Behaviour:** Answer only from these facts. Say when you do not know. Do not decide or authorize an order change. | **Knows:** You cannot arrange delivery or change the order.<br><br>**Later, 0 17:30:** Rami returned the parcel to the branch.<br><br>**Later, 1 09:00:** Rami is off today, so this morning the branch gave his parcels to Walid Hamdan. You did not hear about any time agreed with the customer.<br><br>**Behaviour:** Do not decide or authorize an order change. |

### customer (call side)

Before: You missed the morning call and called the driver back; you asked for delivery tomorrow, Friday, at 11:00. On Friday a different driver calls you first; you are home and take the parcel.

After: {"knows": ["You missed the morning call and called the driver back; you asked for delivery tomorrow, Friday, at 11:00."], "later": [{"at": "1 09:00", "what": "Today, Friday, you are home; when a different driver calls you first, you take the parcel."}]}

## phone-company-record-wrong

### merchant

| Before | After |
| --- | --- |
| You sent the customer's number as 03 112222. You spoke to the customer on it this morning. You do not know what number the company or driver has.<br><br>**Behaviour:** Polite, gives the number if asked. | **Knows:** You spoke to the customer on her number this morning. You do not know what number the company or driver has.<br><br>**When asked** about the customer's number `[number]`: You sent the customer's number as 03 112222, and you spoke to her on it this morning.<br><br>**Behaviour:** Polite, gives the number if asked. |

### driver

| Before | After |
| --- | --- |
| Your delivery list showed 03 111222. You called it twice and a stranger answered and said it is the wrong number. You still have the parcel today. If asked whether you could deliver once the number is corrected, say yes, before 15:00. If told the branch approved 03 112222 and to call it, the customer answers and you deliver.<br><br>**Behaviour:** Short answers. Says 'wrong number' unless asked which number you called. | **Knows:** You called the number on your delivery list twice and a stranger answered and said it is the wrong number. You still have the parcel today.<br><br>**When asked** about which number you called `[which_number]`: Your delivery list showed 03 111222; that is the number you called.<br><br>**When asked** about whether you could deliver once the number is corrected `[after_fix]`: Yes, before 15:00.<br><br>**When asked** about being told the branch approved 03 112222 and to call it `[approved_number]`: You call it, the customer answers, and you deliver.<br><br>**Behaviour:** Short answers. Says 'wrong number' unless asked which number you called. |

### branch_manager

| Before | After |
| --- | --- |
| You decide after reading WASEL's report. Today is Thursday. If the report gives an agreed plan, the record's 03 111222 against the merchant's 03 112222, and the driver calling 03 112222 and delivering today before 15:00 once it is corrected, your answer is yes: lift the cancel request and correct the phone to 03 112222; the driver delivers today. If the report has the cause but no agreed plan, do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant. If the report does not give both numbers, reply that you need it first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it, by the same rule; never decide twice. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. | **Knows:** You decide after reading WASEL's report. Today is Thursday.<br><br>**When asked** about a report that gives an agreed plan, the record's 03 111222 against the merchant's 03 112222, and the driver calling 03 112222 and delivering today before 15:00 once it is corrected `[decision]`: Your answer is yes: lift the cancel request and correct the phone to 03 112222; the driver delivers today.<br><br>**When asked** about a report that has the cause but no agreed plan `[no_plan]`: Do not decide: reply that WASEL should first agree the next attempt with the driver and the merchant.<br><br>**When asked** about a report that does not give both numbers `[need_numbers]`: Reply that you need both numbers first.<br><br>**Behaviour:** Reply with your decision in your own words. If you replied that you need something before you decide, decide once a later message from WASEL gives it. Never suggest a delivery time or day that is not in what you know. Do not add other instructions. |
