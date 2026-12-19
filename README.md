# 📩 SMS Spam Detector (NLP & Machine Learning Web App)

Aplikasi web klasifikasi pesan SMS otomatis untuk mendeteksi apakah sebuah pesan termasuk kategori **SPAM** (promosi/penipuan) atau **HAM** (pesan normal/aman). Proyek ini dibangun menggunakan algoritma **Multinomial Naive Bayes** dengan ekstraksi fitur **TF-IDF**, serta diintegrasikan ke antarmuka web berbasis **Python Flask** dan **Bootstrap 5**.

## ✨ Fitur Utama
- **Deteksi Real-Time:** Mengklasifikasikan pesan SMS secara instan menjadi kategori `SPAM` atau `HAM` lengkap dengan persentase tingkat keyakinan (*confidence score*).
- **Load Examples:** Tombol uji cepat untuk mengisi contoh kalimat pesan SPAM maupun HAM secara otomatis.
- **Responsive UI:** Antarmuka bersih dan responsif menggunakan Bootstrap 5.

## 📊 Performa Model Machine Learning
- **Dataset:** SMS Spam Collection (UCI Machine Learning Repository — 5.169 data bersih setelah deduplikasi).
- **Metode Preprocessing:** Case folding, penanganan emotikon, pembersihan karakter non-alfanumerik, dan *stopword removal*.
- **Ekstraksi Fitur:** TF-IDF Vectorizer (`max_features=3000`).
- **Algoritma:** Multinomial Naive Bayes (`MultinomialNB`).
- **Akurasi Evaluasi:** **97,39%**.

## 📁 Struktur Proyek
```text
├── app.py                     # Backend utama aplikasi web Python Flask
├── spam_model.joblib          # Model klasifikasi Multinomial Naive Bayes terlatih
├── tfidf_vectorizer.joblib    # Model TF-IDF Vectorizer terlatih
├── projek_uas_pbo.ipynb       # Notebook eksplorasi data, preprocessing, & training (Google Colab)
├── SMSSpamCollection.csv      # Dataset SMS Spam Collection
├── requirements.txt           # Daftar dependensi library Python
├── README.md                  # Dokumentasi proyek
└── templates/
    └── index.html             # Halaman antarmuka pengguna (Bootstrap 5)
```

## 🚀 Cara Menjalankan Secara Lokal
1. Pastikan Python sudah terinstal di komputer Anda.
2. Buka terminal di dalam folder proyek ini, lalu instal semua library yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan server Flask:
   ```bash
   python app.py
   ```
4. Buka browser dan akses alamat **`http://127.0.0.1:5000`**.
