# GGWB-Cartographer 9. szakasz: Power_Line pótlása és O4 újratanítás – protokoll

Rögzítve tanítás és mérés előtt: 2026-12-15, Zsolt kifejezett
modelljét ez a szakasz nem cseréli le. A „legjobb” itt a
legőszintébb, legjobban ellenőrzött munkát jelenti, nem a legszebb
számot.

## Cél

A 8. szakasz O4 osztályozója 8 osztályra volt bizonyított
(97,83%, 369 érintetlen teszt). A 2026-12-15-i ritkaosztály-audit
83 új, önkéntes konszenzusos Power_Line O4 eseményt talált, amelyet
a 8. szakasz mintavétele kihagyott. Cél: Power_Line pótlásával
9 bizonyított osztály, ugyanazzal a recepttel.

## Adatkészlet és felosztás (előre rögzítve)

- Alap: a 8. szakasz készlete változatlan felosztással
  (`o4-v8/dataset_manifest.json`, 2 494 esemény; a 8. szakasz
  szivárgásellenőrzése által kizárt 11 esemény továbbra is kizárva).
  A felosztás megtartása azért történik, hogy ne kerüljön korábbi
  tanító esemény az új tesztbe és fordítva.
- Hozzáadva: 83 új Power_Line esemény az audit jelöltlistájából
  (`o4-ritka-osztalyok/jeloltlista.json`, típus
  `onkentes_konszenzus_uj`), eseményszintű, detektor-rétegzett
  véletlen felosztással 70/15/15 arányban (58 tanító / 12 validáció /
  13 teszt), seed 20261219 a felosztáshoz.
- A 7. szakasz 731 teszt-eseménye tanításból, validációból és
  hangolásból kizárva. A köztük lévő 43 Power_Line esemény csak
  másodlagos, tanításból kizárt mérőhalmaz, külön jelentve, nem
  hangolásra és nem kiválasztásra.
- Címke kizárólag önkéntes konszenzus (legalább 5 besorolás,
  legalább 0,70 többség, Zenodo 13904422, CC BY-NC-ND 4.0, nem
  megosztható). ML-pszeudocímke és gyenge többség nem kerül a
  készletbe.
- Előfeldolgozás változatlan: panelvágás (120,70)–(680,545),
  56×48, négy időablak (0,5/1/2/4 s) 12 csatornaként. A 83 esemény
  képeit a nyilvános Panoptes API-ból töltjük le, méret- és
  SHA-256 hash-ellenőrzéssel.

## Őszinte megjegyzés a teszt érintetlenségéről

A teszt 8. szakaszból örökölt része (369 esemény) a 8. szakaszban
már mérve volt, tehát abszolút értelemben nem érintetlen; a
Power_Line teszt-rész (13 esemény) friss, még nem mért. A recept és
a hiperparaméterek változatlanok, a korábbi eredmény alapján semmi
nem hangolódik. Ezt a bizonyítékcsomagban is kimondjuk.

## Szivárgásvédelem

- Azonosító-átfedés: felosztások között, a 7. szakasz tesztjével,
  az 5. szakasz eseményeivel, a 4. szakasz tesztjével: cél 0,
  assertálva.
- Képhash (SHA-256): a használt halmazban 0 átfedés felosztások
  között és minden korábbi halmaz (5. szakasz, v3, 4. szakasz,
  7. szakasz) felé. Átfedő hash-ű esemény kizárva tanítás előtt,
  dokumentálva. Ha Power_Line esemény esik ki így, a darabszámot
  őszintén jelentjük, nem pótoljuk máshonnan.
- Letöltési hiba >10% esetén stop, hiányjelentés.

## Tanítás, seedek és kiválasztás

- Architektúra és hiperparaméterek változatlanul a 8. szakaszé:
  merged12 CNN (32/64/128), 23 osztályos kimenet, kiegyensúlyozott
  mintavétel (1/sqrt), AdamW lr 1e-3, cosine 35 epoch, label
  smoothing 0,02, augmentáció időeltolás ±3 és gamma jitter, korai
  leállítás validációs macro F1 alapján (türelem 8).
- Robusztusság: három seed (20261216, 20261217, 20261218). Minden
  seednél a legjobb epoch kiválasztása csak validáción történik.
  A végső modell a három seed közül szintén csak validációs macro
  F1 alapján választódik ki, a teszt eredményének ismerete nélkül.
- A tesztet egyetlen, előre rögzített mérési menetben értékeljük:
  elsődleges eredmény a validáció alapján kiválasztott modellé; a
  másik két seed tesztértéke csak a szórás leírására szolgál,
  kiválasztásra nem használható, és utána semmilyen hangolás nem
  történik.
- A 43 régi Power_Line esemény mérése ugyanebben a menetben,
  másodlagosként, külön jelentve.

## Mérés (előre rögzítve)

Accuracy, balanced accuracy, macro F1 (jelen lévő osztályok),
weighted F1, osztályonkénti precision/recall/F1/support – Power_Line
külön kiemelve, tévesztésekkel –, confusion matrix CSV, H1/L1 és
O4a/O4b bontás, kalibráció (ECE 10 bin, logloss, Brier),
konfidencia-küszöb elemzés (lefedettség és accuracy p_max >=
0,80 / 0,90 / 0,95 esetén), 2 000 bootstrap 95% CI accuracy-ra és
macro F1-re, seedek validációs és teszt-szórása. Accuracy
újraszámolása mentett predikciókból. A Power_Line teszt kicsi
(13 esemény), ezért az osztályszintű szám bizonytalanságát
külön jelezzük; a címke önkéntes konszenzus, a minta nem
populáció-reprezentatív.

## Webes export

A végső modellt webes JSON formába exportáljuk
(`platform/web-kotes/model-o4-v9.json`) a meglévő exportáló
mintájára, JS–PyTorch egyezésellenőrzéssel az 5 valódi eseményen.
A space-t ez a szakasz nem módosítja; a modellcsere a fő ügynök
döntése az eredmény ellenőrzése után.

## Fájlok

- Munkakönyvtár: `o4-v9/`. Modell: `o4-v9/model-O4-v9.pt`
  (seed-modellek külön is mentve).
- Bizonyítékcsomag: `trainingset/bizonyitekcsomag-9-szakasz.md`.