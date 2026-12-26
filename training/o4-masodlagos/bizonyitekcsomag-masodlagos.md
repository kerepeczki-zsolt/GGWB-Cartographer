# GGWB-Cartographer másodlagos modell – bizonyítékcsomag

webes felület élő modellje változatlan maradt.

## Mit csináltunk, egyszerűen (Zsoltnak)

A 9. szakasz modellje 9 hibatípusra bizonyított. További 8 ritka
osztályra csak „gyenge többségű” címke volt: az önkéntesek többsége
az osztályt mondta, de nem elég erősen az elsődleges készlethez.
Ezekből 214 eseményt adtunk hozzá külön jelölve és kisebb súllyal,
gépi pszeudocímke nélkül, és ugyanazzal a recepttel tanítottunk egy
külön, másodlagos modellt. A mérést a régi, tanításból kizárt 75
konszenzusos ritka eseményen végeztük.

**Az eredmény meglepően erős, de bizonytalanként kell olvasni:**
a másodlagos modell a 75 mérőeseményből **70-et ismert fel
helyesen (93,3%)**, miközben az elsődleges v9 modell ugyanezekből
**egyet sem (0/75)**, mert ezeket az osztályokat nem tanulta.
Osztályonként: 1080Lines 34/34, Scratchy 18/18, Air_Compressor
11/11, Wandering_Line 2/2, Violin_Mode 5/8, 1400Ripples 0/1,
Light_Modulation 0/1, Helixre nincs mérőesemény. Őszintén: a
mérőhalmaz kicsi és főleg H1 detektorról való (67 H1, 8 L1), a
tanító címkék egy része bizonytalan, és a három tanítási mag
(seed) eredménye 82,7–93,3% között szórt ezen a halmazon. Ezért ez
irányadó eredmény, nem bizonyított pontosság.

Az elsődleges 9 osztály teljesítménye nem romlott: a 9. szakasz
tesztjén a másodlagos modell 98,17%-ot ért el (v9: 97,64%). Ez a
teszt már mérve volt korábban és a magok szórása kb. 1,6
százalékpont, tehát javulást nem állítunk, csak azt, hogy romlás
nem látszik.

## Protokoll

- `protokoll-masodlagos.md`, SHA-256
  `a73e5e052f0aae76fc665700e99b117e720844e8681c503743fa637aafa7a86b`,
  tanítás és mérés előtt rögzítve.
- Recept változatlan a 9. szakaszé; gyenge címkék mintavételi
  súlya a többségi aránnyal szorzódott (0,50–0,70).
- Gépi pszeudocímke nem került be. Fast_Scattering, Paired_Doves
  és Whistle kimaradt, mert gépi címkéjük ütközik az önkéntesekkel.
- Három seed (20261216/17/18), kiválasztás csak validáción:
  a választott seed 20261216 (validáció macro F1 0,8452, legjobb
  epoch 10). A mérőhalmaz és a teszt kiválasztásra nem volt használva.

## Készlet és szivárgás

- Tanító 1 947, validáció 416, teszt 415 esemény; mérőhalmaz 75,
  tanításból/validációból/hangolásból kizárva.
- Gyenge esemény: 214 letöltve (856 kép, mind 800×600, hiba 0),
  212 megtartva; 2 darab 1400Ripples duplikált képhash miatt
  kizárva. Osztályonként megtartva: Air_Compressor 78, Scratchy 52,
  1080Lines 29, 1400Ripples 22, Violin_Mode 10, Wandering_Line 9,
  Light_Modulation 8, Helix 4. A gyenge anyag főleg H1 (188 H1,
  26 L1), O4a túlsúllyal.
- Szivárgásellenőrzés: azonosító- és hash-átfedés a használt
  halmazban **0** minden irányban (7./5./4. szakasz, v3, mérőhalmaz,
  felosztások között). Manifest SHA-256:
  `9eec59b92b2d97206604208bb52fabd5f9142c78c9a65565fb016e7debdefb0d`.

## Eredmények

Validáció (416 esemény, 17 osztály, a ritka rész gyenge címkés):
pontosság 95,43%, macro F1 0,8452. Ritka osztályok validációs
felismerése: Air_Compressor 12/12, Scratchy 7/8, 1080Lines 2/4,
1400Ripples 2/3, Violin_Mode 1/2, Wandering_Line 1/1,
Light_Modulation 1/1, Helix 0/1. Ez gyenge címkén mért, irányadó.

Régi mérőhalmaz (75 konszenzusos esemény, tanításból kizárva):

| Osztály | Helyes / összes | Wilson 95% | Tévesztés |
|---|---:|---:|---|
| 1080Lines | 34/34 | 89,8–100% | – |
| Scratchy | 18/18 | 82,4–100% | – |
| Air_Compressor | 11/11 | 74,1–100% | – |
| Violin_Mode | 5/8 | 30,6–86,3% | 1080Lines 1, No_Glitch 1, Extremely_Loud 1 |
| Wandering_Line | 2/2 | 34,2–100% | – |
| 1400Ripples | 0/1 | 0–79,3% | 1080Lines 1 |
| Light_Modulation | 0/1 | 0–79,3% | Blip 1 |
| Helix | nincs mérőesemény | – | – |
| **Összesen** | **70/75 (93,3%)** | **85,3–97,1%** | |

Ugyanezen a halmazon az elsődleges v9 modell 0/75-öt ért el
(1080Lines-t főleg No_Glitchnek, Scratchy-t Repeating_Blipsnek,
Air_Compressort Scattered_Lightnak nézte), mert ezeket az
osztályokat nem tanulta. Ez nem a v9 hibája, hanem a lefedettség
hiánya, amit a másodlagos modell pótolhat.

Gyenge teszt-rész (33 esemény, gyenge címkés): 27/33 helyes
(81,8%). Air_Compressor 12/12, Scratchy 7/8, 1080Lines 4/4,
1400Ripples 1/4, Violin_Mode 1/2, Wandering_Line 1/1,
Light_Modulation 0/1, Helix 1/1. Hamis pozitív a tesztben kevés:
ritka osztályra tévesen csak Power_Line→Air_Compressor 1,
1400Ripples→1080Lines 2, Violin_Mode→Wandering_Line 1 eset volt.

Seedek szórása a mérőhalmazon: 93,3% / 88,0% / 82,7%. A választott
mag a validáció alapján lett kiválasztva, nem a mérőhalmaz alapján;
a szórás mutatja, hogy az eredmény magfüggő és bizonytalan.

## Őszinte korlátok

- A tanító címkék egy része gyenge többség (0,50–0,70), tehát
  bizonytalan; a modell a többségi véleményt tanulta, nem
  bizonyított igazságot.
- A mérőhalmaz kicsi (75), főleg H1 (67/75) és O4a; L1-re és
  O4b/O4c-re ebből nem lehet állítani.
- 1400Ripples, Light_Modulation és Helix gyakorlatilag mérhetetlen
  ennyi adattal; róluk nincs megbízható állítás. Wandering_Line
  2/2-je sem bizonyíték.
- Violin_Mode közepes (5/8), a többi három osztály
  (1080Lines, Scratchy, Air_Compressor) erősnek látszik, de kis
  mintán.
- Fast_Scattering, Paired_Doves, Whistle továbbra is hiányzik;
  pótolható.

## Javaslat

Érdemes külön jelölt, kísérleti módként a felületre tenni, de az
elsődleges v9 modellt nem szabad vele lecserélni. A felületen
egyértelműen jelölni kell: „kísérleti ritkaosztály-mód, bizonytalan
címkékből tanult, eredménye irányadó”. Az Air_Compressor, Scratchy
és 1080Lines válasza komolyan vehető jelzés, a Violin_Mode óvatosan,
a 1400Ripples, Light_Modulation, Wandering_Line és Helix válasza
csak tipp. A döntés Zsolté.

Modell: `o4-masodlagos/model-masodlagos.pt`, SHA-256
`a37f443ff8bc5bc22d4976cf19b31c0ba04cd318dcc5820cb613a422bb0555f5`.
Eredmény: `o4-masodlagos/test-result.json`, SHA-256
`a98cf719c0d5bbb647cecf3143375e31d670cd60e9a36aac110291474352d56a`.
Szkriptek: `build_dataset.py`, `train_evaluate.py`; predikciók:
`measurement-predictions.npz`, `test-predictions.npz`.