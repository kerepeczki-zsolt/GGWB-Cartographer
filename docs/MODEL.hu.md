# Tanított modellek és tanítási folyamat

**Kísérleti kutatórendszer — nem kész, nem végleges, nem hivatalos
LIGO-termék.** Őszinte állás: 41/63 aktív osztály pipa (fő típus 19/23:
8 bizonyított, 11 kísérleti; alpopuláció 22/40, mind kísérleti), ismert
felismerés 83,1%, ismeretlen-elutasítás 63,0% (kapu 95% — nem teljesül),
magas bizalmú tévedés 16,2% (kapu legfeljebb 2% — nem teljesül).

## Modellek a `models/` mappában

A fő modellek: O3 közös, O3a, O3b, O4 (v8), O4-v9 és a másodlagos modell.
A súlyok base64 szövegként vannak fent (`models/*.pt.b64`), mert a
feltöltési út csak UTF-8 szöveget fogad. Visszaállítás és ellenőrzés:

```bash
python models/restore_models.py
```

A szkript minden fájlt SHA-256 ellenőrző összeggel vet össze a
`models/manifest.json` jegyzékkel, és csak egyezéskor írja ki az eredeti
`.pt` fájlt, bájtra pontosan. A `.pt` betöltése PyTorch-csal kódot
futtathat; csak megbízható forrásból származó súlyt tölts be, lehetőleg
`weights_only=True` beállítással, ahol a formátum engedi.

## Tanítási folyamat a `training/` mappában

Szakaszonként (`o3-v5`, `o4-v8`, `o4-v9`, `o4-masodlagos`):
adathalmaz-építő, letöltő szkriptek, előre rögzített protokoll,
szivárgás-ellenőrzés, tanító/kiértékelő kód, tanítási napló és
teszteredmények.

A nagy spektrogram-archívum nincs a repóban; igazolhatóan linkelve van a
[../DATA.hu.md](../DATA.hu.md) fájlban, SHA-256 jegyzékkel.

## Mi hiányzik még

- A helyi magyar/angol webes felület (nincs kész; Frame-olvasás nem
  igazolt, Q-nézet közelítő).
- Élő LIGO-kapcsolódás és sztochasztikus háttérkeresés: nincs.
- Az ismeretlen-elutasítás messze van a kaputól (63,0% a 95% helyett).
