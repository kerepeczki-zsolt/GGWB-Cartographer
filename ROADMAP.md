# GGWB-Cartographer — Ütemterv a valóban működőképes rendszerhez

Ez a dokumentum azt rögzíti, mi kell még ahhoz, hogy a projekt ne csak
ígéretes kísérletsorozat legyen, hanem bárki által futtatható, ellenőrizhető
és tudományosan védelmezhető rendszer. A sorrend prioritás szerinti.

## 1. Egy végleges pipeline
- Egyetlen belépési pont (pl. `scripts/run_full_h1_pipeline.py`), amely egy
  paranccsal végigfut: adatletöltés → előfeldolgozás → címkézés → felosztás →
  tanítás → kiértékelés → jelentés.
- A jelenlegi `run_full_h1_pipeline.py` csak szimulációs váz; valódi logikával
  kell feltölteni, a meglévő `scripts/` lépésekre építve.
- Minden futás rögzítse: konfiguráció, seed, csomagverziók, adat-ellenőrzőösszegek.

## 2. Reprodukálható környezet
- Teljes `requirements.txt` (kész, importok alapján kiegészítve) és
  `requirements-dev.txt` a tesztekhez.
- Verziók rögzítése legalább a kulcscsomagokra; tiszta környezetben végzett
  próba-futtatás dokumentálása.
- Gépspecifikus útvonalak kivezetése minden fájlból (jelenleg több szkriptben
  még beégetett Windows-útvonal van; lásd `docs/REPO_STRUCTURE_AUDIT.md`).

## 3. Adatútvonal: GWOSC + Gravity Spy
- GWOSC-adatok letöltése dokumentáltan (detektor, futam, GPS-időintervallum).
- Gravity Spy-címkék pontos kiadásának és hivatkozásának rögzítése a
  `DATA_AVAILABILITY.md`-ben.
- Névkonvenció, ellenőrzőösszegek és az atlasz mintaszámának visszaigazolása.

## 4. Bizonyítékcsomag a 91,67%-os eredményhez
A README-ben szereplő blind-test pontosság csak az alábbiakkal együtt
védelmezhető:
- mintaszám és osztályeloszlás train/validation/blind test bontásban;
- konfúziós mátrix számokkal (nem csak képként);
- ROC-AUC és PR-AUC, osztályonkénti precision/recall/F1;
- a baseline (Random Forest, ROC-AUC 0,5532) és a V12 eredmény közötti
  különbség magyarázata, különösen osztálykiegyensúlyozatlanság esetén;
- tanulási görbék adatai, nem csak ábrája.
Addig az eredmény előzetesnek tekintendő.

## 5. Adatszivárgás-ellenőrzés
- Időbeli és eseményszintű szétválasztás bizonyítása: ugyanaz az esemény
  vagy átfedő időszelet nem szerepelhet tanító és teszt halmazban is.
- A normalizálás/fehérítés paramétereit csak tanító adaton szabad becsülni.
- A blind test egyszeri, zárolt kiértékelésének protokollja.

## 6. H1/L1 általánosítás
- H1-en tanított modell kiértékelése L1-en és fordítva.
- Detektoronkénti eredmények külön táblázatban.

## 7. Tesztek és CI
- Egységtesztek a jelfeldolgozó magra (kész: `tests/test_core_functions.py`).
- Tesztek az adatfelosztásra és a kiértékelő metrikákra.
- GitHub Actions CI: tesztek automatikus futtatása minden push/PR esetén.

## 8. Repórend és archiválás
- A gyökérben lévő audit- és kísérleti szkriptek osztályozása kész
  (`docs/REPO_STRUCTURE_AUDIT.md`); archiválásuk külön, jóváhagyott lépésben,
  törlés nélkül.
- A `v12_deep_model.pth` modellfájl kezelése: Git LFS vagy külön kiadás,
  származással és ellenőrzőösszeggel.

## 9. Licenc — a szerző döntése
- A `LICENSE` fájl jelenleg üres. A licenc kiválasztása (pl. MIT, GPL-3.0,
  CC BY) Kerepeczki Zsolt döntése; addig a kód felhasználási feltételei
  tisztázatlanok.

## 10. Dokumentáció és kiadás
- Használati leírás: telepítés, futtatás, várt kimenetek.
- Módszertani összefoglaló a bizonyítékcsomaggal.
- Verziózott kiadás (tag + release notes), amikor a fenti pontok teljesülnek.
