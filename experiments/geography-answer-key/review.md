# Geographic answer key — review sheet

Generated from `cases.json` by `answer_key.py --sheet`; edit the JSON, not this file.

**Status: draft, pending owner review.** 50 cases: 46 expected resolved, 4 unresolved. Confidence: 33 high, 14 medium, 3 low.

Review the low and medium cases first. For each case, confirm or correct the
expected outcome, then set its `review` field in `cases.json` to `confirmed`
or `corrected`.

## High confidence (33)

### dev-02 — review: pending

> 7ad l ma7atta, l bineye l beida li 3a zawye, taba2 4

- **Expected:** unresolved
- **Must not choose:** Mahatta - المحطة, Bhamdoun el Mhatta - بحمدون المحطة
- **Why:** No town, street or named place. 'The station' and 'the white corner building' cannot identify a location. Matching 'ma7atta' to a company area named Mahatta would be wrong.

### dev-03 — review: pending

> طرابلس، الضم والفرز، ورا سوبرماركت الحسيني، بناية النور، طابق ٢

- **Expected:** Dam Wal Farz - الضم و الفرز → TR05 (broader Tripoli - طرابلس acceptable only as partial)
- **Why:** The Tripoli district is named. Dam Wal Farz is TR05; the Tripoli label alone is TR09, so stopping at Tripoli gives the wrong route. Matches the recorded source correction for row 2573.

### dev-04 — review: pending

> Mar Mikhael, Armenia st, near EDL, 2nd building on the right after the stairs

- **Expected:** Mar Mkhayel - مار مخايل → BM01
- **Why:** Mar Mikhael is listed as Mar Mkhayel. Armenia Street runs through it.

### dev-06 — review: pending

> Mansourieh

- **Expected:** unresolved (may keep Mansouriye - منصورية)
- **Must not choose:** Mansouri - المنصوري
- **Why:** Town name only. Accepted rule (2026-10-27): a broad place-only destination stays unresolved; the town may be kept as partial. Mansouri is a different village near Sour.

### dev-08 — review: pending

> صيدا، ساحة النجمة، مقابل بلدية صيدا، فوق صيدلية الصفا

- **Expected:** Saida - صيدا → GZ01
- **Must not choose:** Place de l'Etoile - ساحة النجمة, Najmeh - النجمة
- **Why:** Saida's main square is also called Sahet el Najmeh. The list's Najmeh and Place de l'Etoile are the Beirut ones and must not win.

### dev-10 — review: pending

> Achrafieh, Sassine square, next to wooden bakery, 5th floor

- **Expected:** Achrafiye - الاشرفية → BM01
- **Must not choose:** El Achrafiye - أشرفية المية ومية
- **Why:** Achrafieh is listed as Achrafiye. Sassine Square is in Achrafieh. El Achrafiye is a different place near Saida.

### dev-11 — review: pending

> زحلة، البردوني، حد كازينو عرابي

- **Expected:** Zahle - زحلة → BQ06
- **Why:** Berdawni is a Zahle valley area with no separate entry; Zahle is BQ06.

### dev-13 — review: pending

> Zouk Mosbeh, near charcutier aoun, green gate

- **Expected:** Zouk Mosbeh - ذوق مصبح → KS03
- **Why:** Town named; any Charcutier Aoun branch in Zouk Mosbeh is on the same route.

### dev-14 — review: pending

> صور، الحوش، مفرق مدرسة قدموس، بناية عزالدين، طابق تالت

- **Expected:** Sour El Houch - صور الحوش or Sour - صور → GZ06
- **Why:** Sour and Houch both named; both labels are GZ06.

### dev-15 — review: pending

> Badaro, rue Badaro, 7ad Roadster diner, imm. Wakim, 1st floor

- **Expected:** Badaro → BM07
- **Why:** Badaro and Badaro Street named. The Roadster outlet location is unverified but does not change the area.

### dev-16 — review: pending

> بدارو، شارع سامي الصلح، بناية الياسمين، حد كنيسة مار مخايل

- **Expected:** Badaro → BM07
- **Must not choose:** Mar Mkhayel - مار مخايل, El Kneisse - الكنيسة
- **Why:** بدارو is written in Arabic, but the list has Badaro in English only, so matching must still find it. The church of Mar Mikhael is a landmark, not the Mar Mikhael district (BM01).

### dev-17 — review: pending

> Haret Hreik, 3arje, wara مستشفى بهمن, bineyet الهادي, taba2 5

- **Expected:** Haret Hraik - حارة حريك → BM06
- **Why:** Haret Hreik is listed as Haret Hraik. Bahman Hospital is in Haret Hreik.

### dev-19 — review: pending

> Sin el fil, Horsh Tabet, wara l Habtoor, bineyet Karam

- **Expected:** Horch Tabet - حرش تابت or Sin El Fil - سن الفيل → BM05
- **Why:** Horsh Tabet in Sin el Fil; both labels are BM05. Horsh is listed as Horch.

### dev-20 — review: pending

> Batroun, old souk, near St Stephan church

- **Expected:** Batroun - بترون → TR07
- **Why:** Batroun old souk; one route.

### final-01 — review: pending

> Achrafieh, blvd Alfred Naccache, m2abil Hotel Dieu, imm. Haddad, 4th floor

- **Expected:** Achrafiye - الاشرفية or Hotel Dieu - اوتيل ديو → BM01
- **Must not choose:** El Achrafiye - أشرفية المية ومية
- **Why:** Achrafieh with Alfred Naccache and Hotel Dieu. The list has Hotel Dieu as its own area, also BM01.

### final-02 — review: pending

> الحازمية، طريق الشام، حد سيتي سنتر بيروت، بناية الريفييرا، طابق ٢

- **Expected:** Hazmiye - حازمية → BC08
- **Must not choose:** El Hazmiye - حازمية المنيه
- **Why:** Hazmiyeh on the Damascus road by City Centre Beirut. El Hazmiye is in Minieh, North Lebanon. Note: the address has the article 'ال' and the list does not.

### final-04 — review: pending

> Jbeil, Blat, tari2 LAU, bineyet el arz, taba2 3, chaffe 2

- **Expected:** Blat - بلاط → KS06 (broader Jbail - جبيل acceptable only as partial)
- **Must not choose:** El Blat - بلاط سلفايا, Zoqaq el Blat - زقاق البلاط
- **Why:** Blat near Jbeil, LAU Byblos campus road. Blat is KS06; the Jbail label is KS01. Other Blats are elsewhere.

### final-05 — review: pending

> Verdun, wara ABC mall, rue Dunant, imm. Al Yasmin, GF

- **Expected:** Verdun - فردان → BM12
- **Why:** Verdun, ABC mall, Rue Dunant.

### final-06 — review: pending

> الاشرفية، شارع شارل مالك، قرب المندلون، بناية ابي راشد، طابق ٥

- **Expected:** Achrafiye - الاشرفية → BM01
- **Must not choose:** El Achrafiye - أشرفية المية ومية
- **Why:** Achrafieh, Charles Malek avenue near Le Mandaloun.

### final-08 — review: pending

> Kaslik, 7ad el USEK, zoukak li 3a jنب el bank, 1st floor

- **Expected:** Jounieh Kaslik - جونيه كسليك → KS04
- **Why:** Kaslik next to USEK. The list has Kaslik only as 'Jounieh Kaslik', so plain Kaslik currently gets no candidate.

### final-09 — review: pending

> Clemenceau, rue Roma, m2abil CMC hospital, imm. Najjar

- **Expected:** Clemenceau → BM12
- **Why:** Clemenceau, Rue Rome, opposite CMC.

### final-10 — review: pending

> الصنايع، شارع سبيرز، مقابل جنينة الصنايع، حد بربر، طابق تالت

- **Expected:** Sanayeh - الصنائع → BM13
- **Why:** Sanayeh, Spears street, opposite Sanayeh garden.

### final-11 — review: pending

> Ghazir, autostrad Jounieh Jbeil, 7ad Paul bakery, bineyet Wakim

- **Expected:** Ghazir - غزير → KS03
- **Must not choose:** Jounieh - جونيه
- **Why:** Ghazir named. 'Jounieh–Jbeil highway' is a road name, not the locality; Jounieh is KS05.

### final-12 — review: pending

> فرن الشباك، طريق الشام، سنتر أبراج، حد ملك الطاووق، طابق ١

- **Expected:** Furn El Chebak - فرن الشباك → BM04
- **Why:** Furn el Chebbak on the Damascus road.

### final-17 — review: pending

> شتورا، الطريق العام، بعد فندق شتورا بارك، بناية الميس

- **Expected:** Chtaura - شتورا → BQ05
- **Why:** Chtaura main road.

### final-18 — review: pending

> Amioun, old town, 7ad kniset Mar Jirjis el Dahliz, beit el 7ajar

- **Expected:** Amioun - اميون → TR08
- **Why:** Amioun old town.

### final-20 — review: pending

> حلبا، الشارع العام، قرب سرايا حلبا، فوق صيدلية عكار

- **Expected:** Halba - حلبا or Akkar - عكار → TR02
- **Why:** Halba main street; the pharmacy name contains 'Akkar'. Both labels are TR02.

### final-22 — review: pending

> الكورة

- **Expected:** unresolved (may keep Koura - الكورة)
- **Why:** District name only. Accepted rule: a broad place-only destination stays unresolved; Koura may be kept as partial.

### final-23 — review: pending

> wara l furun, l bineye li feeha salon نسائي, طابق ٣ عالشمال

- **Expected:** unresolved
- **Must not choose:** Furn El Chebak - فرن الشباك
- **Why:** No locality: 'behind the bakery, the building with the ladies' salon'. 'furun' must not match Furn el Chebbak.

### final-24 — review: pending

> حي السلم، موقف الكوستا، زاروب الحلاق، بناية زعيتر

- **Expected:** Hay El Sellom - حي السلم → BM08
- **Why:** Hay el Selloum.

### final-27 — review: pending

> Zouk Mikael, autostrad, 7ad Sea Sweet, imm. Harb

- **Expected:** Zouk Mikael - ذوق مكايل → KS03
- **Why:** Zouk Mikael highway.

### final-28 — review: pending

> الدامور، الشارع الفوقاني، حد صيدلية الحياة، بناية البستاني

- **Expected:** Damour - الدامور → JY01
- **Why:** Damour upper street.

### final-30 — review: pending

> Raouche, Chouran st, near Bayview hotel, 7ad sakhret el raouche, imm. Saab

- **Expected:** Raoucheh - روشه → BM13
- **Why:** Raouche is listed as Raoucheh. Chouran street near the Pigeon Rocks.

## Medium confidence (14)

### dev-01 — review: pending

> Hamra, Bliss street, m2abil AUB main gate, bineyet l bank, 3rd floor

- **Expected:** El Hamra - حمرا → BM12
- **Also acceptable:** Ras Beirut - راس بيروت → BM13
- **Why:** Customer wrote Hamra. Bliss Street and the AUB main gate are formally in Ras Beirut, which the list puts on BM13, not BM12. Which route actually serves Bliss Street?

### dev-05 — review: pending

> جونية، حارة صخر، فوق أفران شمسين، بناية كرم، أول طابق عاليمين

- **Expected:** Haret Sakher - حارة صخر → KS04 (broader Jounieh - جونيه acceptable only as partial)
- **Must not choose:** Chamssine - شمسين, Hara Jbeil - حارة
- **Why:** Haret Sakher is named and is KS04; the broader Jounieh label is KS05. 'أفران شمسين' is a bakery brand, not the Bekaa village Chamssine.

### dev-09 — review: pending

> Choueifat, 3a tari2 l matar, 7ad حلويات البابا, bineyet al salam

- **Expected:** Es Shwayfate - الشويفات → BC11
- **Why:** Choueifat is listed as Es Shwayfate (no English 'Choueifat' spelling). The airport road and Al Baba outlet are unverified, but the town is explicit with a street-level clue.

### dev-18 — review: pending

> عاليه، بحمدون الضيعة، طريق العام، قرب فندق الشيراتون

- **Expected:** بحمدون or Bhamdoun el Mhatta - بحمدون المحطة → BC06
- **Must not choose:** Aley - عاليه
- **Why:** عاليه here is the district; the locality is Bhamdoun village (BC06). Aley town is BC07. The list's Arabic-only 'بحمدون' entry and Bhamdoun el Mhatta share BC06.

### final-03 — review: pending

> Dbayeh highway, 7ad Spinneys center 509, wara l parking

- **Expected:** Dbaiye - ضبية → BC01
- **Why:** Dbayeh is listed as Dbaiye. 'Dbayeh highway' with Spinneys is a known spot, but the highway passes several localities.

### final-07 — review: pending

> جبيل، حبوب، طريق مار شربل، بعد مستشفى سيدة المعونات، تاني مفرق عاليمين، بيت قرميد

- **Expected:** Habboub - حبوب → KS06 (broader Jbail - جبيل acceptable only as partial)
- **Why:** Jbeil with Habboub named; Habboub is KS06, Jbail KS01. Notre Dame des Secours hospital is on the Jbeil–Habboub edge, so the exact side is uncertain.

### final-13 — review: pending

> بعلبك، راس العين، حد البيادر، بناية اللقيس، طابق أول

- **Expected:** Baalbek - بعلبك → BQ02
- **Must not choose:** Ras el Ain - راس العين, El Ain - العين, Qasr - القصر
- **Why:** Ras el Ain is a Baalbek neighbourhood. The list's plain 'Ras el Ain' is near Sour (GZ05) and El Ain is in Hermel (BQ01).

### final-15 — review: pending

> طرابلس، ساحة التل، شارع رياض الصلح، حد قصر الحلو الحلاب، بناية علم الدين

- **Expected:** Tal - التل → TR05 (broader Tripoli - طرابلس acceptable only as partial)
- **Must not choose:** Qasr - القصر
- **Why:** Sahet el Tal in Tripoli. The list has Tal (TR05) separately from Tripoli (TR09). 'قصر الحلو' is a sweets shop, not the Bekaa village Qasr.

### final-16 — review: pending

> Broummana, Chahine Achkar st, near Printania Palace hotel, green gate

- **Expected:** Broumana - برمانا المتن → BC04
- **Must not choose:** Broummana Kfar Dibian - برمانا كفر ذبيان, Dahr Broummana - ضهر برمانا, Qennabet Broummana - قنابة برمانا
- **Map link supplied:** https://www.google.com/maps/search/?api=1&query=Broummana%20Hotel
- **Why:** Broummana main street near Printania. Three other Broummana entries sit on different routes. The map link is a search link, not a place.

### final-19 — review: pending

> زغرتا، المعردة، قرب مستشفى سيدة زغرتا، بناية فرنجية، طابق ٢

- **Expected:** Zgharta - زغرتا → TR06
- **Why:** Zgharta named. 'المعردة' has no list entry and could not be checked; Saydet Zgharta hospital is in Zgharta.

### final-21 — review: pending

> Adib Ishak street, Achrafye, 2nd floor, buzz Saliba

- **Expected:** Achrafiye - الاشرفية → BM01
- **Must not choose:** El Achrafiye - أشرفية المية ومية
- **Map link supplied:** https://www.google.com/maps/search/?api=1&query=adib%20Ishak%20street%2C%20Achrafye%2C%20beirut
- **Why:** Adib Ishak Street, Achrafieh. 'Achrafye' is another spelling. The map link is a search link and cannot be resolved.

### final-25 — review: pending

> Jdeideh, boulevar, m2abil el serail, 7ad mustachfa el 7ikme, taba2 4

- **Expected:** Jdaide el Meten - جديدة المتن → BM03
- **Must not choose:** Serail - سراي, Es Serail - السراي, Grand Serail - سراي الكبير
- **Why:** Jdeideh boulevard opposite the Metn Serail. Jdeideh is listed as Jdaide el Meten. The list's Serail entries are in Nabatieh and downtown Beirut; the current matcher wrongly picks one of them.

### final-26 — review: pending

> شارع مار الياس، حد الكنيسة، بناية الغزال، طابق تاني

- **Expected:** Mar Elias - مار الياس → BM11
- **Also acceptable:** unresolved
- **Must not choose:** Mar Elias Zahle - مار الياس زحلة, El Kneisse - الكنيسة
- **Why:** No city given. Mar Elias Street is best known in Beirut, but many towns have one, so staying unresolved is also acceptable. 'الكنيسة' is a landmark, not the North Lebanon village.

### final-29 — review: pending

> Hamra, rue Marोन النقاش, 7ad قصر بيت الدين, taba2 2

- **Expected:** El Hamra - حمرا → BM12
- **Also acceptable:** unresolved (may keep El Hamra - حمرا)
- **Must not choose:** Beit ed Dine - بيت الدين, Qasr - القصر
- **Why:** Hamra, Maroun Naccache street (the text contains a mistyped non-Arabic character). 'قصر بيت الدين' next door is read as a business name; Beiteddine itself is in the Chouf. Flagging the conflict and staying unresolved with Hamra is also acceptable.

## Low confidence (3)

### dev-07 — review: pending

> Dekweneh, 7ad Alfa, rue مار روكز, imm. Al Arz, GF

- **Expected:** Dekouane - دكوانة → BM05
- **Also acceptable:** Mar Roukoz - مار روكز → BM04
- **Why:** Customer wrote Dekwaneh (listed as Dekouane, BM05) and 'rue Mar Roukoz'. Mar Roukoz is a Dekwaneh neighbourhood, but the list puts it on BM04. Which route serves Mar Roukoz in Dekwaneh?

### dev-12 — review: pending

> المنصورية، نزلة المكلس، بناية الخوري، طابق أرضي، دق عالشباك

- **Expected:** Mansouriye - منصورية → BC02
- **Also acceptable:** unresolved (may keep Mansouriye - منصورية)
- **Must not choose:** Mansouri - المنصوري
- **Why:** Mansourieh is named with 'the Mkalles descent' and a building. Mansourieh–Mkalles–Daychounieh is one municipality, but the list splits Mansouriye (BC02) and Mkalless (BM05). I chose Mansourieh because it is the locality written first; staying unresolved is also defensible.

### final-14 — review: pending

> النبطية، شارع محمود فقيه، قرب السرايا، فوق مكتبة النجوم

- **Expected:** Nabatieh النبطية → GZ03
- **Also acceptable:** Serail - سراي or Es Serail - السراي → GZ02
- **Why:** Nabatieh city centre near the Serail. The list has Nabatieh on GZ03 but Nabatieh-context 'Serail' entries on GZ02. Which route serves central Nabatieh?
