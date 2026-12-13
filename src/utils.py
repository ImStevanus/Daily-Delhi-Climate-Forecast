"""Fungsi bersama untuk semua notebook (jangan diubah tanpa memberi tahu tim)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
SEED = 42


def load_clean():
    """Data bersih harian, index tanggal, kolom 'split' = train/val/test."""
    return pd.read_csv(PROCESSED / "clean.csv", parse_dates=["date"], index_col="date").asfreq("D")


def evaluate(y_true, y_pred):
    """MAE, RMSE, MAPE (%) pada skala asli (derajat C)."""
    y_true, y_pred = np.ravel(y_true).astype(float), np.ravel(y_pred).astype(float)
    err = y_true - y_pred
    return {"MAE": np.mean(np.abs(err)),
            "RMSE": np.sqrt(np.mean(err ** 2)),
            "MAPE": np.mean(np.abs(err / y_true)) * 100}


def save_result(model, y_true, y_pred, train_s, infer_s):
    """Simpan satu file per model agar tidak bentrok saat push."""
    RESULTS.mkdir(exist_ok=True)
    row = {"model": model, **evaluate(y_true, y_pred), "train_s": train_s, "infer_s": infer_s}
    pd.DataFrame([row]).to_csv(RESULTS / f"metrics_{model}.csv", index=False)
    return row


def save_predictions(model, dates, y_true, y_pred):
    """Prediksi test (derajat C) untuk plot komparasi."""
    RESULTS.mkdir(exist_ok=True)
    pd.DataFrame({"date": pd.to_datetime(dates), "actual": np.ravel(y_true), "pred": np.ravel(y_pred)}
                 ).to_csv(RESULTS / f"pred_{model}.csv", index=False)
