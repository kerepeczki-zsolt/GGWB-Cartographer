# Régi kísérletek archívuma

Ez a mappa a GGWB-Cartographer első, kísérleti fejlesztési szakaszából
származó anyag egyetlen jegyzéke. Ez csak történeti anyag, és **nem
része a jelenlegi rendszernek**.

> **Fizikai áthelyezés állapota:** az alább felsorolt 66 régi szöveges
> fájl (gyökérszintű kísérleti szkriptek, `scripts/`, `audits/`,
> `pipeline/`, `framework/`, a nem automatikus `tests/` fájlok és a korai
> szöveges jelentések) átkerült ebbe az archív mappába, és az eredeti
> helyükről törölve lettek. A bináris régi anyag — a 2 200 `.npy` tömb a
> `LIGO_Gold_Standard/` és `LIGO_VALIDATED_DATA/` mappákban, a
> `v12_deep_model.pth` és a `logs/*.png` képek — még az eredeti
> helyükön vannak, mert a feltöltési
> út csak UTF-8 szöveget fogad, bináris fájlt tömegesen nem tud
> áthelyezni. Ezek csak történeti anyagok, nem karbantartott kód és nem
> jelenlegi bizonyíték.

## Itt jegyzékbe vett régi anyag

- Gyökérszintű kísérleti szkriptek, köztük `master_audit.py`,
  `deep_hunter.py`, `live_sentinel.py`, `injector.py`, `q_scan.py`,
  `path_fix_audit_v19.py`, `TOTAL_SYSTEM_AUDIT_v26.py`, valamint hasonló
  audit-, kereső-, őr-, injektor-, jelentés- és megjelenítő szkriptek.
- Kísérleti kód a `scripts/`, `audits/`, `pipeline/` és `framework/`
  mappákban.
- Nem automatikus kísérleti fájlok a `tests/` mappában:
  `blind_test.py`, `injection_test.py` és `total_blind_test.py`. Ezek
  nem részei a CI által futtatott 15 automatikus tesztnek.
- `LIGO_Gold_Standard/` és `LIGO_VALIDATED_DATA/`: 2 200 darab `.npy`
  tömb korai szimulációs és ellenőrzési kísérletekből. A mappanevek
  ellenére ezek **nem hivatalos LIGO-adatok**, nem ellenőrzött
  aranystandardok, és nem bizonyítékok egyetlen jelenlegi eredményre
  sem.
- Korai jelentésanyagok, köztük `L1_FINAL_REPORT.md`, `L1_*.json`,
  `GGWB_Anomaly_Report.csv`, `final_scan_report.txt` (2026-12-27-én eltávolítva a gyökérből, lásd `audit_log/2026-12-27-p0-cleanup.md`),
  `hiteles_jegyzokonyv_22.csv`, `v12_deep_model.pth` és `logs/*.png`.

## Miért van elkülönítve ez az anyag?

- Egyes fájlok az eredeti fejlesztőgép rögzített helyi útvonalait
  tartalmazzák.
- Egyes adatok szintetikusak vagy szimuláltak, és meghaladott,
  túlzó elnevezést használnak.
- Az ezekben szereplő állítások és számok a jelenlegi mérési rend és
  kapuk előttiek, jelenlegi eredményként nem hivatkozhatók.
- Az anyagot az automatikus tesztek és a CI nem fedik, változtatás
  nélkül esetleg nem is fut.

## Jelenlegi rendszer

A karbantartott kód a `ggwb/`, az automatikus tesztek a
`tests/test_*.py` fájlokban vannak. A jelenlegi állás továbbra is
kísérleti: 41/63 aktív osztály pipás (fő típus 19/23; alpopuláció
22/40), ismert felismerés 83,1%, ismeretlen-elutasítás 63,0%, magas
bizalmú tévedés 16,2%. Az ismeretlen-elutasítási kapu nem teljesül.

Lásd: [../../docs/LEGACY.md](../../docs/LEGACY.md) és a repó
[magyar főoldala](../../README.hu.md).
