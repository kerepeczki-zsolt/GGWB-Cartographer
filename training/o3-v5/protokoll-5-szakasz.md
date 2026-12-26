# GGWB-Cartographer 5. szakasz: O3 futamonkénti osztályozó protokollja

Élő adat és mérnöki napló nem használható. A könyv nem bizonyíték;
módszertan: Zevin et al. 2017, Bahaadini et al. 2017, Soni et al.
2021, Glanzer et al. 2023 publikált Gravity Spy gyakorlata.

## Cél és őszinte címkehelyzet (előre rögzítve)

Cél: O3 anyagra tanított osztályozó a 23 osztályos O3 készlettel
(régi 22 osztály None_of_the_Above nélkül, plusz Fast_Scattering és
Blip_Low_Frequency), új érintetlen teszttel, O3a/O3b és H1/L1
bontással.

A forrásellenőrzés eredménye mérés előtt:

1. Gravity Spy Volunteer Classifications O1–O3b, Zenodo 5911227,
   **CC BY 4.0**: `final_label` önkéntes besorolások és Gravity Spy
   Osztálykészlete 22 osztály; Fast_Scattering és
   Blip_Low_Frequency **nincs benne**.
2. Gravity Spy Machine Learning Classifications O1–O3b, Zenodo
   5649212, **CC BY 4.0**: korszak, detektor, Omega-scan URL és
   `ml_label`/`ml_confidence`. Az `ml_label` gépi predikció, nem
   talajigazság.
3. Gravity Spy Volunteer Classifications (egyedi besorolások,
   2024), Zenodo 13904422, **CC BY-NC-ND 4.0** (nem CC BY):
   létezik benne, de a `Subject_id` numerikus Zooniverse-azonosító,
   és a kiadásban nincs nyilvánosan ellenőrizhető megfeleltetés a
   `gravityspy_id`, korszak, detektor és kép-URL mezőkhöz. Ezért
   ebből tisztán O3 eseményhalmaz nem építhető; nem használjuk
   címkeforrásként. A letöltött fájl MD5 értéke egyezik a rekorddal
   (`a3d542461e152264a55c894e99f36eba`), megosztani nem szabad.

O3 halmaz nyilvánosan, összeköthetően nem érhető el.** Ezért ez a
szakasz két címkeprovenanciát használ, és az eredményt ennek
megfelelően nevezi meg:

- 21 osztály (23 mínusz Fast_Scattering, Blip_Low_Frequency):
  önkéntes+ML súlyozott `final_label`, `retired=1`, legalább 2
  önkéntes besorolás, `final_score >= 0,9`.
- Fast_Scattering és Blip_Low_Frequency: **ML pszeudocímke**,
  `ml_label` az adott osztály és `ml_confidence >= 0,99`.
  Ezeknél a metrika a Gravity Spy ML tanítómodellel való

Az összesített szám ezért „vegyes címkéjű O3 teszten mért
egyezés”, nem tisztán emberi talajigazságon mért pontosság.
Külön jelentjük az önkéntes címkéjű részhalmaz és a pszeudocímkéjű
részhalmaz metrikáit is. Aki ezt a korlátot elhallgatja, az
túlállít; mi nem tesszük.

Szennyezéscsökkentés: önkéntes címkéjű esemény kizárandó, ha az ML
címkéje Fast_Scattering vagy Blip_Low_Frequency legalább 0,90
konfidenciával (régi taxonómiában ezek Scattered_Light/Blip
címkét kaphattak). Ez ML-alapú szűrés, dokumentálva, nem címke.

## Kizárások és szivárgásvédelem

- A 4. szakasz külső tesztjének minden eseményazonosítója
  (`external-v4/final_test_set.json`, 1 108 esemény) kizárva
  tanítóból, validációból és az új tesztből is; hangolásra sem
  használható, csak összehasonlításként őrizzük.
- A v3 tanító/validációs/blind halmazok és a karantén
  azonosítói szintén kizárva (a jelöltépítés ezt már alkalmazta;
  újra ellenőrizzük).
- Azonosító-átfedés tanító/validáció/teszt és a 4. szakasz tesztje
  között: kötelező 0, bizonyítandó.
- Képhash-átfedés: minden letöltött kép SHA-256 hash-e
  összevetendő a v3 hash-készlettel, a 4. szakasz képeinek
  hash-eivel és a többi felosztás hash-eivel; átfedés esetén az
  esemény kizárandó tanítás előtt, dokumentálva.
- Duplikált `gravityspy_id` az O3 CSV-kben: csak első előfordulás,
  duplikátumok száma dokumentálandó.

## Mintavétel és felosztás (előre rögzítve)

- Osztályonként legfeljebb 400 esemény, determinisztikusan,
  seed 20261213, osztályon belül (korszak, detektor) rétegek
  közötti körbejárással, hogy O3a/O3b és H1/L1 arány ne torzuljon
  szélsőségesen. Ritka osztályból minden elérhető esemény bekerül.
- Tartalék: osztályonként további legfeljebb 100 esemény előre
  rangsorolva, csak letöltési hiba vagy hash-átfedés pótlására,
  ugyanabból az osztályból, tanítás előtt.
- Felosztás eseményszinten, osztályrétegzéssel: tanító 70%,
  validáció 15%, érintetlen teszt 15%. Legalább 3 eseményes
  osztályból legalább 1 validációs és 1 teszt esemény, ha az
  osztály mérete engedi; ennél vékonyabb osztály külön jelölendő,
  róla bizonyíték nem állítható.
- Paired_Doves és más ritka osztályok O3 jelenléte az anyag
  függvénye; hiányzó/vékony osztályt nem pótolunk kitalált
  adattal. A kimeneti fej 23 osztályos; a macro F1 a tesztben
  ténylegesen jelen lévő osztályokra vonatkozik, ezt kimondjuk.

## Modelljelöltek és kiválasztás

Architektúra: a 3. szakasz D jelöltjének merged12 CNN-je
(32/64/128 szélesség, panelvágás (120,70)–(680,545), 56×48,
négy időablak 0,5/1/2/4 s RGB csatornái 12 csatornaként),
kimenet 23 osztály. Kiegyensúlyozott mintavétel gyökös inverz
osztálygyakorisággal, osztálysúly nélkül. Augmentáció csak
időtengely-eltolás ±3 képpont mind a négy ablakra azonosan és
intenzitás-gamma jitter 0,8–1,25; frekvencia-eltolás nincs.
Label smoothing 0,02, AdamW, lr 1e-3, weight decay 1e-4,
batch 64 esemény, legfeljebb 35 epoch, korai leállítás
validációs macro F1 alapján, türelem 8. Standardizálás csak a
tanító halmaz statisztikájából.

Két jelölt, előre rögzítve:

- **A**: egy közös O3 modell (O3a+O3b tanító együtt).
- **B**: futamonkénti modellek (külön O3a és külön O3b modell,
  ugyanaz az architektúra és hiperparaméterek), predikció
  korszak szerint irányítva.

Kiválasztás kizárólag validációs eseményszintű macro F1 alapján
(jelen lévő osztályokra), döntetlennél validációs accuracy.
Tanítás csak tanítón, kiválasztás csak validáción. Az érintetlen
tesztet a kiválasztott jelöltön **egyszer** mérjük, utána
hangolás tilos; az eredményfájl megléte újrafuttatást tilt.

## Mérőszámok

Eseményszint: accuracy, balanced accuracy, macro F1 (jelen lévő
osztályok), weighted F1, osztályonkénti precision/recall/F1/
support, confusion matrix CSV, bontás detektor (H1/L1), korszak
(O3a/O3b) és címkeprovenancia (önkéntes / pszeudocímke) szerint.
Accuracy újraszámolása mentett predikciókból, valószínűség-összeg
ellenőrzése. Vékony osztály (teszt support < 10) külön jelölendő,
nem bizonyíték.

## Stop feltételek

- Ha valamelyik új osztályból (Fast_Scattering,
  Blip_Low_Frequency) 0,99 konfidenciával 30-nál kevesebb esemény
  érhető el kizárások után, az osztályt nem erőltetjük: hiányként
  jelentjük, és a szakasz eredményét ennek megfelelően nevezzük.
- Ha hash- vagy azonosító-átfedés nem szüntethető meg kizárással,
  tanítás nem indul.
- Ha a képek több mint 10%-a nem tölthető le tartalékkal sem,
  megállunk és hiányjelentést adunk döntésre.
- Futam-általánosítást nem állítunk: ez O3-n belüli mérés,
  O4-re vagy más futamra nem bizonyíték.

## Fájlok

- Protokoll: `o3-v5/protokoll-5-szakasz.md` (ez a fájl).
- Jelöltek, felosztás, szivárgás-ellenőrzés, modellek, eredmény:
  `o3-v5/` alatt.
- Bizonyítékcsomag: `bizonyitekcsomag-5-szakasz.md`.

## Kiegészítés tanítás és mérés előtt (2026-12-13)

A jelöltépítés első futása kimutatta: a ritka osztályok önkéntes
eseményeit a 4. szakasz külső tesztje (osztályonként legfeljebb 80)
szinte teljesen kimerítette. Kizárás után 1080Lines, 1400Ripples,
Air_Compressor, Chirp, Helix, Light_Modulation, Paired_Doves,
Scratchy és Wandering_Line önkéntes készlete 0. Ezeket a 4. szakasz
tesztjéből visszavenni tilos.

Ezért, még tanítás előtt rögzítve: amelyik osztály önkéntes
készlete 50-nél kevesebb, azt ML pszeudocímkés eseményekkel
(`ml_label` = osztály, `ml_confidence >= 0,99`, kizárások után)
egészítjük ki a 400-as sapkáig. Mintavételnél az önkéntes
események elsőbbséget kapnak. Minden esemény provenanciája
rögzítve van, és a jelentésben osztályonként közöljük az önkéntes
és pszeudocímkés darabszámot tanító/validáció/teszt bontásban.
A pszeudocímkés osztályok metrikája tanítómodellel való egyezés,
mutató az önkéntes címkéjű részhalmaz eredménye; az összesített
szám vegyes címkéjű egyezésként jelentendő.