# Panduan Sinkronisasi Tim

## Struktur folder
| Folder | Isi | Siapa yang mengubah |
|---|---|---|
| `data/raw/` | CSV asli dari Kaggle | Tidak ada |
| `data/processed/` | Output bagian A | Stevanus saja |
| `results/` | Metrik dan prediksi test | Faris, Arron |
| `models/` | Model final | Faris, Arron |
| `src/utils.py` | Fungsi bersama | Disepakati bersama |

## File processed (hanya dibaca oleh B dan C)
| File | Isi |
|---|---|
| `clean.csv` | `date`, data bersih, `*_smooth`, `doy_sin`, `doy_cos`, `split` |
| `features.csv` | Lag dan rolling features |
| `windows.npz` | `X_`, `y_`, `dates_` untuk `train`, `val`, `test`; X dan y sudah diskalakan |
| `scalers.pkl` | `{"x": ..., "y": ...}` |
| `metadata.json` | Fitur, window, batas split, alpha smoothing |

- Run All menulis ulang folder ini. Sebelum commit, B dan C jalankan `git checkout -- data/processed`.
- Kalau bagian A berubah, Stevanus push dan memberi tahu tim; B dan C melatih ulang.

## Aturan eksperimen
- Split: train 2013–2015, validasi 2016, test 1 Jan – 24 Apr 2017.
- Model dilatih pada **train**, di-tuning pada **validasi**, dan test hanya untuk evaluasi akhir.
- Prediksi 1 hari ke depan; metrik terhadap `meantemp` asli (°C).
- `SEED = 42`, window 30.
- Waktu dalam detik (`time.perf_counter()`); `infer_s` = prediksi seluruh test. Ukur di mesin yang sama (misalnya Colab CPU) agar adil.

## Nama file export
Nama model: `SARIMAX`, `RNN`, `LSTM`, `GRU` (hanya versi terbaik).

| Output | Cara menyimpan |
|---|---|
| `results/metrics_<MODEL>.csv` | `save_result(model, y_true, y_pred, train_s, infer_s)` |
| `results/pred_<MODEL>.csv` | `save_predictions(model, dates, y_true, y_pred)` |
| `models/SARIMAX.pkl` | `model.save(ROOT / "models" / "SARIMAX.pkl")` |
| `models/LSTM.keras` (juga RNN, GRU) | `model.save(ROOT / "models" / "LSTM.keras")` |

`y_true` dan `y_pred` harus dalam °C (sudah di-inverse scaling). Tanggal test untuk C: `w["dates_test"]`.

## Git
1. `git pull`
2. Kerjakan bagian sendiri, **bergantian** karena notebooknya satu.
3. Restart & Run All, pastikan tanpa error.
4. `git add`, `git commit -m "B: tuning SARIMAX"`, `git push`, lalu kabari tim.
