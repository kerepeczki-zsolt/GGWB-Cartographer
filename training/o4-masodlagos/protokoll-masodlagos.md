# GGWB-Cartographer másodlagos modell – protokoll

(fontossági sorrend: diagnosztika elöl, másodlagos modell utána).
és a webes felület élő modellje változatlan marad.

## Cél és korlát

A másodlagos modell célja: a gyenge többségű (legalább 5 önkéntes
besorolás, 0,50–0,70 többségi arány) ritka O4 osztályok
megtanulhatóságának vizsgálata, külön jelölt, bizonytalanként
jelentett modellként. Ez NEM az elsődleges, 9 osztályos bizonyított
modell folytatása, és eredménye nem bizonyított pontosság: a tanító
címkék egy része bizonytalan, a mérőhalmazok kicsik.

## Adatkészlet

- Alap: a 9. szakasz készlete változatlan felosztással
  (tanító/validáció/teszt + 43 másodlagos Power_Line), a 11 örökölt
  kizárt eseménnyel együtt kizárva.
- Hozzáadva: 214 gyenge többségű esemény 8 osztályban
  (Air_Compressor 78, Scratchy 52, 1080Lines 29, 1400Ripples 24,
  Violin_Mode 10, Wandering_Line 9, Light_Modulation 8, Helix 4).
  A Power_Line 107 gyenge eseménye nem kerül be, mert az osztály már
  az elsődleges modellben bizonyított. A gyenge címkék a
  manifestben külön jelöltek (`provenance: volunteer_weak_majority`,
  konszenzus-darabszám és arány rögzítve).
- Gépi pszeudocímkét NEM használunk. Fast_Scattering, Paired_Doves
  és Whistle semmilyen formában nem kerül be, mert gépi címkéjük
  bizonyítottan ütközik az önkéntesekkel, önkéntes címkéjük pedig
  gyakorlatilag nincs.
- A gyenge események felosztása osztályonként, detektor-rétegzett
  összefésüléssel, rögzített seeddel (20261220), kb. 70/15/15
  tanító/validáció/teszt arányban, osztályonként legalább 1
  validációs és 1 teszt eseménnyel.

## Gyenge címkék súlya

A gyenge többségű tanító események mintavételi súlya a többségi
aránnyal szorzódik (0,50–0,70), a konszenzusos eseményeké 1,0.
Indoklás: a gyenge címke bizonytalanabb, ezért kisebb súllyal
tanítson, de ne essen ki teljesen. Az osztálykiegyensúlyozás
(1/sqrt darabszám) változatlanul erre rakódik.

## Kizárások és szivárgás

- A régi mérőesemények (7. szakasz tesztjének ritka osztályai:
  1080Lines 34, Scratchy 18, Air_Compressor 11, Violin_Mode 8,
  Wandering_Line 2, 1400Ripples 1, Light_Modulation 1, Helix 0;
  összesen 75) tanításból, validációból és hangolásból kizárva,
  csak végső mérésre használhatók.
- Azonosító- és képhash-szintű szivárgásellenőrzés a 7./5./4.
  szakasz, a v3 készlet, a mérőhalmaz és a felosztások között;
  a használt halmazban 0 átfedés követelmény, duplikált hash-ű
  események kizárásával.

## Tanítás és kiválasztás

- Recept változatlan a 9. szakaszé: merged12 CNN (32/64/128),
  23 osztályos kimenet, AdamW lr 1e-3, cosine 35 epoch,
  label smoothing 0,02, augmentáció időeltolás ±3 és gamma jitter,
  korai leállítás validációs macro F1 alapján (türelem 8).
- Három seed: 20261216, 20261217, 20261218 (a v9-cel azonosak az
  összehasonlíthatóságért). Epoch- és modellkiválasztás CSAK
  validáción (macro F1 a validációban jelen lévő osztályokon,
  holtversenyben pontosság). A mérőhalmaz és a teszt kiválasztásra
  nem használható.

## Mérés (egyetlen menet, kiválasztás után)

1. Validáció osztályonként (a gyenge osztályok validációs része is
   gyenge címkés, ezért ez csak irányadó).
2. Régi mérőhalmaz (75 konszenzusos ritka esemény) osztályonként,
   darabszámmal, Wilson-bizonytalansággal és tévesztésekkel.
   Ugyanezen a halmazon az elsődleges v9 modell eredményét is
   lemérjük összehasonlításként, hangolás nélkül.
3. A 9. szakasz tesztje (382 esemény) az elsődleges 9 osztály
   teljesítményének összevetésére a v9-cel (97,64%). Ez a teszt a
   9. szakaszban már mérve volt, ezért az összevetés irányadó.
4. A gyenge teszt-rész eredménye külön, gyenge címkésként jelentve.

## Jelentés

Magyar bizonyítékcsomag számokkal, korlátokkal és javaslattal,
érdemes-e a modellt külön jelölt módként a felületre tenni.
Bizonytalant bizonytalanként jelölünk, eredményt nem szépítünk.