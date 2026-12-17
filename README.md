# UAS Capstone SDAM: Daily Delhi Climate

Proyek ini memprediksi suhu rata-rata harian di Delhi (`meantemp` dalam °C) untuk **1 hari ke depan** dengan membandingkan metode deret waktu klasik (**SARIMAX**) dan Deep Learning (**RNN, LSTM, GRU**).

Seluruh pengerjaan utama berada di satu notebook: [`notebooks/UAS_SDAM_DailyClimate.ipynb`](notebooks/UAS_SDAM_DailyClimate.ipynb).

## Anggota Tim & Pembagian Bagian

| Bagian | Topik | Anggota | NIM |
|---|---|---|---|
| **A** | Preprocessing & Exploratory Data Analysis (EDA) | Stevanus | 38250029 |
| **B** | Pemodelan Klasik (ARIMA / SARIMAX) | Ahmad Faris Maulana | 38250024 |
| **C** | Deep Learning (RNN, LSTM, GRU) | Arron Lieganda | 38250020 |
| **D** | Komparasi & Kesiapan Produksi | Semua anggota | - |

---

## Hal Penting Sebelum Menjalankan

- **Dataset sudah tersedia** di dalam folder `data/raw/`, sehingga tidak perlu mengunduh data secara terpisah.
- **Output, model, dan grafik hasil eksekusi sebelumnya** sudah tersimpan di notebook, folder `models/`, dan folder `results/`, sehingga dapat langsung dibaca tanpa harus menjalankan ulang.
- Jika ingin menjalankan ulang dari awal, jalankan seluruh cell secara berurutan (**Run All**) karena bagian B, C, dan D bergantung pada hasil dari bagian sebelumnya.

---

## Cara Menjalankan Notebook

Anda dapat memilih salah satu dari dua cara berikut:

### Opsi 1: Menggunakan Google Colab (Paling Mudah, Tanpa Instalasi)

Cocok jika tidak ingin menginstal Python atau library di komputer.

1. Buka [Google Colab](https://colab.research.google.com/).
2. Pilih menu **File → Open notebook → GitHub**.
3. Masukkan URL repositori:
   `https://github.com/ImStevanus/Daily-Delhi-Climate-Forecast`
   lalu pilih file `notebooks/UAS_SDAM_DailyClimate.ipynb`.
4. Klik menu **Runtime → Run all**.
   > Notebook sudah otomatis mengunduh (*clone*) repositori ini ke Colab pada cell **Setup**, dan seluruh library yang dibutuhkan sudah tersedia di lingkungan Google Colab.

---

### Opsi 2: Menggunakan Komputer Lokal (Jupyter Notebook / VS Code)

**Prasyarat:** Python (disarankan versi **3.10 – 3.12** agar kompatibel dengan TensorFlow).

1. **Unduh repositori ini** ke komputer Anda (melalui `git clone` atau tombol **Code → Download ZIP** di GitHub, lalu ekstrak foldernya).
2. **Buka Terminal / Command Prompt** di dalam folder utama proyek (`UAS_SDAM_Daily_Climate`).
3. *(Opsional, disarankan)* Buat dan aktifkan *virtual environment* agar tidak bentrok dengan paket Python lain:
   - **Windows:**
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
4. **Instal semua library yang dibutuhkan** dengan menjalankan:
   ```bash
   pip install -r requirements.txt
   ```
5. **Buka dan jalankan notebook:**
   - **Melalui Jupyter Notebook:**
     1. Jalankan perintah `jupyter notebook` di terminal.
     2. Di browser yang terbuka, klik `notebooks/UAS_SDAM_DailyClimate.ipynb`.
     3. Klik menu **Kernel → Restart & Run All** (atau **Run → Run All Cells**).
   - **Melalui VS Code:**
     1. Buka folder proyek di VS Code.
     2. Buka file `notebooks/UAS_SDAM_DailyClimate.ipynb`.
     3. Pilih kernel Python yang sudah menginstal `requirements.txt` (tombol **Select Kernel** di kanan atas).
     4. Klik **Run All**.

> **Catatan:** Proses **Run All** akan menjalankan seluruh tahapan mulai dari preprocessing, pencarian parameter SARIMAX, hingga pelatihan dan tuning model RNN/LSTM/GRU, sehingga membutuhkan waktu beberapa menit tergantung spesifikasi komputer.

---

## Struktur Folder

| Folder / File | Keterangan |
|---|---|
| `notebooks/UAS_SDAM_DailyClimate.ipynb` | Notebook utama berisi seluruh analisis dan pemodelan (Bagian A–D). |
| `requirements.txt` | Daftar library Python yang digunakan (`numpy`, `pandas`, `matplotlib`, `statsmodels`, `scikit-learn`, `joblib`, `tensorflow`, `jupyter`). |
| `data/raw/` | Dataset asli (`DailyDelhiClimateTrain.csv` dan `DailyDelhiClimateTest.csv`). |
| `data/processed/` | Data hasil pembersihan, rekayasa fitur, scaler, dan *sliding window*. |
| `src/utils.py` | Fungsi bantu bersama untuk memuat data, menghitung metrik (MAE, RMSE, MAPE), dan menyimpan hasil. |
| `models/` | Model final yang telah dilatih (`SARIMAX.pkl`, `RNN.keras`, `LSTM.keras`, `GRU.keras`). |
| `results/` | Tabel metrik evaluasi, hasil prediksi, dan grafik perbandingan (`fig_*.png`, `tabel_komparasi.csv`). |
