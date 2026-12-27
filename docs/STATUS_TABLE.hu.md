# Állástáblázat — minden fő típus és alpopuláció

Állás 2026-12-25: **41/63 pipa**; fő típus 19/23 (8 bizonyított, 11 kísérleti); aktív alpopuláció 22/40 kísérleti, bizonyított 0; ismert felismerés 83,1%, ismeretlen-elutasítás 63,0%, magas bizalmú tévedés 16,2%, kapu nem teljesül. Kísérleti rendszer, nem kész.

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
- **Power_Line:** o4-v9 teszt n=13, 12/13 helyes; másodlagos 37/43; kis minta, szint nincs; hamispozitív-oldal
  mérhető (2300 kontroll, ensemble 0,8%, de None_of_the_Above 5,3%).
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


## Történeti mérések

# Történeti részlet (2026-12-17) — 1000-es és O4 friss mérés

Mérés lefutott: 1000-es O1–O3 minta használható 13174/13443 esemény, kizárt 269, letöltési hiba 12 kép. O4 friss minta használható 2641/2794, kizárt 153, letöltési hiba 4 kép, 120 eseményhez nem volt kép-cím. Kapu változatlan: felismerés legalább 90% kísérleti, legalább 95% bizonyított szint, hamis pozitív legfeljebb 5%, legalább 90% bizalmú hamis pozitív legfeljebb 2%, Wilson 95% felső legfeljebb 10%. Gépi címkével nem pótoltunk.

## O4 friss mérés, elsődleges O4 v9 modell

Összesített pontosság címkézett O4 eseményeken 96,46%. Ez a legerősebb új bizonyíték: Blip, Koi_Fish és Scattered_Light nagy friss O4 mintán is kaput teljesít bizonyított szinten.

| Név | Fő típus vagy alpopuláció | Teszt minta | Felismerés | Bizonytalanság-sáv Wilson 95% | Hamis pozitív | Magas bizalmú FP | Kapu 90% | Kapu 95% |
|---|---|---:|---:|---|---:|---:|---|---|
| 1080Lines | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| 1400Ripples | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Air_Compressor | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Blip | fő típus | 993 | 96.2% | 94.8–97.2% | 0.24% (4/1648) | 0.00% | igen | igen |
| Blip_Low_Frequency | fő típus | 0 | nincs adat | nincs adat | 0.19% (5/2641) | 0.04% | nem | nem |
| Chirp | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Extremely_Loud | fő típus | 8 | 100.0% | 67.6–100.0% | 0.91% (24/2633) | 0.46% | igen | igen |
| Fast_Scattering | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Helix | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Koi_Fish | fő típus | 984 | 95.3% | 93.8–96.5% | 1.69% (28/1657) | 0.48% | igen | igen |
| Light_Modulation | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Low_Frequency_Burst | fő típus | 0 | nincs adat | nincs adat | 0.04% (1/2641) | 0.00% | nem | nem |
| Low_Frequency_Lines | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| No_Glitch | fő típus | 3 | 100.0% | 43.8–100.0% | 1.82% (48/2638) | 0.72% | igen | igen |
| Paired_Doves | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Power_Line | fő típus | 0 | nincs adat | nincs adat | 0.76% (20/2641) | 0.15% | nem | nem |
| Repeating_Blips | fő típus | 0 | nincs adat | nincs adat | 4.32% (114/2641) | 0.91% | nem | nem |
| Scattered_Light | fő típus | 469 | 99.6% | 98.5–99.9% | 0.74% (16/2172) | 0.14% | igen | igen |
| Scratchy | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Tomte | fő típus | 2 | 50.0% | 9.5–90.5% | 0.34% (9/2639) | 0.00% | nem | nem |
| Violin_Mode | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Wandering_Line | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |
| Whistle | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/2641) | 0.00% | nem | nem |

Más modellek O4 friss pontossága címkézett eseményeken: másodlagos kísérleti 98,05%, régi O4 98,70%, O3 98,37%. Blip/Koi_Fish/Scattered_Light mind a négy modellnél kaput teljesít 90% és 95% szinten is. Őszinte korlát: O4 minta szinte teljesen O4a, Scattered_Light szinte csak H1 (510/516 választott), ezért nem az egész O4 futamra egyformán érvényes. Extremely_Loud n=8, No_Glitch n=3, Tomte n=2 O4 friss minta kicsi, nem bizonyíték.

## 1000-es O1–O3 mérés, elsődleges O4 v9 modell

Összesített pontosság 54,80%, n=13174. Ez korszakátviteli mérés, nem O4 bizonyíték: az O4 modell nem tanulta az összes O1–O3 osztályt, ezért nem tanított osztályok felismerése 0%. O3 modell ugyanezen mintán 75,38%, másodlagos 57,20%, régi O4 51,66%.

| Név | Fő típus vagy alpopuláció | Teszt minta | Felismerés | Bizonytalanság-sáv Wilson 95% | Hamis pozitív | Magas bizalmú FP | Kapu 90% | Kapu 95% |
|---|---|---:|---:|---|---:|---:|---|---|
| 1080Lines | fő típus | 996 | 0.0% | 0.0–0.4% | 0.00% (0/12178) | 0.00% | nem | nem |
| 1400Ripples | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/13174) | 0.00% | nem | nem |
| Air_Compressor | fő típus | 15 | 0.0% | 0.0–20.4% | 0.00% (0/13159) | 0.00% | nem | nem |
| Blip | fő típus | 992 | 86.2% | 83.9–88.2% | 3.45% (420/12182) | 1.02% | nem | nem |
| Blip_Low_Frequency | fő típus | 0 | nincs adat | nincs adat | 4.80% (632/13174) | 2.31% | nem | nem |
| Chirp | fő típus | 0 | nincs adat | nincs adat | 0.07% (9/13174) | 0.00% | nem | nem |
| Extremely_Loud | fő típus | 934 | 94.1% | 92.4–95.4% | 0.92% (112/12240) | 0.16% | igen | nem |
| Fast_Scattering | fő típus | 70 | 0.0% | 0.0–5.2% | 0.00% (0/13104) | 0.00% | nem | nem |
| Helix | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/13174) | 0.00% | nem | nem |
| Koi_Fish | fő típus | 963 | 89.1% | 87.0–90.9% | 0.67% (82/12211) | 0.16% | nem | nem |
| Light_Modulation | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/13174) | 0.00% | nem | nem |
| Low_Frequency_Burst | fő típus | 998 | 91.5% | 89.6–93.1% | 2.21% (269/12176) | 0.68% | igen | nem |
| Low_Frequency_Lines | fő típus | 990 | 10.0% | 8.3–12.0% | 0.01% (1/12184) | 0.00% | nem | nem |
| No_Glitch | fő típus | 949 | 99.9% | 99.4–100.0% | 26.09% (3190/12225) | 15.00% | nem | nem |
| Paired_Doves | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/13174) | 0.00% | nem | nem |
| Power_Line | fő típus | 998 | 42.3% | 39.3–45.4% | 0.30% (37/12176) | 0.02% | nem | nem |
| Repeating_Blips | fő típus | 945 | 90.2% | 88.1–91.9% | 6.21% (760/12229) | 1.01% | nem | nem |
| Scattered_Light | fő típus | 996 | 99.3% | 98.6–99.7% | 3.54% (431/12178) | 1.18% | igen | igen |
| Scratchy | fő típus | 841 | 0.0% | 0.0–0.5% | 0.00% (0/12333) | 0.00% | nem | nem |
| Tomte | fő típus | 996 | 40.6% | 37.6–43.6% | 0.10% (12/12178) | 0.00% | nem | nem |
| Violin_Mode | fő típus | 515 | 0.0% | 0.0–0.7% | 0.00% (0/12659) | 0.00% | nem | nem |
| Wandering_Line | fő típus | 0 | nincs adat | nincs adat | 0.00% (0/13174) | 0.00% | nem | nem |
| Whistle | fő típus | 976 | 0.0% | 0.0–0.4% | 0.00% (0/12198) | 0.00% | nem | nem |

Korszakátvitelben kaput teljesít 90% szinten: Extremely_Loud, Low_Frequency_Burst, Scattered_Light. 95% szinten csak Scattered_Light. Repeating_Blips felismerése 90,2%, de hamis pozitívja 6,21%, kapu nem teljesül. No_Glitch felismerése 99,9%, de hamis pozitívja 26,09%, mert nem tanított osztályokat No_Glitchnek mond.
