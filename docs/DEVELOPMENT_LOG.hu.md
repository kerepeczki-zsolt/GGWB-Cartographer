**Magyar** | [English](DEVELOPMENT_LOG.md)

# GGWB-Cartographer — fejlesztési összefoglaló



**Állapot:** 2026-12-20. Kísérleti kutatási rendszer, **nem kész, nem végleges**.

## Frissítés 2026-12-19 — friss érintetlen mérés 2. kör (állás; 2026-12-20-án változatlan)

**Állás: fő típus 19/23 jó (8 bizonyított, 11 kísérleti), 3 ❓, 1 ❌; alpopuláció 22/48 jó (mind kísérleti, bizonyított egy sincs), 8 ❓, 18 ❌. Együtt 71 sorból 41 ✅, 11 ❓, 19 ❌ (41 + 11 + 19 = 71).** Egy előléptetés történt; az alábbi korábbi frissítések történetiek, 2026-12-20-án is ez az állás.


2026-12-20-i célzott helyi javítás friss mérés után (csak helyi anyag, érintetlen teszt nélkül, állás változatlan 41/71 pipa, új szint nem született): Power_Line új delták −2,2/−2,8/−2,8 csak kalibrálásból választva; adaptív None_of_the_Above FP ensemble 4,5%, friss jelentésként ensemble 5,0% éppen kapun, de egy mag 5,7% továbbra is bukik, pozitív 0. violin_downconverted hiba oka detektorátvitel (L1 92,2%, H1 0/3), neg_crown FP frissen 7,9% kapu fölött, receptjelölt nincs. virgo_420 fizikai mentő döntés adaptív felismerés régi 86,4%, új 85,4%, FP változatlan, 90% kapu nem teljesül. Ismeretlen kalibrálás egyszerűsített meta-modellben: testvér-őr kedvező cserearány (+6,7 pp elutasítás, −1,2 pp ismert), magas bizalmú elfogadott csak nagy ismert-áron szorítható 2% közelébe; T3 59,4%/83,8% marad irányadó. Részletek: `trainingset/celzott-javitas-2026-12-20/jelentes-osszesito.md`.


- **Low_Frequency_Lines ✅ kísérleti (előléptetés), bizonyított nem:** friss érintetlen pozitív 500, kontroll 1800; felismerés magonként 91,0–94,2%, ensemble 464/500 = 92,8%; FP ensemble 22/1800 = 1,2%, legrosszabb címke Scattered_Light 9/300 = 3,0%. A kapu minden maggal és ensemble-lel teljesül; a bizonyított 95% felismerés nem teljesül (legjobb mag 94,2%). Korlát: O3b_H1 részpopuláció gyenge (ensemble 70,8%, n=48), címke önkéntes konszenzus, O4-állítás nincs.
- **Power_Line ❓ marad, szint nincs:** érintetlen pozitív minta 0, csak FP-oldal mérhető 2300 kontrollon; FP ensemble 18/2300 = 0,8%, vonalszerű 1/900 = 0,1%, de None_of_the_Above címkén ensemble 16/300 = 5,3% (kapu 5%, egy eseménnyel fölötte), egy mag 6,0% — címkénkénti kapu nem teljesül minden maggal. Felismerésről ebből a körből semmi nem mondható.
- **violin_downconverted ❌ marad:** friss érintetlen 54 pozitív, 230 kontroll; felismerés magonként 79,6–90,7%, ensemble 47/54 = 87,0%, FP ensemble 4/230 = 1,7% — felismerési kapu minden maggal nem teljesül. A gyűjtemény érintetlen maradéka gyakorlatilag kimerült.
- **virgo_420hz ❓ diagnosztika marad:** friss érintetlen 41 pozitív, 165 kontroll; felismerés 34/41 = 82,9% mindkét maggal és ensemble-lel, FP 0/165 — kapu nem teljesül, n<50 miatt szint nem adható, neg_line_other kontroll hiányzik. A virgo_480 ítélete változatlan.
- **Ismeretlen-elutasítás: friss pontozás nem történt, döntés kell.** A T3 reprodukálási kapu pontos: elutasítás 576/970 = 59,4%, ismert felismerés 6845/8170 = 83,8%. Friss Gold érintetlen anyag csak 125 eset 5 osztályban, a tervezett 17 osztályból 12-ben 0 — kiegyensúlyozott friss kör ezzel nem végezhető el. Kizárás lazítása csak kifejezett új engedéllyel és őszinte jelöléssel történhetne; az ilyen anyag érintetlennek nem nevezhető.
- Protokoll letöltés előtt rögzítve, befagyasztott modellek és küszöbök, hangolás nélkül, szivárgás azonosítóban, URL-ben és kép-hashben 0. A mért friss halmazok mostantól adaptív anyagok. Külső írás, feltöltés, megosztás, emberi címke és Gemini nem történt.

## Frissítés 2026-12-19 — fizikai segédág valódi receptben (csak helyi anyag, érintetlen teszt nélkül)

Valódi merged12 receptben, párosítva: nullázott segédág adaptív fókusz kiegyensúlyozott pontosság 71,70%, fizikai segédággal 72,00% (+0,30 pp), validáción +0,11 pp. Előre rögzített +1 pp szabály nem teljesült, nem átvéve álló jelöltnek. LFL 91,8%→92,0%, Scattered_Light 95,0%→96,0%, Power_Line 100%, Whistle 0% mindkettő. Állás változatlan 40/71 pipa, új szint nincs.

## Frissítés 2026-12-19 — fizikai jellemzők 2. próba (csak helyi anyag, érintetlen teszt nélkül)

Fizikai jellemzők CNN-tanításba építve javítottak: A fő típusok (teszt 327) 83,2%-ról **86,6%**-ra (+3,4 pp), B vonalas határ Violin_Mode-dal (teszt 648) 83,7%-ról **88,7%**-ra (+5,0 pp), kalibrálón is ugyanaz az irány. Fizikai kapuőr a kész CNN bizonytalan eseteire nem javított (96,9% maradt, küszöb csak kalibrálón választva), nem átvéve. Állás változatlan: fő típus 18/23 jó, alpopuláció 22/48 jó, együtt 40/71 pipa; új szint nem született, minden szám adaptív.

## Frissítés 2026-12-19 — fizikai jellemzők első mérése (csak helyi anyag, érintetlen teszt nélkül)

Zsolt ötlete: képfelismerés mellé fizikai jellemzők (vonal útja, frekvencia-csúszás, vastagság, fényesség, időtartam, felharmonikus). Állás változatlan: fő típus 18/23 jó, alpopuláció 22/48 jó, együtt 40/71 pipa; új szint nem született, minden szám adaptív.

- A fő típusok (teszt 327): kép önmagában 75,9%, fizikai önmagában 78,7%, együtt **81,6%** kiegyensúlyozott pontosság (+5,7 pp) — előre rögzített szabály szerint javítás.
- B vonalas határ Violin_Mode-dal (teszt 648): kép 75,0%, fizikai 77,1%, együtt **79,4%** (+4,4 pp) — javítás. A kész CNN 96,9% mellett utólagos összefűző réteg 96,1%-ra rontott, nem átvéve; következő próba jellemzők CNN-tanításba építése vagy fizikai kapuőr bizonytalan esetekre.
- C Wandering_Line (teszt 23, kontroll 600): fizikai felismerés 69,6%, FP 1,8%; CNN 78,3%, FP 0,2%; átlag FP 0/600, de felismerés 69,6% — kapu nem teljesül.
- D alpopulációk (teszt 215): kép 84,5%, fizikai 85,2%, együtt 88,5% teszten, de kalibrálón nem javult, ezért előre rögzített szabály szerint nem bizonyított javítás.

## Frissítés 2026-12-19 — 6. helyi javítási kör (csak helyi anyag, érintetlen teszt nélkül)

Állás változatlan: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 22/48 jó, mind kísérleti, 8 ❓, 18 ❌; együtt 71 sorból 40 ✅, 12 ❓, 19 ❌. Új szint nem született, minden szám adaptív anyagon értendő, előléptetés csak érintetlen teszttel adható.

- Low_Frequency_Lines ❓: EMA erősség / tanulási ütem 2×2 párosított rács, választás csak kalibráláson, választott P2 (EMA 0,995, lr 1e-3). Adaptív ensemble felismerés 92,0% (460/500, volt 91,2%), Scattered_Light FP 4,5% (volt 3,5%), FP összesen 0,9%; egy mag felismerésben 89,2%, egy mag Scattered FP-ben 6,5% bukik — kapu minden maggal nem teljesül, szint nincs, szivárgás 0.
- Ismeretlen-elutasítás kísérleti-gyenge, javult: erősebb osztályozó testvér-jellemzőkön, belső kalibrálással választva elutasítás 42,5% (412/970, volt 39,7%), testvér 39,0% (volt 35,1%), ismert felismerés 73,5%; globális küszöbbel 45,6%. 1400_Ripple–No_Glitch pár-határ céljában bukik (1400_Ripple 0/50), nem átvéve. Kapu (95% / 90%) nem teljesül.
- virgo_420hz ❓: reprezentatív FP-proxy helyi profilokból is igazoltan a küszöb-út kimerült, választott érték a régi; ensemble 84,7% (50/59), FP kontrollon 2,1%, proxy-FP 3,9%. virgo_480hz ✅ régi módszer reprodukálva 93,3%, ítélete változatlan.
- Chirp ❓ / Blip_Low_Frequency ❓ / Wandering_Line ❌: szintváltás nincs. Chirp helyi páros anyag kimerült, új mérés nem futott; Blip_Low_Frequency emberi címkés helyi esemény 0; Wandering_Line új D recept keresztellenőrzésben 90,3%, de előre rögzített váltási szabályt nem teljesítette, A marad (adaptív 78,3%, FP 1/600).

## Frissítés 2026-12-19 — 5. helyi javítási kör (csak helyi anyag, érintetlen teszt nélkül)

Állás változatlan: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 22/48 jó, mind kísérleti, 8 ❓, 18 ❌; együtt 71 sorból 40 ✅, 12 ❓, 19 ❌. Új szint nem született, minden szám adaptív anyagon értendő, előléptetés csak érintetlen teszttel adható. loud_50hz definíciódöntésre vár, ebben a körben kimaradt.

- Low_Frequency_Lines ❓: EMA-súlyátlagolás (kalibráláson választva, 6 előre rögzített mag) a magszórást csökkentette (kalibráló terjedelem 8,5 → 3,4 százalékpont), ensemble felismerés 91,2%, Scattered_Light FP 3,5%, de egy mag felismerésben (88,8%), egy mag Scattered_Light FP-ben (6,0%) bukik — kapu minden maggal nem teljesül, szint nincs.
- Ismeretlen-elutasítás kísérleti-gyenge: testvér-tudatos jellemzőkkel testvér-elutasítás 31,4%-ról 35,1%-ra javult, összesen 39,7%, ismert felismerés 73,7%; felülsúlyozás és kockázatarányos küszöb-elosztás rontott, nem átvéve. Kapu (95% / 90%) nem teljesül.
- virgo_420hz ❓: szabály bizonytalansági küszöbeinek kalibrálása nem javított, a választott érték a régi maradt; ensemble 84,7% (50/59), FP 2,1%, felismerési kapu nem teljesül. virgo_480hz ✅ régi módszer reprodukálva 93,3%, ítélete változatlan.
- violin_downconverted ❌: 4 előre rögzített magból 3 és az ensemble kapuszámon (ensemble felismerés 95,1%, FP 3,9%), de egy mag FP 5,03% (9/179), egyetlen esettel kapu fölött — kapu minden maggal nem teljesül.

## Frissítés 2026-12-19 — 4. helyi javítási kör (csak helyi anyag, érintetlen teszt nélkül)

Állás változatlan: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 22/48 jó, mind kísérleti, 8 ❓, 18 ❌; együtt 71 sorból 40 ✅, 12 ❓, 19 ❌. Új szint nem született, minden szám adaptív anyagon értendő, előléptetés csak érintetlen teszttel adható.

- Low_Frequency_Lines ❓: átrendezett adag (R1, csak kalibráláson választva) Scattered_Light hamis pozitív ensemble 5,5%-ról 2,5%-ra, FP összesen 0,8%, de felismerés 92,8%-ról 90,8%-ra esett, egyik mag 86,4% — kapu minden maggal nem teljesül, R1 nem átvéve álló modellnek.
- Ismeretlen-elutasítás kísérleti-gyenge: belső kalibrálási korrekcióval 40,3% osztályküszöbbel / 42,1% globálissal, ismert felismerés 73,9%; szimmetrikus testvér-definícióval testvér 31,4%, nem-testvér 58,2%. Kapu (95% / 90%) nem teljesül.
- virgo_420hz ❓: javított küszöbválasztással ensemble 84,7% (50/59), FP 2,1%; 90%-os kapu nem teljesül. virgo_480hz ✅ régi módszer reprodukálva 93,3%, új küszöb nem kerül át.
- violin_downconverted ❌: helyi kontroll bevonásával ensemble FP 9,4%-ról 4,5%-ra (visszatartott 179 kontroll), felismerés 98,4%, de egyik mag FP 6,1% — kapu minden maggal nem teljesül.
- loud_50hz ❓: definíció szerinti szétválasztás döntés nélkül nem mérhető, nincs esetenkénti Hz-metaadat; definíciódöntés kell a 46–50 Hz szomszédról.

## Frissítés 2026-12-19 — 3. helyi javítási kör (csak helyi anyag, érintetlen teszt nélkül)

- **Állás változatlan: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), alpopuláció 22/48 jó kísérleti, együtt 40/71 pipa.** Új szint nem született; minden szám adaptív anyagon értendő.
- **Power_Line ❓:** szélesebb delta-rács (−2,5…0,0), választás csak OOF kalibrálásból: delták −1,9/−2,5/−2,5. Adaptív ensemble hamis pozitív 0,6%-ról 0,3%-ra, vonalszerű 0/900, felismerés 55/56 változatlan; kapu már csak None_of_the_Above Wilson-felsőn bukik (5/100, 11,2% > 10%).
- **Low_Frequency_Lines ❓:** kétparaméteres határ nem javított (ensemble Scattered_Light hamis pozitív 5,5%-ról 6,0%-ra), nem vesszük át, álló határ delta 0; következő lépés átrendezett adagú újratanítás.
- **Ismeretlen-elutasítás, kísérleti-gyenge:** a 43,3% → 35,6% visszaesés 95%-a szivárgás volt (71,5/75 esemény), nem tanítás. Kalibrálási korrekcióval elutasítás 33,1% pontos 95,0% elfogadással; testvér 23,8%, nem-testvér 44,4% (tiszta referencia). Kapu (95% / 90%) nem teljesül.
- **virgo_420hz_sdb1_line ❓:** valószínűség-alapú beengedés rontott (ensemble 42,4%, hamis pozitív 0,6%), nem vesszük át; régi szűk kapuőr 79,7% marad kiindulás. virgo_480hz ✅ régi módszer reprodukálva (93,3%, hamis pozitív 1/514), ítélete változatlan.

## Frissítés 2026-12-19 — 2. helyi javítási kör (csak helyi anyag, érintetlen teszt nélkül)

- **Állás változatlan: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 22/48 jó (mind kísérleti), 8 ❓, 18 ❌. Együtt 71 sor: 40 ✅, 12 ❓, 19 ❌.** Új szint ebben a körben nem született, mert érintetlen teszt nem volt; minden szám adaptív / korábban mért anyagon értendő.
- **Power_Line ❓, szint nélkül:** új delta −1,0 minden magnál, csak kalibrálásból választva. Adaptív ensemble hamis pozitív 2,6%-ról 0,6%-ra, vonalszerű 3,0%-ról 0,4%-ra esett, felismerés változatlan 55/56. A kapu még bukik a None_of_the_Above címkén: ensemble 5,0%, magas bizalmú hamis pozitív 3,0% (kapu 2%), Wilson-felső 11,2% (kapu 10%).
- **Low_Frequency_Lines ❓, szint nélkül:** delta-only javítás kalibráláson lehetetlennek bizonyult (a felismerési padló és a címkénkénti hamis-pozitív korlát egyszerre nem teljesíthető), delta változatlan 0. Számok változatlanok: ensemble felismerés 92,8% (464/500), hamis pozitív összes 1,4%, Scattered_Light címkén 5,5% ensemble (7,5% egyik maggal) — címkénkénti kapu bukik.
- **Ismeretlen-elutasítás, kísérleti-gyenge:** elsődleges ponton nincs javulás. Tisztább, szivárgásmentes rendben a referencia-ág 35,6% elutasítást adott (345/970), ezért a korábbi 43,3% óvatosan kezelendő, nem biztos kiindulás. Legjobb új ág (D): elutasítás 33,3% (323/970), ismert felismerés 74,6%, AUROC 0,851. Kapu (elutasítás legalább 95%, ismert felismerés legalább 90%) nem teljesül.
- **violin_downconverted ❌:** ensemble felismerés 98,4% (60/61), de hamis pozitív 9,4% (39/414) — hamis-pozitív kapu bukik.
- **virgo_420hz_sdb1_line ❓, kapu ebben a körben nem teljesül:** régi szűk kapuőrrel ensemble felismerés 74,6% (44/59), hamis pozitív 0,2% (1/512) — felismerési kapu bukik. A virgo_480hz ✅ kísérleti ítélete a régi módszerre vonatkozik és változatlan; az új összevont módszer azt rontotta (88,3%), ezért nem vettük át.
- **loud_50hz ❓, kapu ebben a körben nem teljesül:** tiszta, kép-hash ellenőrzött teszten ensemble felismerés 87,5% (14/16, magok 93,8% / 75,0%), hamis pozitív 2,2% (4/184) — felismerési kapu minden maggal nem teljesül.
- Letöltés, telepítés, feltöltés, külső írás, megosztás, emberi címke és Gemini nem volt. Szinthez továbbra is érintetlen friss teszt kell, engedélyköteles lépéssel.

## Frissítés 2026-12-19 — friss érintetlen előléptetési mérés

- **Szigorú összesítés: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 22/48 jó (mind kísérleti), 8 ❓, 18 ❌. Együtt 71 sor: 40 ✅, 12 ❓, 19 ❌.** Egy előléptetés történt: pizzicato ✅ kísérleti.
- **Pizzicato ✅ kísérleti:** friss érintetlen 182 teszt, felismerés 96,7% / 95,6%, ensemble 96,2%, hamis pozitív 0/293 minden maggal. Bizonyított szint nem adható, címke szakértői gyűjteménycímke.
- **Low_Frequency_Lines ❓, szint nélkül:** friss 500, felismerés 90,0% / 95,0%, ensemble 92,8%, hamis pozitív összes ensemble 1,4%, de Scattered_Light címkén 5,5% ensemble (7,5% egyik maggal): címkénkénti FP-kapu bukik.
- **Power_Line ❓, szint nélkül:** valóban érintetlen biztos anyag csak 56 esemény (H1 4, L1 52), ensemble felismerés 55/56, hamis pozitív összes 2,6%, de címkénként 1080Lines 7,5%, No_Glitch 6,0%, None_of_the_Above 15,0%: kapu bukik, H1 minta nem bizonyíték.
- **Fairy és emma_gnarly ❓:** gyűjtemény kimerült, friss pozitív 0, előléptetés nem adható. Friss kontrollon (293) fairy hamis pozitív ensemble 4,4%; emma ensemble 4,4%, de egyik mag 9,9%.
- Protokoll letöltés előtt rögzítve, befagyasztott modellek, hangolás nélkül, szivárgás azonosítóban és kép-hashben 0. Feltöltés nem történt.

## Frissítés 2026-12-19 — javítási kör helyi anyaggal

- **Szigorú összesítés: fő típus 18/23 jó (8 bizonyított, 10 kísérleti), 4 ❓, 1 ❌; alpopuláció 21/48 jó (mind kísérleti), 9 ❓, 18 ❌. Együtt 71 sor: 39 ✅, 13 ❓, 19 ❌.** Pizzicato és fairy ❌-ből ❓-be lépett (kapuszám/közel korábban mért teszten), ✅ előléptetés érintetlen teszt hiányában nincs.
- **Low_Frequency_Lines ❓:** 1200-as vonalszerű adag kalibráláson választva; adaptív anyagon felismerés 91,6% / 95,8%, ensemble 93,8% (500), hamis pozitív ensemble 1,5% (1000). Kísérleti kapuszámok teljesülnek, szint érintetlen teszt hiányában nem adható.
- **Power_Line ❓:** delta csak kalibráláson; felismerés H1 250/250, L1 250/250; hamis pozitív 5,9%-ról 3,2%-ra, vonalszerű 10,3%-ról 5,1%-ra javult adaptív anyagon. Kapu címkénkénti/Wilson-részekben továbbra sem teljesül, érintetlen kontroll nincs.
- **Gyenge alpopulációk hosszabb tanítása:** pizzicato ensemble 94,3%, hamis pozitív 0% (újra mért 88); fairy ensemble 94,5%, hamis pozitív 3,9%, egy mag 5,6%; violin_downconverted ensemble 78,7% ❌; virgo_420hz ensemble 88,3%, hamis pozitív 5,8% ❌ (javított kapuőr rontott, régi szűk kapuőr tartandó); emma_gnarly ensemble 92,9% kis teszten ❓; loud_50hz ensemble 85,7% ❌, teszt kép-hash szennyezett.
- **Ismeretlen-elutasítás:** 36,4%-ról 43,3%-ra javult (420/970), ismert felismerés 72,3%-ról 73,0%-ra; kapu (95% / 90%) továbbra sem teljesül, kísérleti-gyenge.
- Külső letöltés, telepítés, feltöltés, külső írás, emberi címke, Gemini nem volt. Döntő következő lépés több osztálynál: érintetlen teszt engedélyezett forrásból, befagyasztott modellekkel, hangolás nélkül.

## Frissítés 2026-12-18 este — három engedélyezett kör

- **Low_Frequency_Lines vonalszerű tanító bővítés + friss mérés: gyenge,
  szint nélkül, fordítva mint előzőleg.** Hamis pozitív friss 1000-es
  negatív kontrollon 1,0% / 0,7%, ensemble 0,8% (kapu legfeljebb 5%;
  előzőleg ensemble 9,7%), de friss 500-as felismerés 91,2% / 84,8%,
  ensemble 89,2% — minden magra és ensemble-re legalább 90% kellene
  kísérleti szinthez. A 1600 vonalszerű tanító példa a 407
  Low_Frequency_Lines tanító mellé túl erős volt, a határ eltolódott.
  Szivárgás 0, minta O1–O3, O4 állítás nincs.
- **Power_Line bővített anyag + új érintetlen kontroll: kapu nem
  teljesül, kísérleti-gyenge.** Friss felismerés H1 250/250 és L1
  250/250 = 100% mindenhol, félretett Scratchy hamis pozitív 0/252
  (egy kivétel 1/252), de hamis pozitív átköltözött vonalszerű
  típusokra: friss nem-Power_Line 100/1700 = 5,9%, vonalszerű
  72/700 = 10,3% (ensemble, delta-szabály); vétó javít (71/1700), kapu
  ott is bukik. Friss Scratchy/Air a helyi poolban nincs, ez korlát.
  Szivárgás 0.
- **Chirp két detektoros egyidejűségi próba: kapu teljesült ezen a
  mintán, kísérleti szint, nem bizonyított.** Zaj hamis pozitív 0/20;
  glitch hamis pozitív összesen 1/80 = 1,25%, típusonként blip 0/20,
  scattered 0/20, lf_burst 0/20, line 1/20 = 5,0% éppen kapun belül
  (egy detektoros körben blip/scattered 8,3% volt). Felismerés rho=12
  mellett BBH 60/60 = 100%, BNS 39/40 = 97,5%; rho=16 mellett 100%;
  rho=8 összesen 72%. Korlát: kis minta (20 teszt pár helyi anyagból),
  szintetikus glitch, egyenlő detektor-erősség, Virgo nincs mérve.
- **Szigorú összesítés változatlan:** fő típus 18/23 jó (8 bizonyított,
  10 kísérleti), 4 ❓, 1 ❌; alpopuláció 21/48 jó (mind kísérleti),
  7 ❓, 20 ❌. A Chirp sablonág kísérleti kapuja a fő típusok szigorú
  számába nem került be külön jó típusként, mert kis mintás,
  szintetikus glitch-es próba; nagyobb friss minta kell.

## Frissítés 2026-12-18 — szigorú összesítés számokkal

- **Fő típus: 18/23 jó** (8 bizonyított, 10 kísérleti), **4 ❓**
  (Power_Line: H1 94,4% mindkét maggal, hamis pozitív kapu bukik;
  Low_Frequency_Lines: ensemble 95,8%, hamis pozitív 9,7%, kapu bukik;
  Chirp: beültetett BBH 97,2%, BNS 100% rho=12-nél, de glitch hamis
  pozitív típusonként 8,3%, kapu bukik; Blip_Low_Frequency:
  kísérleti-gyenge, ensemble 99,1% és hamis pozitív 1,3% csak gépi
  pszeudocímkén mért egyezés, emberi címkés teszt nincs),
  **1 ❌** (Wandering_Line: ensemble 78,3%, adaptív teszt 23, hamis pozitív 1/600, 2026-12-19).
- **Tomte bizonyított** friss O1–O3 mintán (500 teszt): 99,4% és 99,6%,
  ensemble 99,4%. Ez nem O4 bizonyíték.
- **Alpopuláció: 21/48 jó, mind kísérleti szinten** (bizonyított egy
  sincs), **7 ❓** közel/folytatandó, **20 ❌**. A 2026-12-18-i gyenge
  kör 28 osztályából 1 ment át kísérleti szinten:
  virgo_480hz_ssfs_line 93,3% minden maggal, hamis pozitív 0,2%,
  érintetlen teszt 60, csak kombinált CNN-kapuőr + mért frekvencia
  módszerrel. A címkék szakértői gyűjteménycímkék, több futás
  alultanított volt: a gyenge eredmények egy része alsó becslés.
  Őszinte megjegyzés: a gyenge kör jelentésének fejléce 9 ❓ / 18 ❌
  összesítést írt, de soronkénti ítéletei 7 ❓ / 20 ❌ arányt adnak;
  ez a csomag a soronkénti ítéleteket követi.
- **Technoszignatúra sablonágak (5 ág): kaput 2 teljesített kísérleti
  szinten** (RAMAcraft 100% rho=12-nél, hamis pozitív 0/24; ismeretlen
  korrelált kitörés 91,7%, P1 riasztás emberi ellenőrzésre),
  **3 nem teljesítette** (warp-analóg 52,9%, Messenger-analóg 0/96,
  GW-adó-analóg 4,2%). Idegen eredetet egyik ág sem állít, bizonyított
  mesterséges gravitációshullám-jel nincs.
- **Webes privát rendszer elkészült**, nyilvános megosztás nélkül.
  
## Mi ez egyszerűen?

A GGWB-Cartographer gravitációs hullám detektorok (Hanford H1, Livingston L1,
Virgo V1) zajhibáit, úgynevezett glitchjeit osztályozza négyablakos
spektrogramképekből (0,5 / 1 / 2 / 4 másodperces ablak). A rendszer nem csak
egy osztályt mond: az első három lehetőséget adja meg bizalom százalékkal,
bizonytalan esetben ezt külön jelöli és emberi ellenőrzésre irányít, és
magyarázatot ad hozzá a belső tudásbázisból: miért ez az alak, mi döntene a
nehéz határon. Okot segédcsatorna és mérnöki napló nélkül nem állít;
az egybeesés korreláció, nem okbizonyíték.

Hosszú távú cél: detektoronként és futamonként osztályozó alpopulációkkal,
diagnosztikával, végül detektorközi korrelált ismeretlen jelek és a
sztochasztikus gravitációshullám-háttér keresése. **Őszinte korlát: a
rendszer ma még nem képes sztochasztikus háttér keresésére.** Az osztályozó
az első lépcső.

## Munkarend és minőségi mérce

- Csak biztos címkével tanítunk; bizonytalan címkét őszintén elvetünk.
  Gépi pszeudocímke elsődleges tanításba nem kerül.
- Minden forrást ellenőrzünk, a tapasztalt gyűjteménykészítőket is; ők is
  emberek, tévedhetnek. Gyűjteménycímke nem bizonyíték önmagában:
  tisztaság-ellenőrzés, deduplikálás, negatív kontroll és kapu kell hozzá.
- Kapu előre rögzítve, utólag nem lazítható: felismerés (recall) legalább
  90% kísérleti, legalább 95% bizonyított szinten; hamis pozitív legfeljebb
  5%; legalább 90% bizalmú hamis pozitív legfeljebb 2%; Wilson 95% felső
  határ legfeljebb 10%; minden tanítási magra (seed) és az együttes
  döntésre (ensemble) is teljesülnie kell.
- Küszöböt eredmény ismeretében nem hangolunk, modellt vagy magot nem
  cserélünk a szebb számért, eseményt utólag nem dobunk ki.
- Cél a szinte hibamentes, 100%-ot megközelítő felismerés minden fő
  típusnál és alpopulációnál. 100%-ot becsületesen nem ígérünk; kapukkal
  és bizonytalanság-jelöléssel közelítjük. Ahol a minta kicsi, azt
  kiírjuk, nem mondunk biztosat.
- Szivárgás-ellenőrzés minden mérésnél: azonosító- és kép-hash-átfedés
  a tanító/validáció/teszt/kontroll halmazok között 0 kell legyen.

## Bizonyított rész (elsődleges modell)

O4 v9 modell, 9 osztály, önkéntes konszenzus címkével:

- Teszt: 382 esemény, pontosság **97,64%** (373/382), balanced accuracy
  0,975, macro F1 0,977, 95% intervallum 96,1–99,0%.
- H1 98,03% (n=203), L1 97,21% (n=179). Kalibráció ECE 0,021.
  Legalább 90% bizalomnál lefedettség 92,1%, pontosság 99,15%.
- Osztályonkénti felismerés: Extremely_Loud 100% (n=47),
  Low_Frequency_Burst 100% (n=39), Blip 98,3%, No_Glitch 98,3%,
  Scattered_Light 98,3%, Koi_Fish 96,7%, Repeating_Blips 93,2%
  (leggyengébb bizonyított), Power_Line 92,3% (n=13, csak L1),
  Blip_Low_Frequency a 2026-12-17-i modellben n=1 volt (nem bizonyíték); 2026-12-18-án gépi pszeudocímkén ensemble 99,1% (teszt 220), kísérleti-gyenge.
- **Nagy friss O4 minta (2026-12-17):** Blip 96,2% (993 teszt),
  Koi_Fish 95,3% (984), Scattered_Light 99,6% (469); összesített
  pontosság 96,46%. Mindhárom osztály 90%-os és 95%-os kaput is
  teljesít. Korlát: a minta szinte teljesen O4a, Scattered_Light szinte
  csak H1, ezért nem az egész O4 futamra egyformán érvényes.
- Korlátok: a címke önkéntes konszenzus, nem szakértői talajigazság;
  a 382-es teszt 369 eseményes része korábbi szakaszban már mérve volt;
  11 O4 osztály bizonyított szinten továbbra is hiányzik ebből a
  modellből. Összehasonlításként a Gravity Spy O4 osztályozója
  (Wu et al. 2025) 94,1% pontosságot ért el 23 osztályon — a mi
  97,64%-unk 9 osztályon közvetlenül nem összevethető vele.

## Kísérleti rész (kaput teljesít, jelöléssel használható)

- **Hiányzó fő típusok nyers önkéntes anyagból** (nem O4 bizonyíték,
  korszak/detektor-átvitel nem bizonyított): Paired_Doves 95,0% (n=40),
  1400Ripples 100% (n=100), Whistle 95,9–99,3% (n=145),
  Fast_Scattering/CROWN 97,0–98,0% (n=99), Helix 100% mindkét maggal
  (50/50, kontroll hamis pozitív 0,49% / 1,97%), Light_Modulation
  97,5% mindkét maggal (39/40, kontroll hamis pozitív 0,33% / 1,15%),
  Tomte bizonyított friss O1–O3 mintán (500 teszt) 99,4% / 99,6%,
  ensemble 99,4% (nem O4 bizonyíték). Mindkét maggal kaput teljesít, kísérleti szinten.
- **Ritka osztályok másodlagos modell:** 1080Lines 34/34, Scratchy
  18/18, Air_Compressor 11/11, Wandering_Line ensemble 73,9% (2026-12-18), 78,3% helyi javítással (2026-12-19, adaptív teszt 23, FP 1/600), kapu nem, ❌, Violin_Mode friss
  mintán 94,4–95,6% gyűjteménycímkével (nem konszenzus). Minta kicsi,
  magszórás van (82,7–93,3% a 75 eseményes mérőhalmazon).
- **Alpopulációk (2026-12-18):** 21/48 jó, mind kísérleti szinten
  (bizonyított egy sincs), 7 ❓, 20 ❌. Új jó: virgo_480hz_ssfs_line
  93,3% minden maggal, hamis pozitív 0,2%, érintetlen teszt 60, csak
  kombinált CNN-kapuőr + mért frekvencia módszerrel. Altípus nem pótol
  fő típust. Tesztjük jellemzően kicsi (11–15 esemény), ezért irányadó,
  nem bizonyíték; több 2026-12-18-i futás alultanított volt.
- **Chirp (valódi jel) ❓:** beültetett BBH 97,2%, BNS 100% rho=12-nél,
  de glitch hamis pozitív típusonként 8,3%, kapu bukik. Korábban csak
  együttes döntés + rögzített 0,86 küszöb volt használható. Friss zajon hamis pozitív 4/288 = 1,39% (Wilson-felső
  3,52%), beültetett közepes BBH jel felismerése 72,9–75,0%. Egyetlen
  mag önmagában kapu fölött lehet (5,56%), Virgo (V1) nem
  bizonyított, valós Chirp felismerés alacsony (22/61). BNS
  felismerés javult, de zajon a hamis riasztás blokkolja, kapu nem.
  A GW sablonág korábbi 29/30 eredménye zajszint-hiba miatt nem
  bizonyíték. Julio GW150914-ellenőrzése: Chirp H1 94,13%, L1
  95,26%, tanult példa korláttal, nem friss bizonyíték. Korábbi hibás
  Chirp-következtetést (fehér sáv jegy tanulása) visszavontuk; az a
  modell nem használható.
- **Vonalas határ** (1400Ripples / Whistle / Violin_Mode / 1080Lines /
  Pizzicato): ensemble kiegyensúlyozott pontosság 98,25%; Violin_Mode
  és Pizzicato minden maggal még nem teljesít kaput. A
  bizonytalanság-jelölés a nehéz eseteket emeli ki: jelölt esetek
  pontossága 70,5%, nem jelölteké 99,0%.

## Gyenge vagy elvetett rész (őszintén)

- **Helix és Light_Modulation:** újratanítás után kísérleti kaput
  teljesít (Helix 50/50 mindkét maggal, kontroll hamis pozitív
  0,49% / 1,97%; Light_Modulation 39/40 mindkét maggal, kontroll hamis
  pozitív 0,33% / 1,15%). Nem O4 bizonyíték, korszak/detektor-átvitel
  nem bizonyított.
- **Power_Line ❓:** H1 felismerés 94,4% mindkét maggal (H1 teszt 18),
  de hamis pozitív kapu bukik. Korábban (2026-12-17) 77,8–88,9% volt.
- **Tomte fő típusként ✅ bizonyított** friss O1–O3 mintán (500 teszt):
  99,4% / 99,6%, ensemble 99,4%; nem O4 bizonyíték.
- **Low_Frequency_Lines fő típusként ❓:** friss 500 teszten ensemble
  95,8%, hamis pozitív 9,7%, kapu bukik. Korábban 79,7% / 88,2% volt.
  Altípusként (lfl_sans_cap) ❓, friss teszt nincs.
- **Ismeretlen / egyik sem kezelés:** kísérleti védelem van
  (valószínűség-küszöb), de kapuszintű bizonyítás nincs: korábban
  elutasítás 22–23%, magas bizalmú elfogadott ismeretlen 12,9% a 2%
  kapu helyett; ismeretlen-elutasítás 36,4% (2026-12-18; korábban 18,8%), kapu nem.
- **Szigorú összesítés (2026-12-18):** fő típus 18/23 jó (8 bizonyított,
  10 kísérleti), 4 ❓, 1 ❌; alpopuláció 21/48 jó (mind kísérleti),
  7 ❓, 20 ❌.
- **Elvetett altípusok** kapu vagy tisztaság miatt, önálló osztályként
  nem javasoltak: agriculture_fast_scattering, scratchy_to_drenched,
  virgo_meadow, virgo_west_end_roll, fireball_kulso (virgo_480hz_ssfs_line
  2026-12-18-án kísérleti szinten átment; virgo_420hz_sdb1_line,
  loud_50hz és emma_gnarly_whistles ❓ közel/folytatandó),
  lion_virgo_peanuts, lion_line_256hz és továbbiak a táblázatban.

## Nagy mintás mérés

- 500-as, majd 1000-es friss minta osztályonként, ahol volt biztos
  anyag; összesen 13 174 használható esemény az 1000-es O1–O3
  korszakátviteli mérésben (pontosság 54,80% O4 v9 modellel — ez
  átvitel, nem O4 bizonyíték; a nem tanított osztályok felismerése
  0%, ahogy várható). Korszakátvitelben kaput teljesít Extremely_Loud
  94,1%, Low_Frequency_Burst 91,5%, Scattered_Light 99,3%.
- 1000-es friss teszt pool szintjén 12 osztályra elérhető; 9 ritka
  osztályra még 500-as sem, mert biztos anyag kevés vagy a friss pool
  elfogyott. Altípusoknál 500-as friss teszt jelenleg nem létezik.
- Szigorúbb szivárgás-ellenőrzés 38 nem teljesen friss eseményt talált
  az 500-as mintában; kizárás után n=6962, kapuítéletek változatlanok.
  Ezt a javítást a jelentések tartalmazzák.

## Diagnosztika és tudásbázis

- Saját spektrogram-készítés és Q-meghatározás kapuval bizonyítva:
  saját Q egyezése 93,0% (66/71), friss mintán osztályegyezés 94,3%
  (33/35) a Gravity Spy képekkel. Korlát: minta kicsi, O3-as, 4096 Hz
  GWOSC kiadásból, 2048 Hz fölött nincs információ.
- GPS-alapú diagnosztika előkészítve: GPS + detektor bemenet, 64 s nyers
  blokk, saját Q, négyablakos spektrogram, top-3 bizonytalan jelöléssel,
  segédcsatornák és mérnöki napló (aLOG) összekötése csak
  korrelációként, napló emberi megerősítéssel. Egy eseményen
  végigpróbálva (GW231123_135430 H1: visszavert-fény csatorna arány
  1,79, robusztus z=2,22, gyenge-közepes tanújel, nem okbizonyíték;
  aLOG-ban az esemény név szerint nem szerepel).
- Belső tudásbázis a Gravity Spy Talk/Wiki nyilvános leírásaiból, saját
  magyar összefoglalóval, forrás- és bizonyítékszint-jelöléssel:
  **26/26 fő típusra van leírás**, 38 alpopuláció/jelölt lapja.
  Számszerű Q-adat forrásban 0/26 — Q-küszöböt nem találunk ki,
  friss mintán mérjük. A szöveges magyarázat önmagában 0 százalékpont
  pontosságjavulás; értéke az emberi ellenőrzés segítése. Mérhető
  szabály (csúcsfrekvencia, sávszélesség, időtartam, Q) becslés szerint
  nehéz eseteken +10–15 százalékpontot adhat — becslés, nem mérés,
  kapuval ellenőrizendő.
- Top-3 magyarázó modul elkészült és tesztelve (25/25 ellenőrzés);
  bekötése első lépésként csak a parancssori felismerőbe történik a
  tulajdonos döntésével, a webes felület változatlan.
- Korrelált jel első próbája és a GW riasztási rend előkészítése
  megvolt; előkészítés és első próba, nem bizonyított
  korreláltjel-keresés.

## Éles teszt

Tulajdonos által mutatott négyablakos spektrogramok, emberi ítélettel:
6 eset, **3 megerősítve helyes** (Blip 97,9%, Scattered_Light 99,0%,
Extremely_Loud 99,0%), **3 nehéz határeset** bizonytalan jelöléssel és
több variációval (vonalas pont; Power_Line 80,6%; Tomte 49,4% /
Koi_Fish 44,5%), **0 megerősítve téves**. Egy képpel a pontosság
erősen romlik (Blip egy képpel 82,1% bizonytalan jelöléssel, négy
ablakkal 97,9% helyes), ezért a négyablakos mód kötelező.

## Ami még hátravan

1. Helix és Light_Modulation O4 bizonyítéka, valamint
   korszak/detektor-átvitelének bizonyítása nagyobb friss mintán
   (kísérleti kapu már teljesült).
2. Power_Line hamis pozitív kapuja (H1 94,4% mindkét maggal),
   Low_Frequency_Lines hamis pozitívja (9,7%) és Chirp glitch hamis
   pozitívja (típusonként 8,3%).
3. Ismeretlen / egyik sem kezelés bizonyított kapuja (elutasítás
   36,4%).
4. Diagnosztika és kísérleti osztályok felületre kötése a tulajdonos
   döntésével, bizonyítékszint-jelöléssel.
5. O4 végigpróba nyers adaton; friss O4 minta több osztályra, amint
   nyilvános címke elérhető.
6. Chirp BNS/Virgo erősítése (BNS-blokk: zaj-hamisriasztás; GW
   sablonág 29/30 nem bizonyíték); hosszú V1 anyag csak tulajdonosi
   döntéssel. Korrelált jel és GW riasztási rend bizonyítása.
7. Szabálymérés eseményszámokkal nehéz határokra, friss mintán,
   változatlan kapuval.
8. GitHub-feltöltés terve és tulajdonosi engedélye (lásd külön terv).

## Adatforrások és engedélyek (összefoglaló)

- Gravity Spy önkéntes konszenzus (Zenodo kiadások): felhasználás a
  kiadás licencével és hivatkozással; a legfrissebb önkéntes kiadás
  13904422 (2024-11-19), CC BY-NC-ND 4.0. Új önkéntes kiadás jelenleg
  nincs.
- GWOSC nyers strain és eseménykatalógus: CC BY 4.0, hivatkozással.
- Zngbadi gyűjteményei: a gyűjtő korábban engedélyezte a
  felhasználást; a tulajdonos saját gyűjteménye szintén engedélyezett.
- Külső gyűjtemények (EcceruElme, GreyJedi1918, Nicm25, liongw,
  emma.charlton, UnbiasedBrigade): felhasználási engedély nincs meg,
  ezért ezek belső kísérleti anyagok maradnak, kifelé nem oszthatók.
  A Zooniverse feltételei a hozzájárulótól a Zooniverse és
  együttműködői felé adnak engedélyt, ez nem automatikus engedély
  harmadik félnek.
- Talk/Wiki szövegek: saját összefoglaló, forrásmegjelöléssel, szó
  szerinti másolás nélkül.
- Részletes feltöltési terv: `github-feltoltesi-terv.md`.

## No_Glitch kapuőr 2. próba (2026-12-19, adaptív)
Kész 7 osztályos CNN ensemble B teszten: No_Glitch felismerés 100% (60/60), glitch→biztos No_Glitch 0% (0/588). Profil-eltérés kapuőr felismerést 96,7%-ra rontotta, tévesztést nem csökkentett, nem átvéve. Háttérprofil-eltérés diagnosztikaként AUC 0,995 (B), 0,936 (A, detektor/futam profil); 1080Lines háttérszerű, frekvenciahely-ág AUC 0,697. Állás változatlan 40/71 pipa, új szint érintetlen teszt nélkül nincs.


## No_Glitch zajköltségvetési ismeret (2026-12-20)
Livingston ASD-kép nem No_Glitch spektrogram. Igazolt ismeretként beépült: nyers háttér frekvenciafüggő és detektor/futam szerint változik; sávonként szeizmikus/vezérlési, bevonat hőzaj és kvantumzaj lehet meghatározó, éles csúcsok állandó vonalakat jelezhetnek, fehérítés gyenge vonalat/ívet háttérszerűvé lapíthat. Háttérprofil-eltérés diagnosztikaként AUC 0,936–0,995 adaptív anyagon, kapuőrként nem átvéve. Bizonyítatlan állítás, állás- vagy szintváltozás nem került be. Részletek: `trainingset/no-glitch-zajkoltsegvetes-2026-12-20/jegyzet.md`.

## Fizikai jellemzők ismeretlen testvérpárokra (2026-12-19)

Adaptív gyenge mérőmodellben PIX+FIZ elutasítás 19,3% PIX 11,9% ellenében (+7,4 pp), ismert felismerés 87,8%. 1400Ripples nem javult. Kapu nem teljesül, állás 40/71 pipa, feltöltés nem történt.

## Fizikai jellemzők az ismeretlen meta-modellbe (2026-12-19)

Adaptív gyenge mérőmodellben, azonosítós képi anyagon, kétfoldos
keresztillesztéssel: meta-modell pontszám+fizikai jellemzőkkel
elutasítás 3,0% (12/404), csak pontszám-jellemzőkkel 6,7%
(27/404) ellenében (−3,7 pp), AUROC 0,378 véletlen alatt.
Előre rögzített döntési szabály nem teljesült, irány ebben a
formában elvetve. Ok: körforgásban a kihagyott osztály fizikai
profilja ismertként szerepel a meta-tanításban. Fizikai jellemző
helye az alapmodell: PIX+FIZ alap 29,7% PIX alap 21,3%
ellenében osztályküszöbbel. Kapu nem teljesül, állás 40/71 pipa,
feltöltés nem történt.

## Profil-eltérés típusú fizikai jellemző meta-szinten (2026-12-19)

Adaptív gyenge mérőmodellben, azonosítós képi anyagon, kétfoldos
keresztillesztéssel: meta-modell pontszám + profil-eltérés
jellemzőkkel (eltérés a jósolt osztály tanító fizikai
profiljától, osztályazonosság nélkül) elutasítás 16,1% (65/404),
csak pontszám-jellemzőkkel 6,7% (27/404) ellenében (+9,4 pp),
ismert felismerés 83,2% 80,9% ellenében, AUROC 0,700 0,575
ellenében. Előre rögzített döntési szabály teljesült. Szigorú
meta-tanítással 17,6%, legközelebbi ismert profil távolságával
23,0%. Kapu nem teljesül, állás 40/71 pipa, feltöltés nem
történt.

- Profil-eltérés a valódi meta-szerkezetben fizikai alapmodellel együtt (2026-12-19, adaptív, azonosítós képi anyag, S1/S2 belső választás, testvér-jellemzők): együttes ág (PIX+FIZ + meta profil-eltéréssel) elutasítás 18,3% (74/404), PIX-alapú meta profil-eltéréssel 21,5% (87/404) ellenében — előre rögzített döntési szabály nem teljesült, a két irány nem adódik össze; ismert felismerés együttes ágnál 88,3%. Szigorú meta-tanítással (mért osztályt jósoló sorok kizárva) 26,0% (105/404), AUROC 0,759, legerősebb meta-ág. Kapu nem teljesül, állás változatlan 40/71.

- Szigorú meta-tanítás + profil-eltérés + fizikai alapmodell azonosítós helyi anyagon (2026-12-19, adaptív, azonosítós pontszám-anyag készült): fő ág S3 elutasítás 26,0% (105/404), minden alapmérést legalább 1 pp-tal meghalad (S0 11,4%, S1 22,8%, S2 12,6%, S4 nem szigorú 18,3%) — előre rögzített döntési szabály teljesült; ismert felismerés 87,4%, AUROC 0,759. 1400Ripples 7,1% nem javult. Kapu nem teljesül, állás változatlan 40/71.
- Szigorú meta forma valódi ismeretlen meta-anyagon azonosítós pontszám-anyaggal (2026-12-19, adaptív, 20 osztály LOCO, 970 ismeretlen): fő ág T3 (szigorú + profil-eltérés + fizikai alapmodell) elutasítás 59,4% (576/970), minden alapmérést legalább 1 pp-tal meghalad (T0 valódi meta 42,1%, T1 szigorú PIX 39,5%, T2 szigorú PIX+profil 43,2%, T4 nem szigorú 57,0%) — előre rögzített döntési szabály teljesült; ismert felismerés 83,8%, AUROC 0,908. 1400_Ripple 32,0% (PIX ágaknál 0/50), No_Glitch 32,0%. Kapu nem teljesül (magas bizalmú elfogadott ismeretlen 17,8%), állás változatlan 40/71.
- Ismeretlen-elutasítás finomabb fizikai jellemzőkkel (2026-12-19, adaptív, 970 ismeretlen): U1 elutasítás 38,9% (377/970), körön belüli T3 alapmérés 38,4%, döntési szabály nem teljesült (+0,5 pp, legalább +1 pp kellett volna), ismert felismerés 84,7%, AUROC 0,818. 1400_Ripple 0/50 minden ágban, No_Glitch 22,0%. Őszinte korlát: saját GBM és egyszerűsített meta-jellemzők miatt a kör T3-a nem vethető össze az előző kör 59,4%-ával, az marad irányadó. Kapu nem teljesül, állás változatlan 40/71.
- Finom fizikai jellemzők erős meta-jellemzőkkel (2026-12-19, adaptív, 970 ismeretlen): V1 (finom alap + finom profil, erős Meta5 meta) elutasítás 54,9% (533/970), V0 alapmérés 59,4% (576/970, T3 pontosan reprodukálva) ellenében −4,4 pp — döntési szabály nem teljesült, irány ebben a formában elvetve; ismert felismerés 84,2%, AUROC 0,883. Finom profil önmagában −2,2 pp, finom alap önmagában −2,4 pp; No_Glitch körben javít (56,0%), 1400_Ripple körben ront (24,0%). Kapu nem teljesül, állás változatlan 40/71.
