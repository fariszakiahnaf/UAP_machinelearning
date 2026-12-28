# EduAsk AI — Klasifikasi Tingkat Kualitas Pertanyaan Pemrograman bagi Pelajar Menggunakan Perbandingan Bi-LSTM dan DistilBERT Berbasis LIME

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C.svg)](https://pytorch.org/)
[![Hugging Face Transformers](https://img.shields.io/badge/Transformers-DistilBERT-FFD21E.svg)](https://huggingface.co/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web%20AI-FF4B4B.svg)](https://streamlit.io/)
[![XAI: LIME](https://img.shields.io/badge/XAI-LIME-10B981.svg)](https://github.com/marcotcr/lime)

> **Ujian Akhir Praktikum (UAP) Pembelajaran Mesin — Laboratorium Informatika, Universitas Muhammadiyah Malang (UMM)**  
> **Tema:** Education

---

## 1. Project Description

### Latar Belakang
Dalam pembelajaran pemrograman, kemampuan merumuskan pertanyaan teknis yang jelas, spesifik, dan dapat direproduksi (*Minimal, Complete, and Verifiable Example* / MCVE) merupakan keterampilan krusial bagi pelajar. Pada forum tanya-jawab pemrograman seperti Stack Overflow, banyak pertanyaan pelajar yang ditutup (*closed*) atau harus disunting berulang kali karena judul terlalu umum, tidak menyertakan potongan kode, tidak melampirkan pesan *error/traceback*, atau menggunakan frasa non-teknis.

### Tujuan Pengembangan
Proyek **EduAsk AI** ini dikembangkan untuk:
1. Mengklasifikasikan tingkat kualitas pertanyaan pemrograman pelajar ke dalam 3 kategori kualitas secara otomatis:
   - **`HQ` (High Quality):** Pertanyaan berkualitas tinggi, jelas, dan siap dijawab.
   - **`LQ_EDIT` (Low Quality — Needs Edit):** Pertanyaan berkualitas rendah yang membutuhkan perbaikan struktur/kejelasan.
   - **`LQ_CLOSE` (Low Quality — Likely Closed):** Pertanyaan berkualitas sangat rendah yang berisiko tinggi ditutup.
2. Membandingkan dua arsitektur Deep Learning yang berbeda secara objektif pada 15.000 data uji: **Bi-LSTM + Masked Self-Attention** (berbasis rekuren dari nol) dan **Fine-Tuned DistilBERT** (berbasis *pretrained Transformer*).
3. Menyediakan transparansi prediksi menggunakan **Explainable AI (LIME)** yang menyoroti kata kunci pendukung maupun pelemah kualitas pertanyaan secara langsung, dipadukan dengan **Educational Question Quality Coach (Rubrik MCVE)** agar pelajar tahu persis cara memperbaiki pertanyaannya.

### Sumber Dataset
- **Nama Dataset:** 60k Stack Overflow Questions with Quality Rating
- **Sumber Resmi (Kaggle):** [kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate)
- **Kaggle Slug:** `imoore/60k-stack-overflow-questions-with-quality-rate`
- **Jumlah Data:** **60.000 baris** (`train.csv`: 45.000 baris + `valid.csv`: 15.000 baris) — **langsung memenuhi syarat minimal 50.000 data teks tanpa augmentasi (0% augmentasi)** dengan distribusi kelas seimbang sempurna (**20.000 `HQ`**, **20.000 `LQ_EDIT`**, **20.000 `LQ_CLOSE`**).
- **Pembagian Data Bebas Kebocoran (*Zero Data Leakage*):**
  - **Train Set:** 40.500 baris (90% stratified dari `train.csv`)
  - **Validation Set:** 4.500 baris (10% stratified dari `train.csv`) — digunakan khusus untuk *early stopping* & pemilihan checkpoint terbaik.
  - **Official Hold-Out Test Set:** 15.000 baris (`valid.csv`) — dijaga sepenuhnya terpisah untuk evaluasi akhir.

### Temuan Kritis EDA & Unified Preprocessing (Anti-Leakage Audit)
Audit eksplorasi menemukan anomali penting pada dataset mentah Kaggle: **`100.0%`** baris `HQ` dan **`100.0%`** baris `LQ_CLOSE` tersimpan dalam bentuk **HTML ter-render** (`<p>`, `<pre><code>`), sedangkan **`LQ_EDIT`** hanya **`8.05%`** (sebagian besar masih berupa **Markdown mentah**). Jika tidak dibersihkan secara simetris, model akan mengalami *data leakage* (cukup mendeteksi tag `<p>`) dan gagal memprediksi teks polos pelajar di aplikasi web.

Kami menerapkan pipeline **Unified HTML + Markdown Normalization** (`src/preprocessing.py`) yang identik antara training di Colab dan inferensi live di Streamlit:
- Normalisasi simetris tautan & gambar (`urltoken`, `imagetoken`) untuk HTML maupun Markdown.
- Penghapusan tag markup HTML standar Stack Overflow **sebelum** `html.unescape()` sehingga sintaks *generics* kode (seperti `std::vector<int>`) tetap utuh.
- Pembersihan sintaks Markdown (` ``` `, `` ` ``, header, quote) dan normalisasi kolom `Tags` (`<python><pandas>` → `python pandas`).
- Menurunkan persentase tag HTML dari `100% / 8.05% / 100%` menjadi `4.75% / 0.18% / 4.32%` (sisa ~4% murni potongan kode soal bertopik HTML/CSS).

![Distribusi Kelas 60k](artifacts/figures/01_eda_class_distribution.png)
![Audit Anti-Leakage HTML vs Markdown](artifacts/figures/02_eda_html_leakage_audit.png)
![Panjang Teks dan Top 15 Tags](artifacts/figures/03_eda_text_length_and_tags.png)

---

## 2. Installation Steps

### Prasyarat
- Python **3.10 atau lebih baru**
- **PDM (Python Dependency Manager)** atau `pip`

### Opsi A — Instalasi Menggunakan PDM (Sesuai Modul Praktikum)
```bash
# 1. Clone repository
git clone https://github.com/fariszakiahnaf/UAP_machinelearning.git
cd UAP_machinelearning

# 2. Install seluruh dependensi menggunakan PDM
pdm install

# 3. Jalankan aplikasi Web Streamlit
pdm run streamlit run app.py
```

### Opsi B — Instalasi Menggunakan `pip` & Virtual Environment
```bash
# 1. Buat dan aktifkan virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

# 2. Install dependensi
pip install -r requirements.txt

# 3. Jalankan aplikasi Web Streamlit
streamlit run app.py
```

### Mengaktifkan Model Live DistilBERT (Lokal & Cloud)
Model **Bi-LSTM + Attention** (`20.67 MB`) sudah disertakan langsung di `artifacts/bilstm_model/` dan aktif seketika. Untuk model **DistilBERT** (`128.40 MB`, melebihi batas 100 MB file tunggal GitHub):
- **Mode Lokal:** Letakkan file `uap_distilbert_model.zip` di folder root proyek (aplikasi akan mengekstrak otomatis ke `artifacts/distilbert_model/`).
- **Mode Streamlit Community Cloud:** Unggah folder `artifacts/distilbert_model/` ke Hugging Face Hub (via Bagian 10 pada [notebooks/01_training_bilstm_distilbert_lime.ipynb](notebooks/01_training_bilstm_distilbert_lime.ipynb)), lalu tambahkan satu baris pada menu **App Settings → Secrets**:
  ```toml
  DISTILBERT_MODEL_SOURCE = "username-anda/distilbert-so-question-quality"
  ```

---

## 3. Model Description

### Model 1 — Bi-LSTM + Masked Self-Attention & Global Max Pooling (PyTorch)
- **Representasi Input:** Vocabulary `35.000` token (dibangun *strictly* dari Train Set agar bebas kebocoran data) dengan tokenizer khusus pemrograman (mempertahankan token seperti `c++`, `c#`, `node.js`, `utf-8`) dan `MAX_LEN = 256`.
- **Arsitektur (`src/bilstm_model.py`):**
  1. `Embedding(35000, 128, padding_idx=0)` → `SpatialDropout1D(0.25)`
  2. `2-Layer Packed Bidirectional LSTM(hidden=128 × 2 = 256, dropout=0.30)` menggunakan `pack_padded_sequence` agar token `<PAD>` tidak merusak state rekuren.
  3. **Dual Sequence Pooling:** Penggabungan **Masked Additive Self-Attention Pooling** (256-d) + **Masked Global Max Pooling** (256-d) → `512`-dimensi.
  4. `LayerNorm(512)` → `Dropout(0.40)` → `Linear(512, 128)` → `GELU` → `Dropout(0.30)` → `Linear(128, 3)`.
- **Optimasi & Peningkatan Akurasi:** `AdamW` (`lr=2e-3`, `weight_decay=1e-2`), `OneCycleLR`, `CrossEntropyLoss(label_smoothing=0.05)`, *Gradient Clipping* (`1.0`), *Early Stopping* (checkpoint terbaik pada Epoch 7).
- **Kompleksitas:** `5,239,556` parameter | `20.67 MB` | Latensi CPU: **`17.79 ms/pertanyaan`**.

### Model 2 — Fine-Tuned DistilBERT (`distilbert-base-uncased`)
- **Arsitektur Pretrained Transformer:** 6 layer Transformer Encoder hasil *knowledge distillation* dari BERT-base, 12 *attention heads*, dimensi tersembunyi `768`, tokenisasi subword **WordPiece** (`MAX_LEN = 256`).
- **Optimasi Fine-Tuning:** *Dynamic Batch Padding*, `AdamW` (`lr=2e-5`, *weight decay exclusion* pada `bias` & `LayerNorm`), *Cosine Warmup Schedule (10%)*, `Label Smoothing (0.05)`, *FP16 Mixed Precision* (T4 GPU), 4 epoch (checkpoint terbaik pada Epoch 3).
- **Penyimpanan Efisien:** Format `safetensors` FP16 (`128.40 MB`, 50% lebih ringan dibanding FP32 tanpa penurunan akurasi pasca-reload ke FP32).
- **Kompleksitas:** `66,955,779` parameter | `128.40 MB` | Latensi CPU: **`212.00 ms/pertanyaan`**.

### Explainable AI (XAI) — LIME (`LimeTextExplainer`)
LIME (*Local Interpretable Model-agnostic Explanations*) digunakan untuk menjelaskan prediksi kedua model secara transparan dengan melakukan perturbasi acak pada teks pertanyaan, mengukur sensitivitas probabilitas kelas, lalu menghitung bobot linear lokal setiap kata:
- **Bobot Positif (+ / Hijau):** kata kunci yang mendorong model memilih kelas prediksi tersebut.
- **Bobot Negatif (- / Merah):** kata kunci yang melemahkan prediksi tersebut.

---

## 4. Results and Analysis

### Tabel Perbandingan Performa pada Official Hold-Out Test Set (15.000 Pertanyaan)

| Metrik Evaluasi | Bi-LSTM + Attention | DistilBERT (Fine-Tuned) | Selisih (DistilBERT − Bi-LSTM) |
| :--- | :---: | :---: | :---: |
| **Accuracy** | 71.54% | **75.34%** | **+3.80%** |
| **Macro F1-Score** | 71.78% | **75.23%** | **+3.45%** |
| **Weighted F1-Score** | 71.78% | **75.23%** | **+3.45%** |
| **Macro Precision** | 72.53% | **76.02%** | **+3.49%** |
| **Macro Recall** | 71.54% | **75.34%** | **+3.80%** |
| **ROC-AUC (OvR Macro)** | 88.09% | **90.45%** | **+2.36%** |
| **F1-Score — `HQ`** | 83.56% (AUC 95.49%) | **87.51%** (AUC **96.68%**) | **+3.95%** |
| **F1-Score — `LQ_EDIT`** | 65.96% (AUC 85.39%) | **68.29%** (AUC **88.34%**) | **+2.33%** |
| **F1-Score — `LQ_CLOSE`** | 65.83% (AUC 83.40%) | **69.90%** (AUC **86.32%**) | **+4.07%** |
| **Jumlah Parameter** | **5,239,556 (5.24M)** | 66,955,779 (66.96M) | 12.8× lebih besar |
| **Ukuran Model di Disk** | **20.67 MB** | 128.40 MB | 6.2× lebih besar |
| **Waktu Training (T4 GPU)** | **5.7 menit** (340.8 s) | 16.8 menit (1008.8 s) | 3.0× lebih lama |
| **Latensi Inferensi CPU** | **17.79 ms** | 212.00 ms | **Bi-LSTM 11.9× lebih cepat** |

### Uji Signifikansi Statistik (McNemar's Test)
- **Tingkat Kesepakatan Prediksi:** `78.31%` pada 15.000 data uji.
- **Keduanya Benar:** `9.519` | **Hanya DistilBERT Benar:** `1.782` | **Hanya Bi-LSTM Benar:** `1.212` | **Keduanya Salah:** `2.487`.
- **Statistik McNemar:** $\chi^2 = 108.14$, **$p < 0.001$** → keunggulan DistilBERT atas Bi-LSTM **sangat signifikan secara statistik** ($\alpha = 0.05$).

### Grafik Evaluasi & XAI LIME

![Kurva Training dan Validation](artifacts/figures/04_training_curves_comparison.png)
![Confusion Matrix Perbandingan](artifacts/figures/05_confusion_matrices_comparison.png)
![Kurva ROC-AUC Multi-Kelas](artifacts/figures/06_roc_curves_comparison.png)
![Ringkasan Benchmark Model](artifacts/figures/07_model_benchmark_comparison.png)
![Perbandingan XAI LIME Bi-LSTM vs DistilBERT](artifacts/figures/08_lime_bilstm_vs_distilbert.png)

### Analisis Mendalam
1. **Mengapa DistilBERT Unggul Signifikan?** Pretrained Transformer memahami semantik kontekstual dan istilah pemrograman langka melalui tokenisasi subword WordPiece. Pada analisis LIME kasus *disagreement* (mis. pertanyaan *React Native Fetch* ID `34570193` dan *Ruby Safe Navigation Operator* ID `34583168`), Bi-LSTM keliru karena terbatas pada vocabulary lokal dan sinyal leksikal dangkal (`urltoken`, `me`), sedangkan DistilBERT tepat memprediksi **`HQ`** (`96.8%` dan `87.9%`) dengan fokus pada istilah teknis (`React`, `Native`, `throws`, `introduces`, `nil`, `Ruby`).
2. **Analisis Confusion Matrix:** Kedua model sangat kuat memisahkan pertanyaan **Berkualitas Tinggi (`HQ`)** (DistilBERT Recall **88.32%**, F1 **87.51%**, AUC **96.68%**). Kesalahan terbesar terjadi antara **`LQ_EDIT` vs `LQ_CLOSE`** (~32% `LQ_EDIT` terprediksi `LQ_CLOSE`) karena keduanya sama-sama pertanyaan berkualitas rendah yang perbedaan akhirnya kerap dipengaruhi keputusan komunitas/moderator setelah posting.
3. **Insight Edukasi dari LIME:** Bahkan pada pertanyaan `HQ` (*Pandas `read_html`*), LIME secara konsisten memberi bobot **positif** pada istilah teknis spesifik (`Pandas`, `read_html`, `ImportError`, `_HAS_HTML5LIB`) dan bobot **negatif** pada kata memohon non-teknis (`please`, `help`).
4. **Trade-off Produksi:** Bi-LSTM unggul **11.9× lebih cepat di CPU** (`17.79 ms`) dan **6.2× lebih ringan** (`20.67 MB`), cocok untuk sistem *real-time* bersumber daya terbatas, sedangkan DistilBERT ideal ketika akurasi tertinggi menjadi prioritas.

---

## 5. Live Demo Link

- **Live Demo (Streamlit Community Cloud):** *(Tempel tautan deployment Anda di sini setelah publish, contoh: `[https://eduask-ai-so-quality.streamlit.app](https://uapmachinelearning-faris.streamlit.app/)`)*
- **Notebook Eksperimen Lengkap (Google Colab T4 GPU):** [notebooks/01_training_bilstm_distilbert_lime.ipynb](notebooks/01_training_bilstm_distilbert_lime.ipynb)

### Struktur Proyek
```text
├── app.py                                           # Aplikasi Web Streamlit utama (5 halaman interaktif)
├── pyproject.toml                                   # Manajemen dependensi PDM
├── requirements.txt                                 # Dependensi deployment Streamlit Community Cloud
├── assets/
│   └── lms_banner_art.jpg                           # Ilustrasi 2D flat-design edukasi LMS (Education Teal & Amber)
├── .streamlit/
│   ├── config.toml                                  # Tema kustom aplikasi web
│   └── secrets.toml.example                         # Contoh konfigurasi Hugging Face Hub Repo
├── notebooks/
│   └── 01_training_bilstm_distilbert_lime.ipynb     # Notebook training lengkap (EDA, Bi-LSTM, DistilBERT, LIME)
├── src/
│   ├── preprocessing.py                             # Unified HTML + Markdown normalizer (Anti-Leakage)
│   ├── bilstm_model.py                              # Arsitektur PyTorch Bi-LSTM + Masked Self-Attention
│   ├── inference.py                                 # Engine inferensi Bi-LSTM & DistilBERT (Lokal/HF Hub)
│   ├── xai_lime.py                                  # Wrapper LIME, HTML token highlighter & ringkasan edukatif
│   ├── coaching.py                                  # Rubrik MCVE Educational Question Quality Coach
│   ├── translator.py                                # Penerjemah otomatis ID -> EN pelindung blok kode
│   └── ui_styles.py                                 # Preset contoh pertanyaan & konfigurasi metadata
├── frontend/
│   ├── src/                                         # Antarmuka interaktif React + Tailwind + Three.js
│   └── dist/                                        # Bundel produksi terkompilasi untuk Streamlit Cloud
└── artifacts/
    ├── bilstm_model/                                # Bobot Bi-LSTM terbaik (20.67 MB), vocab & config
    ├── metrics/                                     # Seluruh metrik JSON, history, LIME & error analysis
    └── figures/                                     # 8 grafik evaluasi 300 DPI siap laporan
```
