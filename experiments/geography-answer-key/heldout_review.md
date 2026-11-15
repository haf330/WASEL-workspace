# Held-out geographic set — review sheet

Generated from `heldout_cases.json` by `heldout_check.py --sheet`; edit the JSON, not this file.

Held out (M136): written in WhatsApp style, not real customer messages, and not taken from `cases.json`. Do not tune prompts, search or rules on these cases; a case used to guide a fix becomes development data and must be replaced. Commands are in `heldout_check.py`.

**Status: draft 2026-11-15 (M136); all cases pending owner review.** 48 cases: 40 expected resolved, 8 unresolved. Confidence: 40 high, 7 medium, 1 low.

Review the low and medium cases first. For each case, confirm or correct the
expected outcome, then set its `review` field in `heldout_cases.json` to `confirmed`
or `corrected`.

## High confidence (40)

### ho-01 — review: pending

> Gemmayze, rue Gouraud, fo2 l restaurant li esmo Le Chef, bineyet Saroufim, 3rd floor, l bab li 7addo zar3a 🌿

- **Expected:** Gemmayze - جميزة → BM01
- **Why:** Gemmayze and its main street are named; Gemmayze is BM01.

### ho-02 — review: pending

> طريق الجديدة، شارع عفيف الطيبي، حد الجامعة العربية، بناية الحسن، ط ٣

- **Expected:** Tariq El Jdide - طريق الجديدة → BM10
- **Must not choose:** Fanar ej Jdid - فنار الجديدة, Ain ej Jdide - عين الجديدة
- **Why:** Tariq el Jdideh named in Arabic with the Arab University nearby; BM10. Other labels that only share the word الجديدة are elsewhere.

### ho-03 — review: pending

> المزرعة، كورنيش المزرعة، مقابل جامع جمال عبد الناصر، بناية الزين، الطابق السادس

- **Expected:** Mazraa - المزرعة → BM11
- **Must not choose:** Mazraat ech Chouf - مزرعة, Mazraat en Nahr - مزرعة النهر
- **Why:** Beirut's Mazraa with Corniche el Mazraa; BM11. The list has dozens of 'Mazraat …' villages; the Chouf entry's Arabic label is just مزرعة.

### ho-04 — review: pending

> Manara, ba3d l manara (lighthouse) b shway 3al corniche, imm. Sahmarani 7th floor, call me lamma tousal

- **Expected:** El Manara - منارة or Manara - المنارة or Ras Beirut - راس بيروت → BM13
- **Must not choose:** Manara Beqaa Gharbi
- **Why:** Beirut Manara on the Corniche near the lighthouse; both Manara labels and Ras Beirut are BM13. The West Bekaa Manara is BQ04.

### ho-05 — review: pending

> Bourj Hammoud, Arax street, fo2 saydaliyet Mano, 2nd floor 3al shmel, ask for Garo

- **Expected:** Borj Hammoud - برج حمود → BM02
- **Why:** Bourj Hammoud (listed as Borj Hammoud) with Arax Street; BM02.

### ho-06 — review: pending

> عين الرمانة، شارع مار مارون، ورا الكنيسة، بناية الأشقر، ط ٢

- **Expected:** Ain Er Remmane - عين الرمانة → BM07
- **Must not choose:** Mar Maroun - مار مارون, Knisse - كنيسة بعبدا, Chayah - شياح
- **Why:** Ain el Remmaneh is named; BM07. The street and church are landmarks: the list's Mar Maroun (BM02) and Knisse (BM04) must not win. Neighbouring Chiyah is BM06.

### ho-07 — review: pending

> Ghobeiry, shere3 Abdel Nour, 7ad بلدية الغبيري, bineyet فضل الله, taba2 tene

- **Expected:** Ghobeire - غبيري → BM06
- **Why:** Ghobeiry named in Latin and again in Arabic via its municipality; listed as Ghobeire, BM06.

### ho-08 — review: pending

> الأوزاعي، حد جامع الإمام الأوزاعي، فوق كاراج أبو علي لتصليح السيارات

- **Expected:** El Ouzaai - اوزاعي → BM09
- **Why:** Ouzai named, with its mosque; BM09.

### ho-09 — review: pending

> Sodeco, 7ad Sodeco Square, imm. Tabet, 6ème étage, interphone Nasr

- **Expected:** Sodeco - سوديكو or Achrafiye - الاشرفية → BM01
- **Why:** Sodeco has its own label; it lies in Achrafieh and both are BM01. French floor wording.

### ho-10 — review: pending

> Jnah, 3al ba7er, wara l Coral Beach, bineyet Mabarra, apt 11

- **Expected:** Jnah - جناح → BM09
- **Why:** Jnah named, seaside behind Coral Beach; BM09.

### ho-11 — review: pending

> Antelias, main road, 7ad kniset Mar Elias, fo2 l ATM, 2nd floor

- **Expected:** Antelias - انطلياس → BC01
- **Must not choose:** Mar Elias - مار الياس, Mar Elias Zahle - مار الياس زحلة, Chmis Antelias - شميس أنطلياس
- **Why:** Antelias main road; BC01. The Mar Elias church is a landmark, not Beirut's Mar Elias (BM11) or Zahle's (BQ05). Chmis Antelias is a separate hill village on BC02.

### ho-12 — review: pending

> jal el dib ta7t l jisr, wara supermarket Bou Khalil, imm. Rizk 1st floor

- **Expected:** Jall Ed Dib - جل الديب → BC01
- **Must not choose:** Jisr - جسر, Jisr El Bacha - جسر الباشا
- **Why:** Jal el Dib (listed as Jall Ed Dib), under the bridge; BC01. 'jisr' means bridge here, not the Jisr (BM03) or Jisr el Bacha (BM05) labels.

### ho-13 — review: pending

> Zalka, Michel Murr street, imm. Abi Khalil 4th floor. Location: https://maps.app.goo.gl/7xQ2pLm9KsT3vRbA8

- **Expected:** Zalqa - الزلقا → BC01
- **Must not choose:** Aaqbe Zalqa - عقبة الزلقا
- **Map link supplied:** https://maps.app.goo.gl/7xQ2pLm9KsT3vRbA8
- **Why:** Zalka (listed as Zalqa) is written; BC01. The short map link is invented and cannot be opened; the text alone settles it. Aaqbe Zalqa is BC03.

### ho-15 — review: pending

> بيت مري، حد فندق البستان، فيلا خوري، الطابق الأرضي

- **Expected:** Beit Meri - بيت مري → BC02
- **Why:** Beit Mery named with the Al Bustan hotel; BC02.

### ho-16 — review: pending

> Hadath, Sainte Thérèse, 7ad l mustashfa, bineyet l Hage, taba2 l khames

- **Expected:** Hadet - حدث → BC08
- **Must not choose:** Hadet Ej jebbe - حدث الجبه, Hadet Hermel - حدت الهرمل, Rasm El Hadet - رسم الحدث, Haddatha - حداثا
- **Why:** Hadath (listed as Hadet) with its Sainte Thérèse quarter; BC08. Other Hadet labels are in the north and the Bekaa; Haddatha is a southern village with a similar spelling.

### ho-17 — review: pending

> بعبدا، طلعة القصر الجمهوري، بناية الحاج، ط ١، قبل الحاجز

- **Expected:** Baabda - بعبدا → BC08
- **Must not choose:** Qasr - القصر, Baabdat - بعبدات
- **Why:** Baabda on the palace road; BC08. القصر is the presidential palace, not the Bekaa village Qasr. Baabdat (BC03) differs by one letter.

### ho-18 — review: pending

> Kfarshima, main road, 7ad l baladiye, fo2 furn l saj, 3rd floor

- **Expected:** Kfarchima - كفرشيما → BC11
- **Why:** Kfarshima is listed as Kfarchima ('sh' versus 'ch'); BC11.

### ho-19 — review: pending

> Harissa, ba3d Saydet Lebnen b 200 metre 3al yamin, villa sa2fa a7mar

- **Expected:** Harissa - حريصا → KS04
- **Must not choose:** Harissa el batroun - حريصا البترون, Hariss - حاريص
- **Why:** Harissa past Our Lady of Lebanon is the Keserwan one; KS04. Harissa el Batroun (TR07) and Hariss near Sour (GZ06) are different places.

### ho-20 — review: pending

> Aintoura Kesrouan, 7ad Collège Saint Joseph, tene beit ba3d bawabet l madrase

- **Expected:** Aintoura - عينطورة → KS03
- **Must not choose:** Aintoura el meten - عينطورة المتن
- **Why:** The customer names Keserwan's Aintoura (KS03). The Metn Aintoura is BC03.

### ho-21 — review: pending

> Sarba Kesserwan, rue principale, 7ad l kanise, imm. Daher, 2nd floor

- **Expected:** Sarba - صربا → KS04
- **Must not choose:** Sarba El Nabatieh - صربا النبطية
- **Why:** Sarba in Keserwan; KS04. The Nabatieh Sarba is GZ02.

### ho-22 — review: pending

> 3amchit, 7ad l saha, ba3d البلدية, beit Lahoud, taba2 tene

- **Expected:** Aamchit - عمشيت → KS06
- **Why:** Amchit written with the Arabizi '3'; listed as Aamchit, KS06.

### ho-25 — review: pending

> إهدن، الميدان، حد كنيسة مار جرجس، بيت معوض، فوق الدكان

- **Expected:** Ehden - اهدن → TR06
- **Must not choose:** Knisseh - كنيسة
- **Why:** Ehden's main square (الميدان); TR06. The church is a landmark, not the Knisseh village (TR01).

### ho-26 — review: pending

> Bsharri, 3a tari2 mat7af Gibran, beit Keyrouz, tellet beit 3al yamin

- **Expected:** Bcharre - بشري → TR06
- **Must not choose:** Mathaf
- **Why:** Bsharri (listed as Bcharre) on the Gibran museum road; TR06. 'mat7af' means museum, not the Beirut Mathaf area.

### ho-27 — review: pending

> بدنايل البقاع، قضاء بعلبك، حد البلدية، بيت شمص

- **Expected:** Bednayel - بدنايل → BQ06
- **Must not choose:** Bednayel el koura - بدنايل الكورة
- **Why:** The customer says the Bekaa (Baalbek district) Bednayel; BQ06. The Koura Bednayel is TR08.

### ho-28 — review: pending

> Jezzine, 7ad الشلال, beit Azar, 1st floor

- **Expected:** Jezzine - جزين → GZ02
- **Must not choose:** Darayia Jezzine - داريا جزين, Rihane Jezzine - ريحانة جزين, Mahmoudiye Jezzine - محمودية جزين
- **Why:** Jezzine town by the waterfall; GZ02. Villages whose labels carry 'Jezzine' are on GZ01, GZ03 and GZ07.

### ho-29 — review: pending

> مغدوشة، حد مقام سيدة المنطرة، بيت حداد، الطابق الأول

- **Expected:** Maghdouche - مغدوشة → GZ01
- **Why:** Maghdouche with the Our Lady of Mantara shrine; GZ01.

### ho-30 — review: pending

> Ghazieh, 3al autostrad l sa7ili, 7ad محطة ميدكو, bineyet Khalifeh, 4th floor

- **Expected:** Ghaziye - غازية → GZ03
- **Must not choose:** Ghazir - غزير
- **Why:** Ghazieh (listed as Ghaziye) on the coastal highway; GZ03. Ghazir in Keserwan (KS03) is a near spelling.

### ho-31 — review: pending

> Marjeyoun, sou2 l 3ate2, beit Fayad, l bab l a5dar

- **Expected:** Marjaayoun - مرجعيون → BQ07
- **Must not choose:** Souane Marjaayoun - صوانة مرجعيون, Taibe Marjaayoun - طيبة مرجعيون
- **Why:** Marjayoun old souk; BQ07. Villages labelled '… Marjaayoun' on GZ02 must not win.

### ho-32 — review: pending

> دير القمر، الساحة، حد جامع الأمير فخر الدين، بيت نعمان

- **Expected:** Deir el Qamar - دير القمر → JY02
- **Must not choose:** Choualiq Deir El Qamar - شواليق دير القمر
- **Why:** Deir el Qamar's square with the Emir Fakhreddine mosque; JY02. Choualiq Deir el Qamar is JY01.

### ho-33 — review: pending

> عرمون، على طريق بشامون، حد أفران الضيعة، بناية الشامي، ط ٣

- **Expected:** Aaramoun - عرمون → BC10
- **Must not choose:** Aaramoun Kesrwane - عرمون كسروان
- **Why:** The Bchamoun road places this in the Aley Aramoun (BC10), not the Keserwan one (KS05).

### ho-34 — review: pending

> Khaldeh 3al autostrad, abel l Burger King b shway, bineyet قصاب 5th floor

- **Expected:** Khalde - خلدة → JY01
- **Must not choose:** El Khaldiye - خالدية
- **Why:** Khaldeh highway (listed as Khalde); JY01. El Khaldiye in the north (TR06) is a near spelling.

### ho-35 — review: pending

> برجا، حي الجامع، حد صيدلية برجا، بناية سعد، ط ٢

- **Expected:** Barja - برجا → JY03
- **Must not choose:** Tabarja - طبرجا
- **Why:** Barja named twice; JY03. Tabarja (KS05) contains the same letters.

### ho-36 — review: pending

> بر الياس، الشارع العام، حد المستشفى، بناية عراجي، ط ١

- **Expected:** Bar Elias - بر الياس → BQ04
- **Must not choose:** Mar Elias - مار الياس, Mar Elias Zahle - مار الياس زحلة
- **Why:** Bar Elias main road; BQ04. مار الياس differs by one letter and is on BM11 and BQ05.

### ho-37 — review: pending

> Rim 70 123 456 – Roumieh, 7ad l baladiye, shere3 l kanise, bineyet Nasr, taba2 ٣

- **Expected:** Roumie - روميه المتن → BC02
- **Must not choose:** Roumine - رومين
- **Why:** A name and an invented phone number come first; the address is Roumieh (listed as Roumie), BC02. Roumine in the south is GZ02.

### ho-38 — review: pending

> Ajeltoun, 3al tari2 l 3am, ba3d l Total b shway, chalet Sfeir

- **Expected:** Aajaltoun - عجلتون → KS02
- **Why:** Misspelt Ajaltoun (listed as Aajaltoun); KS02.

### ho-39 — review: pending

> marhaba 😊 ana Maya, tlabt mn l insta. l address: Baabdat, ba3d l saha b shway 3al yamin, villa 7ajar, beit Rached. iza ma la2aytuwa damme 3layye

- **Expected:** Baabdat - بعبدات → BC03
- **Must not choose:** Baabda - بعبدا
- **Why:** Greeting and order chat before the address. Baabdat is BC03; Baabda (BC08) differs by one letter.

### ho-41 — review: pending

> fo2 l dekkene ta3 abu 7assan, tene bineye ba3d l mafra2, 2rib 3al madrase

- **Expected:** unresolved
- **Why:** No locality: a shop owner's nickname, 'the second building after the turn', 'near the school'. Ask the customer.

### ho-42 — review: pending

> Metn please, b2ollak l location l mazbout ba3den

- **Expected:** unresolved
- **Must not choose:** Ras el Metn - راس المتن, Hasbaiya el Metn - حاصبيّا المتن
- **Why:** District only, and the customer says the exact location will follow. Villages whose labels contain 'Metn' must not be chosen.

### ho-43 — review: pending

> الرابية

- **Expected:** unresolved (may keep Er Rabie - رابيه)
- **Why:** Town name only. Accepted rule (2026-10-27): stays unresolved; Rabieh may be kept as partial.

### ho-47 — review: pending

> Damascus, Mezzeh, Sheikh Saad street, building 12 — can you deliver?

- **Expected:** unresolved
- **Why:** Outside Lebanon; no company area applies.

## Medium confidence (7)

### ho-14 — review: pending

> ana bshteghel bi Jal el Dib bas please ba3touwa 3al bet bi Bikfaya, 7ad l saha, beit Abi Nader, l bawabe l sawda

- **Expected:** Bikfayia - بكفيا → BC03
- **Must not choose:** Jall Ed Dib - جل الديب
- **Why:** The customer works in Jal el Dib (BC01) but asks for delivery to the home in Bikfaya (BC03). The workplace must not be chosen.

### ho-23 — review: pending

> الكفور، حد البلدية، بيت أبي صعب

- **Expected:** unresolved
- **Why:** Two towns called الكفور sit on different routes (Keserwan KS05, Nabatieh GZ03) and nothing in the text chooses between them. A family name is not location evidence. Ask the customer.

### ho-40 — review: pending

> NDU main gate please, ana student, 3tine yeha 3al gate

- **Expected:** Deir saydet Louaize - دير سيدة اللويزة or Zouk Mosbeh - ذوق مصبح → KS03
- **Must not choose:** Louaize - لويزة, Louaiziye - لويزة جزين
- **Why:** Landmark only: Notre Dame University (Louaize) is in Zouk Mosbeh; both labels are KS03. The plain Louaize label is BC09 and Louaiziye is GZ03. Needs Google evidence; no locality written.

### ho-44 — review: pending

> https://maps.app.goo.gl/Qm4hT8wZp2Lx9nCe6 hayda l location 👆

- **Expected:** unresolved
- **Map link supplied:** https://maps.app.goo.gl/Qm4hT8wZp2Lx9nCe6
- **Why:** Only an invented short map link, no written place. Current tools cannot open links, so ask. Medium because the owner may later want links resolved.

### ho-45 — review: pending

> Dora, 7ad City Mall... la2 sorry ghlatet, l bet bi Naccache, rue principale, imm. Haddad 4th floor

- **Expected:** Naqqach - نقاش → BC01
- **Must not choose:** Daoura - دورة
- **Why:** The customer corrects himself mid-message: the home is in Naccache (listed as Naqqach, BC01), not Dora (BM02).

### ho-46 — review: pending

> Ya Beit Mery l sob7 ya Mtein ba3d l dohr, shu ma kan as-hal 3leikon

- **Expected:** unresolved
- **Why:** Two destinations on different routes (Beit Meri BC02, Mtein BC03) and the customer leaves the choice open. One must be confirmed.

### ho-48 — review: pending

> طريق صيدا القديمة، حد فرن الأمراء، بناية سعد، ط ٤

- **Expected:** unresolved
- **Must not choose:** Saida - صيدا, Haret Saida - حارة صيدا
- **Why:** Only a road: the old Saida road runs through several areas on different routes (Chiyah BM06, Ain el Remmaneh BM07, Hadath BC08). 'صيدا' is the road's name, not the city.

## Low confidence (1)

### ho-24 — review: pending

> El Mina, Tripoli, 3al corniche, 7ad l marfa2, bineyet Dabboussi, 5th floor

- **Expected:** El Mina - المينا or MINA 1 - مينا طرابلس 1 → TR09
- **Also acceptable:** MINA 2 - مينا طرابلس 2 → TR05
- **Why:** El Mina on the corniche near the port. The list splits Mina into MINA 1 (TR09, with El Mina) and MINA 2 (TR05); which part this is was not verified.
