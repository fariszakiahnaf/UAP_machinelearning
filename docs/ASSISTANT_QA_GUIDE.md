# Panduan Presentasi & Tanya-Jawab Asisten (UAP Pembelajaran Mesin)

Dokumen ini merangkum seluruh angka kunci, alasan teknis desain, dan jawaban atas pertanyaan kritis yang sering ditanyakan asisten praktikum (bobot **20% Penjelasan Hasil Analisis Model** + **20% Menjawab Pertanyaan Asisten**).

---

## 1. Angka Kunci yang Wajib Dikuasai
- **Dataset:** 60k Stack Overflow Questions with Quality Rating (`imoore/60k-stack-overflow-questions-with-quality-rate`) — **60.000 baris** (`45.000 train.csv` + `15.000 valid.csv`), **0% augmentasi** (langsung lolos minimal 50.000 data teks).
- **Split:** `40.500` Train | `4.500` Validation (untuk early stopping & checkpoint) | `15.000` Test (`valid.csv`, tidak tersentuh selama training).
- **Kelas Seimbang 1:1:1:** `20.000 HQ` | `20.000 LQ_EDIT` | `20.000 LQ_CLOSE`.
- **Audit Anti-Leakage HTML:**
  - Sebelum cleaning: `HQ` **100.0%**, `LQ_CLOSE` **100.0%**, `LQ_EDIT` **8.05%** mengandung tag HTML mentah.
  - Sesudah Unified HTML+Markdown Cleaning: `HQ` **4.32%**, `LQ_CLOSE` **4.75%**, `LQ_EDIT` **0.18%** (sisa ~4% adalah contoh kode soal pemrograman HTML/CSS).
- **Hasil Evaluasi Test Set (15.000 data):**
  - **Bi-LSTM + Attention:** Accuracy **71.54%**, Macro-F1 **71.78%**, ROC-AUC **88.09%**, `5,24M` params, `20.67 MB`, CPU latency **17.79 ms**.
  - **DistilBERT (Fine-Tuned):** Accuracy **75.34%**, Macro-F1 **75.23%**, ROC-AUC **90.45%**, `66,96M` params, `128.40 MB`, CPU latency **212.00 ms**.
  - **McNemar's Test:** $\chi^2 = 108.14, p < 0.001$ (keunggulan DistilBERT +3.80% Accuracy / +3.45% Macro-F1 signifikan secara statistik!).

---

## 2. Daftar Pertanyaan Kritis Asisten & Cara Menjawabnya

### Q1: Kenapa kamu membandingkan Bi-LSTM dan DistilBERT?
- **Jawab:** Keduanya mewakili dua paradigma berbeda dalam Deep Learning NLP:
  1. **Bi-LSTM + Attention** mewakili keluarga *Recurrent Neural Network* yang dilatih dari nol pada dataset lokal: sangat ringan (`20.67 MB`) dan sangat cepat di CPU (`17.79 ms`), membaca urutan token dua arah (maju & mundur).
  2. **DistilBERT** mewakili keluarga *Pretrained Transformer* (*self-attention* paralel, hasil *knowledge distillation* dari BERT): memiliki pemahaman bahasa umum dan istilah pemrograman sejak awal lewat *pretraining* dan tokenisasi subword WordPiece, sehingga kita bisa mengevaluasi *trade-off* nyata antara **akurasi vs kecepatan/ukuran model**.

### Q2: Kenapa akurasinya ~75% dan bukan 95%+ seperti beberapa notebook di Kaggle?
- **Jawab:** Ini justru keunggulan ilmiah terbesar proyek kami! Pada dataset Kaggle mentah, 100% data `HQ` dan `LQ_CLOSE` berformat HTML (`<p>`), sedangkan `LQ_EDIT` mayoritas Markdown mentah (hanya 8.05% ber-HTML). Jika tag HTML tidak dibersihkan secara simetris, model akan curang (*shortcut learning / data leakage*) dengan hanya mendeteksi ada-tidaknya tag `<p>`. Akurasi offline-nya bisa menembus 90%+, tetapi **akan hancur total saat pelajar mengetik pertanyaan teks biasa di Web Streamlit**. Dengan Unified HTML+Markdown Cleaning kami, performa 75.34% (DistilBERT) dan ROC-AUC 90.45% adalah performa **jujur** tanpa kebocoran format.

### Q3: Lihat Confusion Matrix — kenapa `LQ_EDIT` paling banyak salah prediksi ke `LQ_CLOSE` (~32%)?
- **Jawab:** Karena baik `LQ_EDIT` maupun `LQ_CLOSE` secara alami adalah pertanyaan **berkualitas rendah** (kurang jelas, minim konteks, atau banyak typo). Batas apakah pertanyaan buruk tersebut diperbaiki komunitas (`LQ_EDIT`) atau langsung ditutup (`LQ_CLOSE`) sangat subjektif dan dipengaruhi perilaku moderator saat pertanyaan diposting. Sebaliknya, kemampuan memisahkan pertanyaan **berkualitas tinggi (`HQ`)** sangat baik: DistilBERT mencapai **Recall 88.32%**, **F1 87.51%**, dan **ROC-AUC 96.68%** untuk kelas `HQ`.

### Q4: Apa fungsi *Masked Self-Attention* dan `pack_padded_sequence` di Bi-LSTM kamu?
- **Jawab:**
  - `pack_padded_sequence` memastikan LSTM tidak memproses token padding `<PAD>` saat membaca mundur (*backward pass*), sehingga representasi akhir tidak tercemar angka nol padding.
  - **Masked Additive Self-Attention + Global Max Pooling** membuat Bi-LSTM tidak hanya bergantung pada hidden state terakhir, melainkan mampu menimbang kata paling informatif di mana pun posisinya dalam pertanyaan (judul, tag, maupun pesan error di body).

### Q5: Bagaimana cara kerja LIME (*Local Interpretable Model-agnostic Explanations*)?
- **Jawab:** LIME bersifat *model-agnostic* (bisa menjelaskan Bi-LSTM maupun DistilBERT dengan metode seragam):
  1. LIME membangkitkan ratusan sampel perturbasi dari pertanyaan asli dengan menghilangkan sebagian kata secara acak.
  2. Setiap teks hasil perturbasi diprediksi probabilitasnya oleh model.
  3. LIME memberi bobot kedekatan berdasarkan *cosine similarity* terhadap teks asli, lalu melatih model regresi linear lokal (*weighted ridge regression*).
  4. Koefisien linear tiap kata menjadi skor kontribusi: positif (+) mendorong prediksi, negatif (-) melemahkan prediksi.

### Q6: Apa bukti konkret dari LIME bahwa DistilBERT lebih paham konteks dibanding Bi-LSTM?
- **Jawab:** Tunjukkan langsung di tab **Galeri XAI LIME** pada sampel Test Set #5 (*React Native Fetch*, ID `34570193`) dan #6 (*Ruby Safe Navigation Operator*, ID `34583168`):
  - Pada soal *React Native Fetch*, Bi-LSTM salah memprediksi `LQ_EDIT` (59.5%) karena terdistraksi token generik (`urltoken`, `body`, `me`), sedangkan DistilBERT tepat memprediksi `HQ` (**96.8%**) dengan bobot tinggi pada istilah teknis (`React`, `Native`, `throws`, `post`).
  - Pada soal *Pandas `read_html`*, LIME bahkan menunjukkan bahwa kata teknis (`Pandas`, `read_html`, `ImportError`) menaikkan skor `HQ`, sementara kata memohon seperti `please` dan `help` justru memberi bobot negatif!

### Q7: Kenapa pakai Label Smoothing (`0.05`) dan Dynamic Batch Padding?
- **Jawab:**
  - **Label Smoothing (0.05):** mencegah model terlalu *overconfident* pada batas ambigu `LQ_EDIT` vs `LQ_CLOSE`, sehingga kalibrasi probabilitas dan generalisasi lebih baik.
  - **Dynamic Batch Padding:** pada DistilBERT, setiap batch hanya di-pad sepanjang kalimat terpanjang di batch tersebut (bukan selalu 256), mempercepat training ~35% di Colab T4 tanpa mengurangi akurasi.
