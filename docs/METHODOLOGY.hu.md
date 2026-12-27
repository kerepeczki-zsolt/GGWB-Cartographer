# Módszertan

**Állapot: kísérleti.** 41/63 típus pipa (fő típus 19/23: 8 bizonyított,
11 kísérleti; alpopuláció 22/40, mind kísérleti; bizonyított alpopuláció
0). Ismert felismerés 83,1%, ismeretlen-elutasítás 63,0%, magas bizalmú
elfogadott ismeretlen 16,2% (helyi adaptív anyag, 2026-12-25). A kapu
95% / 90% / legfeljebb 2% **nem teljesül**. Sztochasztikus háttér (SGWB)
keresését és élő LIGO-kapcsolódást nem állítunk; az osztályozás csak első
lépcső.

## Cél
Detektoronként és futamonként osztályozó rendszer alpopulációkkal és
diagnosztikával, végül korrelált ismeretlen jelek és sztochasztikus
háttér. A rendszer nyilvános címkékből fejlődik; ember a szokatlan és
bizonytalan eseteket ellenőrzi, nem tömegben osztályoz.

## Adat
- Gravity Spy / Zooniverse nyilvános címkék és spektrogramok (négy ablak:
  0,5/1/2/4 mp). A tanítóarchívum elérhetősége: DATA.hu.md.
- GWOSC nyilvános strain és a nyilvános segédcsatorna-részhalmaz
  (O3 H1 40 / L1 46; O4 H1 14 / L1 11). A detektoronkénti kb. 200 000
  segédcsatorna nem nyilvános, nem használjuk és nem állítjuk.
- TrainingSet leltár: 31 868 valódi PNG, 7 967 esemény x 4 ablak,
  22 hibatípus, erősen kiegyensúlyozatlan; üres duplikátumok karanténban.

## Spektrogram
Hivatalos Gravity Spy módszer GWpy Q-transzformmal: 16384 Hz, 64 mp blokk,
frange (10, 2048) Hz, qrange (4, 64), fehérítés, normalizált energia
clim (0, 25,5), log2 frekvenciatengely (`ggwb/spectrogram.py`).

## Címkézési fegyelem
Csak biztos típusra tanítunk. Minden forrást ellenőrzünk. Szakértői
gyűjteménycímke nem konszenzus; gépi pszeudocímke soha nem bizonyított
címke. Bizonyíték csak tisztaság-ellenőrzés, deduplikálás, negatív
kontroll és teljesített kapu után van.

## Szintek és kapuk
- *Kísérleti*: kaput teljesített korlátozott vagy adaptív anyagon.
- *Bizonyított*: előre rögzített protokoll friss, érintetlen mintán,
  minden maggal; cél osztályonként legalább 500, lehetőleg 1000 friss
  teszt esemény, ahol anyag van. Kis teszt (100-382 esemény) nem végleges
  bizonyíték.
- Ismeretlen-elutasítási kapu: 95% elutasítás, 90% ismert felismerés,
  legfeljebb 2% magas bizalmú elfogadott ismeretlen. Jelenleg:
  63,0% / 83,1% / 16,2%.

## Amit az ismeretlen-elutasításra próbáltunk (2026-12-25, egyik sem átvéve)
Szűkebb testvér-őr 59,8%; szomszéd-egyezés 60,3%; kettős vétó (fizikai
távolság + energia) 64,0% / 82,5% / 16,1%; tanításoldali, kihagyott
családos ellenpéldák 55,3%. Segédcsatorna nem köthető: a helyi anyag
O1/O2-kori, a nyilvános segédadat O3/O4, közös minta 0. Diagnózis: zárt
halmazra tanult térben végzett nyílt halmazú elutasítás; tartós megoldás
a nyitott halmazra tervezett architektúra, nem a küszöbállítás.

## Diagnosztika
Segédcsatornás robusztus statisztika (`ggwb/diagnostics.py`) és nyilvános
mérnökinapló-keresés (aLOG).

A technoszignatúra-sablonok gondolatkísérlete 2026-12-27-én levált az
osztályozóról, és a `speculative/` mappában él; nem része a detektor
módszertanának és bizonyítékláncának. Lásd
[../speculative/README.md](../speculative/README.md).

## Webes felület
HU/EN webes rendszer helyben elkészült (adatbetöltés, idő/frekvencia
nézet, fehérítés, spektrogram/Q, top-3 magyarázat, hasonlóság,
segédcsatorna, korrelált jel, GW sablon, napló, export). Ide **nem**
került be: még nincs kész, a Frame-olvasás valódi mintán nem igazolt, a Q-
és chirp-nézet közelítő. Mostani bevétele olyan készültséget sugallna, ami
nincs meg; igazolás után kerül be.
