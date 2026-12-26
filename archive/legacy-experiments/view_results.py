# -*- coding: utf-8 -*-
"""Audit-jegyzőkönyv és egy validált minta megjelenítése.

Az elérési utak nem egy konkrét számítógéphez kötöttek: parancssori
argumentummal vagy környezeti változóval adhatók meg. Alapértelmezésben a
repó gyökerében lévő jegyzőkönyvet és LIGO_VALIDATED_DATA mappát használjuk.
"""

import argparse
import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv",
        default=os.environ.get(
            "GGWB_CSV_PATH", PROJECT_ROOT / "hiteles_jegyzokonyv_22.csv"
        ),
        help="A jegyzőkönyv CSV-fájlja (vagy GGWB_CSV_PATH környezeti változó).",
    )
    parser.add_argument(
        "--data-dir",
        default=os.environ.get(
            "GGWB_DATA_DIR", PROJECT_ROOT / "LIGO_VALIDATED_DATA"
        ),
        help="A validált minták mappája (vagy GGWB_DATA_DIR környezeti változó).",
    )
    parser.add_argument(
        "--sample",
        default="Koi_Fish_0.npy",
        help="A megjelenítendő minta fájlneve az adatmappán belül.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    csv_path = Path(args.csv)
    sample_file = Path(args.data_dir) / args.sample

    if not csv_path.exists():
        print(f"\n[HIBA] A jegyzőkönyv nem található itt: {csv_path}")
        return 1

    df = pd.read_csv(csv_path)
    print("\n--- GGWB V12 AUDIT ÖSSZESÍTŐ ---")
    print(df.to_string(index=False))

    if not sample_file.exists():
        print(f"\n[HIBA] Nem található a minta fájl: {sample_file}")
        return 1

    data = np.load(sample_file)
    plt.figure(figsize=(12, 6))
    plt.plot(data, color="#00ffcc", alpha=0.7)
    plt.title("GGWB-Cartographer: Validált 'Koi_Fish' Jel-minta (Időtartomány)")
    plt.xlabel("Mintavétel (4096 Hz)")
    plt.ylabel("Relatív Amplitúdó")
    plt.grid(True, linestyle="--", alpha=0.5)
    print("\n[INFO] Grafikon generálása folyamatban...")
    plt.show()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
