# Geographic answer key — review sheet

Generated from `cases.json` by `answer_key.py --sheet`; edit the JSON, not this file.

**Status: partly reviewed by owner 2026-10-31; remaining cases pending.** 50 cases: 44 expected resolved, 6 unresolved. Confidence: 33 high, 14 medium, 3 low.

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

### dev-01 — review: corrected

> Hamra, Bliss street, m2abil AUB main gate, bineyet l bank, 3rd floor

- **Expected:** El Hamra - حمرا → BM12
- **Why:** Customer wrote Hamra; Bliss Street opposite the AUB main gate is served by the Hamra route BM12.
- **Owner:** owner review 2026-10-31: BM12 only.

### dev-05 — review: confirmed

> جونية، حارة صخر، فوق أفران شمسين، بناية كرم، أول طابق عاليمين

- **Expected:** Haret Sakher - حارة صخر → KS04 (broader Jounieh - جونيه acceptable only as partial)
- **Must not choose:** Chamssine - شمسين, Hara Jbeil - حارة
- **Why:** Haret Sakher is named and is KS04; the broader Jounieh label is KS05. 'أفران شمسين' is a bakery brand, not the Bekaa village Chamssine.
- **Owner:** owner review 2026-10-31: Clear: follow Haret Sakher, KS04.

### dev-09 — review: confirmed

> Choueifat, 3a tari2 l matar, 7ad حلويات البابا, bineyet al salam

- **Expected:** Es Shwayfate - الشويفات → BC11
- **Why:** Choueifat is listed as Es Shwayfate (no English 'Choueifat' spelling). The airport road and Al Baba outlet are unverified, but the town is explicit with a street-level clue.
- **Owner:** owner review 2026-10-31: All of Choueifat falls on BC11.

### dev-18 — review: confirmed

> عاليه، بحمدون الضيعة، طريق العام، قرب فندق الشيراتون

- **Expected:** بحمدون or Bhamdoun el Mhatta - بحمدون المحطة → BC06
- **Must not choose:** Aley - عاليه
- **Why:** عاليه here is the district; the locality is Bhamdoun village (BC06). Aley town is BC07. The list's Arabic-only 'بحمدون' entry and Bhamdoun el Mhatta share BC06.
- **Owner:** owner review 2026-10-31: BC06 correct.

### final-03 — review: confirmed

> Dbayeh highway, 7ad Spinneys center 509, wara l parking

- **Expected:** Dbaiye - ضبية → BC01
- **Why:** Dbayeh is listed as Dbaiye. 'Dbayeh highway' with Spinneys is a known spot, but the highway passes several localities.
- **Owner:** owner review 2026-10-31: There is a Spinneys in Dbayeh.

### final-07 — review: confirmed

> جبيل، حبوب، طريق مار شربل، بعد مستشفى سيدة المعونات، تاني مفرق عاليمين، بيت قرميد

- **Expected:** Habboub - حبوب → KS06 (broader Jbail - جبيل acceptable only as partial)
- **Why:** Jbeil with Habboub named; Habboub is KS06, Jbail KS01. Notre Dame des Secours hospital is on the Jbeil–Habboub edge, so the exact side is uncertain.
- **Owner:** owner review 2026-10-31: Habboub is specified; follow the most specific detail when available.

### final-13 — review: confirmed

> بعلبك، راس العين، حد البيادر، بناية اللقيس، طابق أول

- **Expected:** Baalbek - بعلبك → BQ02
- **Must not choose:** Ras el Ain - راس العين, El Ain - العين, Qasr - القصر
- **Why:** Ras el Ain is a Baalbek neighbourhood. The list's plain 'Ras el Ain' is near Sour (GZ05) and El Ain is in Hermel (BQ01).
- **Owner:** owner review 2026-10-31: Correct.

### final-15 — review: confirmed

> طرابلس، ساحة التل، شارع رياض الصلح، حد قصر الحلو الحلاب، بناية علم الدين

- **Expected:** Tal - التل → TR05 (broader Tripoli - طرابلس acceptable only as partial)
- **Must not choose:** Qasr - القصر
- **Why:** Sahet el Tal in Tripoli. The list has Tal (TR05) separately from Tripoli (TR09). 'قصر الحلو' is a sweets shop, not the Bekaa village Qasr.
- **Owner:** owner review 2026-10-31: Accepted.

### final-16 — review: confirmed

> Broummana, Chahine Achkar st, near Printania Palace hotel, green gate

- **Expected:** Broumana - برمانا المتن → BC04
- **Must not choose:** Broummana Kfar Dibian - برمانا كفر ذبيان, Dahr Broummana - ضهر برمانا, Qennabet Broummana - قنابة برمانا
- **Map link supplied:** https://www.google.com/maps/search/?api=1&query=Broummana%20Hotel
- **Why:** Broummana main street near Printania. Three other Broummana entries sit on different routes. The map link is a search link, not a place.
- **Owner:** owner review 2026-10-31: BC04; this kind of same-name ambiguity should be settled by Google evidence.

### final-19 — review: confirmed

> زغرتا، المعردة، قرب مستشفى سيدة زغرتا، بناية فرنجية، طابق ٢

- **Expected:** Zgharta - زغرتا → TR06
- **Why:** Zgharta named. 'المعردة' has no list entry and could not be checked; Saydet Zgharta hospital is in Zgharta.
- **Owner:** owner review 2026-10-31: المعردة could not be identified either, but the case should still resolve to TR06.

### final-21 — review: confirmed

> Adib Ishak street, Achrafye, 2nd floor, buzz Saliba

- **Expected:** Achrafiye - الاشرفية → BM01
- **Must not choose:** El Achrafiye - أشرفية المية ومية
- **Map link supplied:** https://www.google.com/maps/search/?api=1&query=adib%20Ishak%20street%2C%20Achrafye%2C%20beirut
- **Why:** Adib Ishak Street, Achrafieh. 'Achrafye' is another spelling. The map link is a search link and cannot be resolved.
- **Owner:** owner review 2026-10-31: Accepted.

### final-25 — review: confirmed

> Jdeideh, boulevar, m2abil el serail, 7ad mustachfa el 7ikme, taba2 4

- **Expected:** Jdaide el Meten - جديدة المتن → BM03
- **Must not choose:** Serail - سراي, Es Serail - السراي, Grand Serail - سراي الكبير
- **Why:** Jdeideh boulevard opposite the Metn Serail. Jdeideh is listed as Jdaide el Meten. The list's Serail entries are in Nabatieh and downtown Beirut; the current matcher wrongly picks one of them.
- **Owner:** owner review 2026-10-31: Jdeideh can be resolved even though the hospital could not be located; keep BM03.

### final-26 — review: corrected

> شارع مار الياس، حد الكنيسة، بناية الغزال، طابق تاني

- **Expected:** Mar Elias - مار الياس → BM11
- **Must not choose:** Mar Elias Zahle - مار الياس زحلة, El Kneisse - الكنيسة
- **Why:** No city given, but Mar Elias Street with its church is identifiable in Beirut (BM11). A good test of whether Google evidence settles a street-level address. 'الكنيسة' is a landmark, not the North Lebanon village.
- **Owner:** owner review 2026-10-31: Should resolve; this is the kind of address Google evidence is meant to settle.

### final-29 — review: corrected

> Hamra, rue Marोन النقاش, 7ad قصر بيت الدين, taba2 2

- **Expected:** El Hamra - حمرا → BM12
- **Must not choose:** Beit ed Dine - بيت الدين, Qasr - القصر
- **Why:** Hamra, Maroun Naccache street (the text contains a mistyped non-Arabic character). 'قصر بيت الدين' is a business next door; Beiteddine itself is in the Chouf and must not be chosen.
- **Owner:** owner review 2026-10-31: Resolves to Hamra BM12; no unresolved alternative.

## Low confidence (3)

### dev-07 — review: corrected

> Dekweneh, 7ad Alfa, rue مار روكز, imm. Al Arz, GF

- **Expected:** unresolved
- **Why:** Dekwaneh and rue Mar Roukoz point to two company areas on different routes (BM05, BM04); the owner judges this conflicting and unidentifiable.
- **Owner:** owner review 2026-10-31: Cannot be identified; Dekwaneh and Mar Roukoz conflict, so unresolved.

### dev-12 — review: corrected

> المنصورية، نزلة المكلس، بناية الخوري، طابق أرضي، دق عالشباك

- **Expected:** unresolved (may keep Mansouriye - منصورية)
- **Must not choose:** Mansouri - المنصوري
- **Why:** Locality is Mansourieh, but 'the Mkalles descent' straddles Mansouriye (BC02) and Mkalless (BM05) in the company list; the owner expects unresolved with Mansourieh kept.
- **Owner:** owner review 2026-10-31: It is Mansourieh, but the case should still end unresolved.

### final-14 — review: corrected

> النبطية، شارع محمود فقيه، قرب السرايا، فوق مكتبة النجوم

- **Expected:** Serail - سراي or Es Serail - السراي → GZ02 (broader Nabatieh النبطية acceptable only as partial)
- **Why:** Nabatieh with the Serail named. The company list's Nabatieh-context Serail entries are on GZ02; Nabatieh's own label (GZ03) is acceptable only as partial.
- **Owner:** owner review 2026-10-31: The Serail is clear; route GZ02.
