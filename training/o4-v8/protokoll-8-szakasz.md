# GGWB-Cartographer 8. szakasz: O4 osztályozó tanítása – protokoll

nem bizonyíték.

## Cél

O4-re tanított osztályozó ugyanazzal a recepttel, mint az
5. szakasz O3 modellje, hogy a platform futamonkénti modelljei
közé O4 modell kerüljön. A 7. szakasz eredménye (O3 modell O4-en
80,71%) a kiinduló bizonyíték, nem hangolási alap.

## Forrás és címkeprovenancia

- Gravity Spy önkéntes besorolások, Zenodo 13904422
  (CC BY-NC-ND 4.0, nem megosztható), helyi példány
  `o4-v7/raw/classifications.csv.bz2`, MD5 a 7. szakaszban
  ellenőrizve. Konszenzus: `o4-v7/consensus.json`
  (legalább 5 besorolás, legalább 0,70 többség).
- Zooniverse Panoptes API O4 alanyhalmazai: a 7. szakasz
  jelöltjei plusz további oldalak mintázása a nagy ablakú
  halmazokból (halmazonként legfeljebb 120 oldal egyenletesen
  O4a 2023-05-24–2024-01-16, O4b 2024-04-10–2024-07-20.
- Címke kizárólag önkéntes konszenzus. ML-pszeudocímkét az
  elsődleges készletbe nem keverünk; ha egy osztály így
  hiányzik vagy vékony, azt kimondjuk, állítás nélkül.
- Osztályleképezés a 23 O3 osztályra mint a 7. szakaszban
  (CROWN → Fast_Scattering, LOWFREQUENCYBLIP →
  Blip_Low_Frequency). None_of_the_Above és HIGHFREQUENCYBURST
  külön számolva, nem erőltetve.

## Készlet és felosztás (előre rögzítve)

- A 7. szakasz 731 teszt-eseménye kizárva tanításból,
  validációból, hangolásból és az új tesztből is.
- Osztályonként legfeljebb 400 esemény, seed 20261216,
  detektor-rétegzett véletlen kiválasztás.
- Eseményszintű diszjunkt felosztás osztályrétegzéssel
  70/15/15 (tanító/validáció/érintetlen teszt). 10 eseménynél
  vékonyabb osztály minden eseménye tanítóba kerül és nem
  értékeljük; róla állítás nincs.
- Előfeldolgozás változatlan: panelvágás (120,70)–(680,545),
  56×48, négy időablak 12 csatornaként.

## Szivárgásvédelem

- Azonosító-átfedés: felosztások között, a 7. szakasz
  tesztjével, az 5. szakasz összes eseményével, a 4. szakasz
  tesztjével és a v3 készlettel: cél 0 mindenhol, assertálva.
- Képhash (SHA-256): felosztások között és minden korábbi
  halmaz felé 0 átfedés; duplikált vagy átfedő hash-ű esemény
  kizárva tanítás előtt, dokumentálva.
- Letöltési hiba >10% esetén stop, hiányjelentés.

## Tanítás és kiválasztás

- Architektúra és hiperparaméterek az 5. szakasz A jelöltjéé:
  merged12 CNN (32/64/128), 23 osztályos kimenet,
  kiegyensúlyozott mintavétel (1/sqrt), AdamW lr 1e-3,
  cosine 35 epoch, label smoothing 0,02, augmentáció
  időeltolás ±3 és gamma jitter, korai leállítás validációs
  macro F1 alapján (türelem 8).
- Egy jelölt: közös O4 modell (O4a+O4b), seed 20261216.
  Kiválasztás csak validáción. Érintetlen teszt egyszer,
  eredményfájl-védelemmel.

## Mérés (előre rögzítve)

Accuracy, balanced accuracy, macro F1 (jelen lévő osztályok),
weighted F1, osztályonkénti precision/recall/F1/support,
confusion matrix CSV, H1/L1 és O4a/O4b bontás, kalibráció
(ECE 10 bin, logloss, Brier), konfidencia-küszöb elemzés
emberi irányításhoz (lefedettség és accuracy p_max >= 0,80 /
0,90 / 0,95 esetén, leíró), 2 000 bootstrap 95% CI
accuracy-ra és macro F1-re. Accuracy újraszámolása mentett
predikciókból. A teszt mérés után nem érintetlen.

## Fájlok

- Munkakönyvtár: `o4-v8/`. Modell: `o4-v8/model-O4.pt`.
- Bizonyítékcsomag: `trainingset/bizonyitekcsomag-8-szakasz.md`.