# Training spectrograms — where they are

**Experimental research system — not a finished or validated production system.**

The spectrograms used for training are too large for a Git repository
(31,868 PNG files, 5,567,285,479 bytes extracted), so the compressed,
class-organised archive is stored outside Git and linked here verifiably:

- **Compressed archive (author's copy, anyone-with-link, read-only):**
  [TrainingSet.zip on Google Drive](https://drive.google.com/file/d/1gOWrnSPezHlsMkSaRjKQ4ZY_E4WmIUv7/view?usp=drivesdk) — 5,503,833,067 bytes.
- **Canonical public source:** Coughlin, S. (2018), *Updated Gravity Spy
  Data Set*, version v1.1.0, Zenodo.
  DOI: [10.5281/zenodo.1476551](https://doi.org/10.5281/zenodo.1476551)
  (record: https://zenodo.org/records/1476551).
  The Zenodo record lists `trainingsetv1d1.tar.gz` (5.5 GB,
  md5 `cec9ea7b92b4dafafde460fb317c8f07`),
  `trainingsetv1d1.h5` (3.1 GB) and `trainingset_v1d1_metadata.csv`.
  Licence: Creative Commons Attribution 4.0 International (CC BY 4.0);
  attribution to the Gravity Spy project / dataset author is required.
- **Verification manifest in this repository:**
  [`data/spectrogram-manifest.csv`](data/spectrogram-manifest.csv) lists
  every spectrogram used locally (class, filename, byte size, SHA-256),
  and [`data/spectrogram-summary.json`](data/spectrogram-summary.json)
  summarises the counts. Anyone can re-hash the extracted PNGs and check
  them against the manifest.

## Contents

22 classes, 31,868 spectrograms (four time windows — 0.5 / 1.0 / 2.0 / 4.0 s —
per event), organised by class folder:

| Class | Spectrograms |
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

## Honest notes

- The local working copy was extracted from this archive; empty duplicate
  images were quarantined during training and are not counted as proof.
- GPS time / observing run cannot be read from the PNG filenames alone;
  use the Zenodo metadata CSV for event metadata.
- Virgo is not present in this training set.
- These data train an **experimental** classifier: 41/63 active classes
  passing, known-class recognition 83.1%, unknown-signal rejection 63.0%
  (gate 95%, not met). No finished-system, SGWB-search or live-LIGO claim
  is made. See [docs/STATUS.md](docs/STATUS.md).
