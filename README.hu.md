# GGWB-Cartographer

**Kísérleti kutatási rendszer — nem kész, nem véglegesen bizonyított rendszer.**

A GGWB-Cartographer gravitációs hullám detektorok zajhibáit (glitch) osztályozza detektoronként és futamonként, alpopuláció-diagnosztikával. Nyilvános címkékből és nyilvános adatforrásokból épül. Hosszú távú célja átlátható, reprodukálható zajtérkép, amely később korrelált ismeretlen jelek keresését támogathatja. Jelenleg **nem** végez sztochasztikus háttérkeresést (SGWB), és **nincs élő LIGO-kapcsolódása**.

English: [README.md](README.md) · Állás és bizonyítékok: [docs/STATUS.md](docs/STATUS.md) · Reprodukálhatóság: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md)

## Őszinte állás (2026-12-25)

| Mutató | Eredmény | Kapu | Állapot |
|---|---:|---:|---|
| Aktív pipás sor | 41/63 | — | kísérleti |
| Fő típus | 19/23 (8 bizonyított, 11 kísérleti) | — | részleges |
| Aktív alpopuláció | 22/40 (mind kísérleti, bizonyított 0) | — | részleges |
| Ismert felismerés (adaptív helyi anyag) | 83,1% | 90% | kapu nem teljesül |
| Ismeretlen-elutasítás (adaptív helyi anyag) | 63,0% | 95% | kapu nem teljesül |
| Magas bizalmú elfogadott ismeretlen | 16,2% | legfeljebb 2% | kapu nem teljesül |

További 8 sor „lezárt, kevés anyag” jelölésű, ezek **nem** pipák. A nevező definíciós változása nem modelljavulás. Szint csak friss, érintetlen mintán, minden maggal teljesített kapu után adható; az adaptív számok fejlesztési diagnosztikák, nem végső bizonyítékok.

## Mi van ebben a repóban

- `ggwb/core_functions.py` — jelfeldolgozó mag: fáziseltolás-mentes Butterworth sáváteresztő szűrés, spektrális fehérítés (Welch PSD), H1/L1 keresztkorreláció.
- `tests/test_core_functions.py` — egységtesztek szintetikus jeleken (detektoradat nem kell hozzá).
- `docs/STATUS.md` — mért állás, bizonyítékszintek, kifejezett nem-állítások.
- `docs/REPRODUCIBILITY.md` — futtatás, adatpolitika, mérési protokoll.

Tanítóadat **nincs** ebben a repóban. A nyilvános forrásadatok az eredeti licencük és feltételeik alatt maradnak (pl. Gravity Spy / Zooniverse, GWOSC).

## Gyors indítás

```bash
python -m pip install -r requirements.txt
python -m pytest tests/ -q
```

## Módszer röviden

1. Detektor- és futamspecifikus osztályozás fő típusokra és alpopulációkra.
2. Csak biztos címkére tanítunk; a szakértői gyűjteménycímkét is ellenőrizzük, gépi pszeudocímke soha nem bizonyított címke.
3. Minden sor bizonyítékszintet kap: bizonyított (friss érintetlen minta, minden mag kapun), kísérleti, kevés anyag, vagy bukó.
4. Az ismeretlen-elutasítást külön mérjük az ismert felismeréstől, a magas bizalmú tévedéssel együtt.
5. Technoszignatúra-sablonok százalékkal és bizonytalansággal szerepelnek; idegen eredetet nem állítunk.

## Ismert korlátok

- Az ismeretlen-elutasítás (63,0%) messze van a 95%-os kaputól; a modell zárt halmazra tanult, ezért a hasonló ismeretlen jeleket gyakran magabiztosan ismert osztályba sorolja.
- Ritka alpopulációknál nincs elég biztos anyag érintetlen bizonyításhoz.
- A nyilvánosan elérhető segédcsatorna-adat (O3/O4 részhalmaz) időben nem találkozik a régebbi helyi címkézett anyaggal, ezért még nem építhető be.
- A privát webes felület Frame/Q kezelése közelítő, valódi mintán nem igazolt.

## Szerző

Kerepeczki Zsolt. Gravity Spy önkéntes közreműködő (Zooniverse-név: `soltere11`, kb. 47 000 besorolás, 3. szint). Hivatalos új glitchosztály-felfedezést vagy társszerzőséget nem állítunk.
