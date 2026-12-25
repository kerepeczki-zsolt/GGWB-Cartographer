# Tanító spektrogramok — hol vannak

**Kísérleti kutatási rendszer — nem kész, nem bizonyított éles rendszer.**

A tanításhoz használt spektrogramok túl nagyok Git-tárolóba
(31 868 PNG, kicsomagolva 5 567 285 479 bájt), ezért a tömörített,
osztályonként rendszerezett csomag Git-en kívül van, itt igazolhatóan linkelve:

- **Tömörített csomag (a szerző példánya, linkkel elérhető, csak olvasható):**
  [TrainingSet.zip a Google Drive-on](https://drive.google.com/file/d/1gOWrnSPezHlsMkSaRjKQ4ZY_E4WmIUv7/view?usp=drivesdk) — 5 503 833 067 bájt.
- **Hivatalos nyilvános forrás:** Coughlin, S. (2018), *Updated Gravity Spy
  Data Set*, v1.1.0, Zenodo.
  DOI: [10.5281/zenodo.1476551](https://doi.org/10.5281/zenodo.1476551).
  Licenc: Creative Commons Attribution 4.0 (CC BY 4.0); a Gravity Spy
  projekt / adatkészlet szerzőjének megnevezése kötelező.
- **Ellenőrző jegyzék ebben a repóban:**
  [`data/spectrogram-manifest.csv`](data/spectrogram-manifest.csv) minden
  helyben használt spektrogramot felsorol (osztály, fájlnév, méret, SHA-256),
  a [`data/spectrogram-summary.json`](data/spectrogram-summary.json) pedig
  a darabszámokat összegzi.

## Tartalom

22 osztály, 31 868 spektrogram (eseményenként négy időablak:
0,5 / 1,0 / 2,0 / 4,0 másodperc), osztálymappákba rendezve:

| Osztály | Spektrogram |
|---|---:|
| 1080Lines | 1312 |
| 1400Ripples | 324 |
| Air_Compressor | 232 |
| Blip | 7288 |
| Chirp | 240 |
| Extremely_Loud | 1788 |
| Helix | 1116 |
| Koi_Fish | 2824 |
| Light_Modulation | 2048 |
| Low_Frequency_Burst | 2484 |
| Low_Frequency_Lines | 1788 |
| No_Glitch | 600 |
| None_of_the_Above | 324 |
| Paired_Doves | 108 |
| Power_Line | 1796 |
| Repeating_Blips | 1052 |
| Scattered_Light | 1772 |
| Scratchy | 1348 |
| Tomte | 412 |
| Violin_Mode | 1648 |
| Wandering_Line | 168 |
| Whistle | 1196 |

## Őszinte megjegyzések

- Az üres duplikátumképek tanításkor karanténba kerültek, bizonyítéknak nem számítanak.
- GPS-idő / futam a PNG-fájlnévből önmagában nem olvasható ki; eseményadat a Zenodo metaadat-CSV-jében van.
- Virgo ebben a tanítókészletben nincs.
- Az osztályozó **kísérleti**: 41/63 aktív osztály pipa, ismert felismerés 83,1%,
  ismeretlen-elutasítás 63,0% (kapu 95%, nem teljesül). Kész rendszer, SGWB-keresés
  vagy élő LIGO-kapcsolódás nincs állítva.
