# Repószerkezeti audit — gyökérszkriptek osztályozása

Cél: áttekinteni, mi maradjon a gyökérben, mi kerüljön archiválásra, és mi
igényel döntést. **Ebben a lépésben fájlt nem mozgattunk és nem töröltünk**;
az archiválás külön, jóváhagyott művelet lesz.

## Megtartandó a gyökérben / magként kezelendő
| Fájl | Indok |
|---|---|
| `core_functions.py` | Dokumentált jelfeldolgozó mag, egységtesztekkel. |
| `view_results.py` | Eredménynéző; útvonalai paraméterezve lettek. |
| `master_processor.py` | Több szkript importálja; a pipeline része lehet. |
| `downloader.py`, `injector.py`, `reporter.py`, `visualizer.py` | Funkcionális segédmodulok; a végleges pipeline-ba illesztendők vagy `pipeline/` alá rendezendők. |

## Archiválandó jelölt (kísérleti/audit sorozat)
Ezek egymást követő verziók és egyszeri ellenőrzések; történeti értékük van,
de a gyökérben elfedik a végleges változatot. Javasolt helyük: `archive/`
mappa, verziókövetésben megőrizve.

`TOTAL_SYSTEM_AUDIT_v26.py`, `deep_audit_v17.py`, `deep_diagnostic.py`,
`deep_hunter.py`, `desktop_audit_v15.py`, `drastic_audit_v22.py`,
`full_dataset_audit_v16.py`, `image_audit_v24.py`, `master_audit.py`,
`path_fix_audit_v19.py`, `strict_50_audit_v21.py`, `training_set_audit.py`,
`live_discovery.py`, `live_fetcher.py`, `live_sentinel.py`,
`sentinel_mode.py`, `q_scan.py`, `real_scan.py`, `catalog_trainer.py`,
`full_catalog_sync.py`, `visual_verify.py`

## Döntésre vár
- Melyik audit futott utoljára érvényesen, és melyik eredménye hivatkozható?
- A `scripts/` alatti verziózott szkriptek (v12, v14, v30, v32) közül melyik a
  végleges tanító és blind-test belépési pont?
- A `tests/` jelenlegi fájljai (`blind_test.py`, `injection_test.py`,
  `total_blind_test.py`) futtatható ellenőrző szkriptek, nem pytest-tesztek;
  átírásuk vagy átnevezésük javasolt, hogy ne keveredjenek az egységtesztekkel.

## Ismert problémák, külön javítással
- Beégetett, gépspecifikus Windows-útvonalak több fájlban
  (`catalog_trainer.py`, `downloader.py`, `framework/core/training_engine.py`,
  `master_audit.py`, `pipeline/classifier.py`, `pipeline/extractor.py`,
  `pipeline/matcher.py`, `real_scan.py`, `reporter.py`,
  `scripts/exporter_final.py`, `scripts/final_check.py`, `visualizer.py`).
  Ezeket a végleges pipeline kialakításakor kell konfigurációra cserélni.
- `LICENSE` üres: licencválasztás a szerző döntése.
- `v12_deep_model.pth` (~9,5 MB) a repóban: Git LFS vagy külön kiadás javasolt,
  származással és ellenőrzőösszeggel.
- `LIGO_Gold_Standard/` és `LIGO_VALIDATED_DATA/` nagy adatfájlokat tartalmaz;
  hosszú távon a repón kívül, dokumentált adatútvonallal kezelendők.
