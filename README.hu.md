# GGWB-Cartographer

[![CI](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/actions/workflows/ci.yml/badge.svg)](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)

[English](README.md) | **Magyar**

## Gravitációs hullám detektorok zajhibáinak (glitch) osztályozása, alpopulációi és diagnosztikája

**Állapot: 2026-12-25. Kísérleti kutatási rendszer — nem kész, nem
végleges, nem hivatalos LIGO-termék.** Ez a leírás minden számot
őszintén közöl, a kudarcokat is.

## Összefoglaló számokban

| Mutató | Érték |
|---|---|
| Aktív állás | **41/63 pipa** |
| Fő típusok | **19/23 jó** (8 bizonyított, 11 kísérleti), 3 ❓, 1 ❌ |
| Aktív alpopulációk | **22/40 jó**, mind kísérleti; bizonyított alpopuláció **0** |
| Ismert felismerés (adaptív anyag) | **83,1%** |
| Ismeretlen-elutasítás (adaptív anyag) | **63,0%** (kapu: 95% — nem teljesül) |
| Magas bizalmú tévedés | **16,2%** (kapu: legfeljebb 2% — nem teljesül) |
| Lezárt, kevés anyagú sor (✓*, nem pipa) | 8 |

A nevező 2026-12-20-án 71-ről 63-ra csökkent definíciós rendezés miatt;
a pipa 41 maradt. **Ez nem modelljavulás**, csak őszinte könyvelés.

## Telepítés és gyors kezdés

```bash
git clone https://github.com/kerepeczki-zsolt/GGWB-Cartographer.git
cd GGWB-Cartographer
python -m pip install -r requirements.txt
python -m pytest -q          # 36 automatikus teszt
python examples/quickstart.py
```

Opcionális csomagok: `pip install -e ".[spectrogram]"` (GWpy, matplotlib),
`pip install -e ".[model]"` (PyTorch, Pillow), `pip install -e ".[dev]"`.

## Mi van — és mi nincs — ebben a repóban

| Ebben a repóban van | Nincs ebben a repóban |
|---|---|
| Jelfeldolgozó mag (`ggwb/`): spektrogram-paraméterek, diagnosztika, ismeretlen-elutasítási mutatók, nyilvános adatkapcsolatok | A helyi HU/EN webes felület (nincs kész; Frame-olvasás nem igazolt, Q-nézet közelítő) |
| Tanított fő CNN-súlyok (`models/`, base64 szöveg SHA-256 jegyzékkel és visszaállító szkripttel) és a tanítási folyamat (`training/`: építők, protokollok, szivárgás-ellenőrzések, tanító/kiértékelő kód, naplók, teszteredmények) — lásd [docs/MODEL.hu.md](docs/MODEL.hu.md) | A hat fő súlyon túli specialista/kísérleti magmodellek |
| 36 automatikus teszt (`tests/test_*.py`), CI Python 3.11/3.12 alatt | Élő LIGO-kapcsolódás vagy sztochasztikus háttér keresése |
| Teljes állástáblázatok, módszertan, fejlesztési napló kudarcokkal | Az 5,5 GB-os tanítóarchívum (igazolhatóan linkelve: [DATA.hu.md](DATA.hu.md)) |
| Adatjegyzék SHA-256 ellenőrző számokkal (`data/`) | Élő LIGO-kapcsolódás vagy sztochasztikus háttér keresése |

> **Régi anyag figyelmeztetés.** A fejlesztés első szakaszának 66 régi
> szöveges fájlja (gyökérszintű kísérleti szkriptek, `scripts/`, `audits/`,
> `pipeline/`, `framework/`, nem automatikus `tests/` fájlok, korai
> szöveges jelentések) átkerült az
> [`archive/legacy-experiments/`](archive/legacy-experiments/README.hu.md)
> mappába, és az eredeti helyükről törölve lettek. A bináris régi anyag
> (2 200 szimulált `.npy` tömb, `v12_deep_model.pth`, `logs/*.png`;
> összesen 2 203 fájl) egyetlen jelölt archív csomagba került:
> `ggwb-legacy-archive-2026-12-28.zip` (78 478 805 bájt, SHA-256
> `5bd75a4515f8500a0af857715fe26a8c166f4ee9dad3fc92807288ba700527e9`, fájlonkénti jegyzékkel, 2 203/2 203 ellenőrző összeg
> egyezik), 2026-12-28-án elkészítve kiadási csatolmánynak; lásd
> [`audit_log/2026-12-28-legacy-archive-package.md`](audit_log/2026-12-28-legacy-archive-package.md).
> Amíg a csatolmány közzététele és az egyetlen eltávolító commit meg
> nem történik, az eredeti fájlok még az eredeti helyükön vannak — a
> feltöltési út csak UTF-8 szöveget fogad, és 2 203 fájlt egy
> commitban törölni nem tud. Mindez csak történeti anyag: rögzített helyi útvonalak,
> szintetikus adat és meghaladott állítások; **nem** része a jelenlegi
> rendszernek, a tesztek nem fedik, eredményként nem hivatkozható.
> Lásd a [docs/LEGACY.md](docs/LEGACY.md) fájlt. A karbantartott kód a
> `ggwb/`, a `tests/test_*.py` tesztekkel.

## Mit csinál a rendszer?

1. **Bemenet:** Gravity Spy spektrogramok négy időablakban
   (0,5 / 1 / 2 / 4 másodperc), detektor- és futamjelöléssel.
2. **Osztályozás:** konvolúciós neurális háló (CNN) típusonként és
   alpopulációnként, százalékos bizalommal, top-3 jelölttel.
3. **Diagnosztika:** fizikai jellemzők (vonal útja, frekvencia-csúszás,
   vastagság, fényesség, időtartam, felharmonikus), háttérprofil-
   eltérés, hasonlóság-keresés.
4. **Ismeretlen-elutasítás:** testvér-őr és meta-modell próbálja
   kiszűrni az ismeretlen jelet emberi ellenőrzésre (jelenleg gyenge,
   lásd lent).
5. **Kimenet:** típus + bizalom százalék + diagnosztikai magyarázat +
   bizonytalanság-jelölés.

## Mérési rend (lépésről lépésre)

1. Csak **biztos címkére** tanítunk; szakértői gyűjteménycímke nem
   konszenzus, gépi pszeudocímke nem bizonyított címke.
2. Tisztaság-ellenőrzés, deduplikálás (azonosító, URL, kép-hash),
   negatív kontroll minden mérésnél; szivárgás 0 kell legyen.
3. **Kísérleti kapu:** felismerés legalább 90%, hamis pozitív
   legfeljebb 5%, legalább 90% bizalmú hamis pozitív legfeljebb 2%,
   Wilson 95% felső korlát legfeljebb 10% — minden maggal és
   ensemble-lel (több modell együttes döntésével).
4. **Bizonyított kapu:** felismerés legalább 95% friss, érintetlen
   mintán, minden maggal. Cél osztályonként legalább 500, lehetőleg
   1000 friss teszt; 100–382 mintát végleges bizonyítéknak nem
   fogadunk el.
5. Protokoll a mérés előtt rögzítve, modellek és küszöbök
   befagyasztva, hangolás a teszten tilos. A mért friss halmaz
   utána adaptív anyagnak számít.
6. Ismeretlen-elutasítási kapu: 95% elutasítás, 90% ismert
   felismerés, legfeljebb 2% magas bizalmú tévedés.

## Minden fő típus és alpopuláció

A teljes táblázat darabszámokkal, tesztmintával, felismeréssel,
hamis pozitívval és kapuítélettel:
**[docs/STATUS_TABLE.hu.md](docs/STATUS_TABLE.hu.md)**
(angolul: [docs/STATUS_TABLE.md](docs/STATUS_TABLE.md)).

## Fő típusok: tanító darabszám, teszt, felismerés, hamis pozitív, kapu

Tanító darabszám az adott osztály legerősebb modelljéből. Ahol több modell van, a táblázat a bizonyított vagy kísérleti szintet adó modellt mutatja. Ahol adat hiányzik: nincs adat.

**2026-12-18 esti körök:** Low_Frequency_Lines friss felismerés 91,2% / 84,8%, ensemble 89,2%, hamis pozitív friss kontrollon ensemble 0,8% — gyenge, szint nélkül. Power_Line friss felismerés H1 250/250, L1 250/250, hamis pozitív friss nem-Power_Line 5,9% — kísérleti-gyenge, kapu nem. Chirp két detektoros próba kapu teljesült kísérleti szinten kis mintán (BBH 100%, BNS 97,5% rho=12-nél, glitch hamis pozitív 1,25%), szigorú fő típus számba nem számítva. Összesítés akkor: 18/23 és 21/48. *(Ez a 2026-12-18-i összegzés felülírva/archiválva 2026-12-27-én; az aktuális állás 41/63, lásd audit_log/2026-12-27-p0-cleanup.md.)*

| Név | Fő típus vagy alpopuláció | Tanító darabszám | Teszt minta | Felismerés | Hamis pozitív | Kapu |
|---|---|---:|---:|---:|---:|---|
| Extremely_Loud | fő típus | 222 | 47, friss O4 8, 1000-es 934 | 100%, O4 friss 100%, 1000-es 94,1% | 0%, O4 friss 0,91% | igen |
| Low_Frequency_Burst | fő típus | 185 | 39, 1000-es 998 | 100%, 1000-es 91,5% | O4 tesztben nincs adat, 1000-es 2,21% | igen |
| Blip | fő típus | 280 | 60, friss O4 993, 1000-es 992 | 98,3%, O4 friss 96,2%, 1000-es 86,2% | O4 friss 0,24%, 1000-es 3,45% | igen |
| No_Glitch | fő típus | 280 | 58, friss O4 3, 1000-es 949 | 98,3%, 1000-es 99,9% | 1000-es 26,09% nem tanított osztályok miatt | igen O4 tesztben, nem korszakátvitelben |
| Scattered_Light | fő típus | 280 | 60, friss O4 469, 1000-es 996 | 98,3%, O4 friss 99,6%, 1000-es 99,3% | O4 friss 0,74%, 1000-es 3,54% | igen |
| Koi_Fish | fő típus | 280 | 60, friss O4 984, 1000-es 963 | 96,7%, O4 friss 95,3%, 1000-es 89,1% | O4 friss 1,69%, 1000-es 0,67% | igen |
| Repeating_Blips | fő típus | 205 | 44, friss O3 194, 1000-es 945 | 93,2%, friss 97,4%, 1000-es 90,2% | 1000-es 6,21% | igen friss O3, nem 1000-es |
| Power_Line | fő típus | 83 új esemény (o4-v9: tanító 58, validáció 12, teszt 13) | teszt n=13 | 12/13 helyes (92,3%), másodlagos 37/43 (H1 13/18, L1 24/25) | ensemble 0,8% (18/2300), None_of_the_Above 5,3% (16/300) | ❓ nem, szint nincs: kis tesztminta (n=13), címkénkénti FP-kapu nem teljesült; nagyobb érintetlen minta kell |
| Blip_Low_Frequency | fő típus | 335 gépi pszeudocímke (emberi erős csak 27, kép nélkül) | 220 gépi pszeudocímke | ensemble 99,1% | 1,3% | ✓* lezárt, kevés anyag — kísérleti-gyenge, csak gépi egyezés, emberi címkés teszt nincs |
| 1080Lines | fő típus | 21 | 34, 1000-es 996 nem tanított modellben | 34/34 kísérleti | nincs adat | igen kísérleti, kicsi minta |
| Scratchy | fő típus | 36 | 18, 1000-es 841 nem tanított modellben | 18/18 kísérleti | nincs adat | igen kísérleti, kicsi minta |
| Air_Compressor | fő típus | 54 | 11, friss pool 15 | 11/11 kísérleti | nincs adat | igen kísérleti, kicsi minta |
| Wandering_Line | fő típus | 24 emberi/szakértői | 23 emberi/szakértői, nem friss (adaptív) | ensemble 78,3% (18/23, 2026-12-19) | 1/600 | ✓* lezárt, kevés anyag — nem, felismerési kapu bukik |
| Violin_Mode | fő típus | 6, javítva gyűjteményanyaggal | 8, friss 90, 1000-es 515 nem tanított modellben | 62,5%, friss javítva 94,4–95,6% | friss 0% | igen kísérleti gyűjteménycímkével, nem konszenzus |
| Paired_Doves | fő típus | 81 | 40 | 95,0% | 0% | igen kísérleti, O1/O2 anyag |
| 1400Ripples | fő típus | 400 | 100 | 100% | 0% | igen kísérleti, O1 L1-ferde |
| Whistle | fő típus | 400 | 145, 1000-es 976 nem tanított modellben | 95,9–99,3% | 0,3–1,7% | igen kísérleti |
| Fast_Scattering | fő típus | 400 | 99, friss pool 70 | 97,0–98,0% | 0,7–3,2% | igen kísérleti, O3 L1-ferde |
| Helix | fő típus | nincs adat (szigorú anyag 234) | 50 | 100% mindkét maggal (50/50) | kontroll 0,49% / 1,97% | igen kísérleti, nem O4 bizonyíték, korszak/detektor-átvitel nem bizonyított |
| Light_Modulation | fő típus | nincs adat (szigorú anyag 223) | 40 | 97,5% mindkét maggal (39/40) | kontroll 0,33% / 1,15% | igen kísérleti, nem O4 bizonyíték, korszak/detektor-átvitel nem bizonyított |
| Tomte | fő típus | fő típusként eredetileg 2, altípusként neoTomte 804 | friss O1–O3 500 | 99,4% / 99,6%, ensemble 99,4% | kapu teljesül | ✅ igen bizonyított friss O1–O3 mintán, nem O4 bizonyíték |
| Low_Frequency_Lines | fő típus | 7, altípusként lfl_sans_cap 554 | friss érintetlen 500, kontroll 1800 | magonként 91,0–94,2%, ensemble 92,8% (464/500) | ensemble 1,2% (22/1800), Scattered_Light 3,0% (9/300) | ✅ igen kísérleti, kapu minden maggal teljesül; bizonyított nem (95% felismerés nincs) |
| Chirp | fő típus, valódi jel | 291 detektor-minta, 116 esemény | beültetett BBH és BNS valódi zajban | BBH 97,2%, BNS 100% rho=12-nél | glitch hamis pozitív típusonként 8,3% | ❓ nem, kapu bukik, két detektoros egyidejűségi próba kell |

## Alpopulációk: tanító darabszám, teszt, felismerés, hamis pozitív, kapu

| Név | Fő típus vagy alpopuláció | Tanító darabszám | Teszt minta | Felismerés | Hamis pozitív | Kapu |
|---|---|---:|---:|---:|---:|---|
| beam_jitter | alpopuláció | 179 | 35 | 100% | friss kontroll 0–0,9% | igen kísérleti |
| hz589 / 589 Hz | alpopuláció | 192 | 41 | 95,1–100% | friss kontroll 0% | igen kísérleti |
| fairy / Fairy tall fireball | alpopuláció | 72 (2026-12-18-i futás) | friss 55 | ensemble 76,4% | 0,5–1,0% | ❌ nem, címke vegyes, szétválasztás kell |
| neotomte / neoTomte | alpopuláció | 300 (2026-12-18-i futás) | friss 0 | nincs friss mérés | 0% | ❓ gyűjtemény kimerült, új epizód/friss teszt kell |
| virgo_cone / Virgo Cone | alpopuláció | 300 (2026-12-18-i futás) | friss 100, nem validált maradék | 0,0% | 0% | ❌ nem, címkezaj + alultanítás |
| fireball_flock | alpopuláció | 168 | 36, friss 50 | 44,4–58,3%, friss javítva 92–96% | friss 0% | igen kísérleti javítva |
| damped_crown | alpopuláció | 66 | 14 | 100% | 0,09–0,26% | igen kísérleti |
| steam_whistle | alpopuláció | 50 | 11 | 100% | 0,77–1,54% | igen kísérleti |
| mf_ripple_comb | alpopuláció | 54 | 12 | 100% | 1,03–1,28% | igen kísérleti |
| bird_call | alpopuláció | 158 | 34 | 97,1% | 1,28–2,57% | igen kísérleti |
| lfl_sans_cap | alpopuláció | 300 (2026-12-18-i futás) | friss 0 | nincs friss mérés | 0% | ❓ friss teszt nincs, sapka-arány jellemző folytatandó |
| pizzicato | alpopuláció | 124 (2026-12-18-i futás, +44 új) | friss 88 | ensemble 1,1% (küszöb nélkül 54,5%) | 0% | ❌ nem, alultanított futás, hosszabb tanítás kell |
| violin_downconverted | alpopuláció | 104 + helyi kontroll | friss érintetlen 54, kontroll 230 | magonként 79,6–90,7%, ensemble 87,0% (47/54) | ensemble 1,7% (4/230) | ❌ nem, felismerési kapu minden maggal nem teljesül; gyűjtemény-maradék kimerült |
| virgo_33hz_line | alpopuláció | 62 | 13 | 100% | 2,57–2,83% | igen kísérleti |
| virgo_willow | alpopuláció | 65 | 14 | 100% | 0,77–0,86% | igen kísérleti |
| virgo_knotted_rope_50hz | alpopuláció | 67 | 14 | 100% | 0,43–0,68% | igen kísérleti |
| virgo_72hz_ripple | alpopuláció | 62 | 13 | 100% | 0,94–1,11% | igen kísérleti |
| virgo_angel | alpopuláció | 52 | 11 | 100% | 0,34% | igen kísérleti |
| virgo_braid_19hz | alpopuláció | 71 | 15 | 100% | 0,51–0,60% | igen kísérleti |
| virgo_mushroom | alpopuláció | 58 | 12 | 100% | 0,09–0,17% | igen kísérleti |
| cairn_l1 | alpopuláció | 60 | 13 | 92,3% | 1,37–3,51% | igen kísérleti |
| l1_045hz_scattering | alpopuláció | 73 | 15 | 100% | 0–0,09% | igen kísérleti |
| ecc_crown_h | alpopuláció | 114 | 24 | 95,8% | 0,43–0,68% | igen kísérleti |
| ub_fountains | alpopuláció | 51 | 11 | 100% | 1,54–4,45% | igen kísérleti |
| virgo_left_slanting_blip | alpopuláció | 32, friss bővítéssel | friss 60 | friss 91,7–96,7% | friss 2,26–3,85% | igen kísérleti javítva |
| trumpetfish_blip | alpopuláció | 55, friss bővítéssel | friss 60 | friss 91,7–96,7% | friss 2,38–2,60% | igen kísérleti javítva |
| ecc_sparrows | alpopuláció | 166 | friss 0 | nincs friss mérés | 0% | ❓ friss teszt nincs, definíciótisztítás + új anyag kell |
| virgo_420hz_sdb1_line | alpopuláció | 212 (+14 validáció) | friss érintetlen 41, kontroll 165 | 82,9% (34/41) minden változattal | 0/165 | ❓ diagnosztika, kapu nem teljesül, n<50, neg_line_other kontroll hiányzik |
| virgo_480hz_ssfs_line | alpopuláció | 166 (2026-12-18-i futás, +49 új) | érintetlen 60 | kombinált CNN-kapuőr + mért frekvencia 93,3% minden maggal | 0,2% | ✅ igen kísérleti, csak kombinált módszerrel |
| virgo_bird_chorus | alpopuláció | 32 | érintetlen 0 (régi 6/7, 7/7) | nincs érintetlen mérés | CNN 7,8% | ▣ B alkalmazva: komplexum/alfajjelölés, archivált bizonyítéksor |
| virgo_meadow | alpopuláció | 72 (2026-12-18-i futás) | 6 | 5/6, régi 26/53 | 0,6% | ▣ B alkalmazva: bizonytalan komplexum, archivált bizonyítéksor |
| virgo_west_end_roll | alpopuláció | 111 (2026-12-18-i futás) | érintetlen 0 | régi CNN 0/70 | 0% | ✓* lezárt, kevés anyag — nem, nincs teszt |
| agriculture_fast_scattering | alpopuláció | 29 (2026-12-18-i futás) | 9 | 0% | 1,3% | ◐ A alkalmazva: Fast_Scattering epizódjelölés, nem aktív sor |
| scratchy_to_drenched | alpopuláció | 46 (2026-12-18-i futás) | 14 | ensemble 79% | 7,3% | ▣ B alkalmazva: átmeneti/diagnosztikai jelölés, archivált bizonyítéksor |
| loud_50hz | alpopuláció | 50 H1 (2026-12-18-i futás; +126 kép nehéz negatív/kontroll) | 14 | ensemble 79% | 8,0%, új vonalakon 0/72 | ❓ közel, CNN nehéz negatívokkal folytatandó |
| ecc_1sec512 | alpopuláció | 47 | 4 | ensemble 75% | 4,5% | ❌ nem, kevés teszt, keverék |
| lion_line_100hz | alpopuláció | 39 (2026-12-18-i futás) | 11 | ensemble 91% | 12,2% | ❌ nem, vonal/pontozott nem válik szét |
| ub_o3_longship | alpopuláció | nem tanítva | 0 | nincs mérés | — | ▣ B alkalmazva: definícióig archivált bizonyítéksor |
| fireball_kulso | alpopuláció | 45 (2026-12-18-i futás, definíció-szűrt 70/154) | 14 | ensemble 7% | 2,9% | ❌ nem, két populáció |
| emma_gnarly_whistles | alpopuláció | 47 (2026-12-18-i futás) | 14, nem érintetlen | ensemble 100% | 3,3% (Wilson-felső 8,2%) | ❓ legígéretesebb, definíció + érintetlen teszt kell |
| lion_virgo_peanuts | alpopuláció | 44 (2026-12-18-i futás) | 13 | ensemble 54% | 4,7% | ✓* lezárt, kevés anyag — elvetés javasolt |
| lion_line_256hz | alpopuláció | 35 (2026-12-18-i futás) | 12 + friss 4 | ensemble 83,3% / friss 4/4 | kontroll 5,6%, nehéz negatív 45,1% | ✓* lezárt, kevés anyag — nem, bike_chain gyakorlatilag azonos |
| ecc_tuningforks | alpopuláció | 24 (2026-12-18-i futás) | 12 + friss 4 | ensemble 83,3% / friss 2/4 | 3,4% | ✓* lezárt, kevés anyag — nem, kevés anyag |
| hz589_kulso | alpopuláció | 192 (2026-12-18-i futás) | 41 + külső 6 | 100% / 6/6 | 3,1%, nehéz negatív 53% | ◐ A alkalmazva: hz589 ellenőrző halmaz, nem aktív sor |
| ub_lowfreq_wanderers | alpopuláció | 32 (2026-12-18-i futás) | 16 + friss 1 | 100% | 29,4% | ▣ B alkalmazva: átmeneti/diagnosztikai jelölés, archivált bizonyítéksor |
| coil_driver | alpopuláció | nem tanítva külön | — | nincs külön mérés | — | ◐ A alkalmazva: violin_downconverted aljelölés, nem aktív sor |
| line_1075_1120hz | alpopuláció | 6 összesen | — | LOO prototípus 3/6 | — | ✓* lezárt, kevés anyag — anyaghiány |
| wandering_harmonics | alpopuláció | 14 (2026-12-18-i futás) | 7 | 71,4% | 1,9% | ✓* lezárt, kevés anyag — kapu nem, alfajként diagnosztika |

## Kudarcok és nyitott problémák (őszintén)

### Ismeretlen-elutasítás — a rendszer leggyengébb pontja
A zárt halmazra tanított osztályozó ismeretlen jelet is ismert típusnak
mondhat. Irányadó legjobb eredmény helyi adaptív anyagon: **elutasítás
63,0%, ismert felismerés 83,1%, magas bizalmú tévedés 16,2%**. A kapu
(95% / 90% / legfeljebb 2%) **messze nem teljesül**, szint nincs.
A kiértékelő kód és a definíciók a
[`training/open_set/`](training/open_set/README.md) mappában vannak;
a bemenő pontszám-anyag nincs ebben a tárolóban, ezért a számok
**a tárolóból önmagában nem reprodukálhatók**. A bemenetek
ellenőrző összeggel azonosítva szerepelnek az
[`audit_log/2026-12-27-score-and-manifest-archive.json`](audit_log/2026-12-27-score-and-manifest-archive.json)
jegyzékben, és közzé vannak téve a
[pontszám- és manifest-archívum kiadásban](https://github.com/kerepeczki-zsolt/GGWB-Cartographer/releases/tag/archive-2026-12-27)
(ZIP SHA-256:
`34fb7ce68588621bf13b642bf84bfb723433a293b958dafa4b56551d9b810f30`),
így külső bíráló is letöltheti és ellenőrizheti őket; lásd
[`audit_log/2026-12-27-release-archive-published.md`](audit_log/2026-12-27-release-archive-published.md).
Ez a közölt számok reprodukálhatósága, nem vakteszt.

2026-12-25-én négy célzott kör futott, **egyik sem lett átvéve**:
| Kör | Elutasítás | Ismert felismerés | Magas bizalmú tévedés |
|---|---:|---:|---:|
| Szűkebb testvér-őr | 59,8% | 83,5% | 18,0% |
| Szomszéd-egyezés | 60,3% | 83,5% | 18,3% |
| Kettős vétó (fizikai távolság + energia) | 64,0% | 82,5% | 16,1% |
| Tanításoldali kihagyott-családos ellenpéldák | 55,3% | 82,8% | 17,6% |
| **Irányadó legjobb (változatlan)** | **63,0%** | **83,1%** | **16,2%** |

Segédcsatornás kör (2026-12-25): 0 közös használható minta — a helyi
anyag O1/O2 kori (2015–2017), a nyilvános segédcsatorna-adat O3/O4
kori, időben nem találkoznak. Ez forráshiány, nem a módszer cáfolata.

### További őszinte korlátok
- **Power_Line:** o4-v9 teszt n=13, 12/13 helyes; másodlagos 37/43.
  Kis minta, szint nincs; hamispozitív-oldal: 2300 kontroll,
  ensemble 0,8%, de None_of_the_Above 5,3%.
- **violin_downconverted:** friss 54 pozitívon 87,0%; detektorátviteli
  hiba (L1 92,2%, H1 0/3), érintetlen H1 pozitív helyben 0.
- **virgo_420hz:** friss 41 pozitívon 82,9%, hamis pozitív 0/165;
  n<50, szint nem adható.
- **Chirp:** kis mintás kísérleti kapu (BBH 100%, BNS 97,5%, glitch
  hamis pozitív 1,25%), bizonyított szint nincs, Virgo nem mérve.
- **Fairy, emma_gnarly:** érintetlen helyi pozitív 0/0.
- **Loud_50hz:** maghatár (46–50 Hz) definíciós döntésre vár.
- 8 sor ✓* „lezárt, kevés anyag” (nem pipa): Blip_Low_Frequency,
  Wandering_Line, virgo_west_end_roll, lion_virgo_peanuts,
  lion_line_256hz, ecc_tuningforks, line_1075_1120hz,
  wandering_harmonics.
- Nincs sztochasztikus-háttér (SGWB) keresés és nincs élő
  LIGO-kapcsolódás. A webes felület Frame-olvasása valódi mintán nem
  igazolt, Q-nézete közelítő, ezért kódja nincs ebben a repóban.


## Adat

- Tanító spektrogramok: [DATA.hu.md](DATA.hu.md) — 31 868 spektrogram,
  22 osztály, Drive-link és SHA-256 jegyzék
  (`data/spectrogram-manifest.csv`).
- Hivatalos nyilvános forrás: Zenodo, DOI 10.5281/zenodo.1476551,
  CC BY 4.0.
- Nyilvános adatkapcsolatok: GWOSC, Zooniverse/Gravity Spy,
  aLOG (csak olvasás).

## Kód és tesztek

- `ggwb/` — spektrogram, diagnosztika, ismeretlen-elutasítás,
  nyilvános adatkapcsolatok moduljai.
- `speculative/` — technoszignatúra-sablonok gondolatkísérlete,
  leválasztva az osztályozóról; nem detektortudomány, nem számít
  bele az állapot-táblázatba, nem bizonyíték. Lásd
  [speculative/README.md](speculative/README.md).
- `tests/test_*.py` — 36 automatikus teszt. Futtatás:
  `pip install -r requirements.txt && python -m pytest -q`
  (a `pyproject.toml` csak a valódi tesztfájlokat futtatja; a régi
  kísérleti fájlok — `tests/blind_test.py`, `audits/`, `scripts/` —
  történeti anyagok, nem tesztek, a teszt útjából ki vannak véve).
- Részletes módszertan: [docs/METHODOLOGY.hu.md](docs/METHODOLOGY.hu.md),
  hivatkozások: [docs/REFERENCES.md](docs/REFERENCES.md),
  reprodukálhatóság: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md),
  fejlesztési napló kudarcokkal:
  [docs/DEVELOPMENT_LOG.hu.md](docs/DEVELOPMENT_LOG.hu.md).

## Mi hiányzik a kész rendszerhez?

1. Ismeretlen-elutasítás 63,0% → 95% kapu (új, nyílt halmazra tervezett
   architektúra vagy új O3/O4 kori, segédcsatornás anyag kell).
2. Fő típusok kísérletiből bizonyított szintre, nagy friss mintán.
3. Bizonyított alpopuláció jelenleg 0.
4. Segédcsatorna- és mérnökinapló-összekapcsolás, kiváltó ok
   összefoglalója.
5. Sztochasztikus háttér keresése és élő kapcsolódás — csak működő
   osztályozó után, külön lépésben.

## Útiterv

Lásd [docs/ROADMAP.md](docs/ROADMAP.md): nyílt halmazú ismeretlen-elutasítás,
bizonyított szintű bizonyíték nagy friss mintákon, segédcsatorna-összekapcsolás
O3/O4-korszakú anyagon, a modellfolyamat csomagolása.

## Köszönetnyilvánítás

Ez a munka a Gravity Spy projekt (Zooniverse), a Gravitational Wave Open
Science Center (GWOSC), a GWpy és a LIGO/Virgo/KAGRA detektorjellemzési
irodalom nyilvános adataira és eszközeire épül; lásd
[docs/REFERENCES.md](docs/REFERENCES.md). A tanítóadat CC BY 4.0 alatt,
hivatkozással használt (lásd [DATA.hu.md](DATA.hu.md)). Ez független
kísérleti projekt, nem hivatalos LIGO-termék, és a LIGO Scientific
Collaboration jóváhagyását nem állítjuk.

## Hivatkozás

A szoftver használatakor kérjük, hivatkozzon a [CITATION.cff](CITATION.cff)
fájlra (GitHub: „Cite this repository").

## Licenc

MIT, lásd [LICENSE](LICENSE). Közreműködés: [CONTRIBUTING.md](CONTRIBUTING.md).
Magatartási kódex: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Biztonság: [SECURITY.md](SECURITY.md). Változásnapló: [CHANGELOG.md](CHANGELOG.md).
