# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Jaya Jaya Institut — Student Retention Monitoring

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan yang memiliki
tantangan dalam mempertahankan siswa agar dapat menyelesaikan pendidikan
hingga lulus. Salah satu permasalahan yang perlu mendapatkan perhatian
adalah tingginya jumlah siswa yang mengalami dropout sebelum
menyelesaikan masa studinya.

Permasalahan dropout dapat berdampak pada keberhasilan akademik siswa
sekaligus keberlangsungan institusi. Oleh karena itu, diperlukan
analisis data untuk memahami karakteristik siswa, mengidentifikasi
faktor-faktor yang berkaitan dengan dropout, serta membangun sistem yang
dapat membantu institusi mendeteksi siswa dengan risiko dropout lebih
awal.

Pada proyek ini dilakukan analisis terhadap data performa siswa Jaya
Jaya Institut menggunakan pendekatan Data Science dan Machine Learning.
Hasil analisis disajikan melalui dashboard interaktif Looker Studio dan
prototype sistem prediksi risiko dropout.

### Permasalahan Bisnis

1.  **Tingginya tingkat dropout siswa.** Institusi perlu mengetahui
    distribusi status siswa, termasuk jumlah siswa yang berhasil lulus,
    mengalami dropout, maupun masih berstatus enrolled.
2.  **Belum teridentifikasinya faktor-faktor yang berkaitan dengan
    dropout.** Institusi perlu memahami keterkaitan kondisi finansial,
    performa akademik, karakteristik demografis, program studi, dan
    jalur pendaftaran dengan status akhir siswa.
3.  **Belum adanya sistem deteksi dini siswa berisiko dropout.**
    Institusi membutuhkan pendekatan berbasis data untuk
    mengidentifikasi siswa yang berpotensi mengalami dropout sehingga
    intervensi dapat dilakukan lebih awal.
4.  **Belum optimalnya pemantauan performa dan risiko siswa.**
    Dibutuhkan dashboard informatif agar pihak institusi dapat melakukan
    pemantauan dan menentukan strategi peningkatan retensi siswa.

### Cakupan Proyek

1.  **Data Understanding:** Memahami struktur dataset, karakteristik
    fitur, distribusi status siswa, serta pola yang berkaitan dengan
    dropout.
2.  **Exploratory Data Analysis (EDA):** Menganalisis faktor akademik,
    finansial, demografis, dan program studi.
3.  **Data Preparation:** Pembersihan data, pemilihan fitur, encoding,
    preprocessing, serta pemisahan data pelatihan dan pengujian.
4.  **Machine Learning Modeling:** Membangun dan membandingkan beberapa
    algoritma klasifikasi untuk memprediksi kemungkinan dropout.
5.  **Model Evaluation:** Mengevaluasi model menggunakan Precision,
    Recall, F1-Score, ROC-AUC, dan PR-AUC dengan memperhatikan
    ketidakseimbangan kelas.
6.  **Business Dashboard:** Membuat visualisasi interaktif Looker Studio
    untuk memantau kondisi siswa dan faktor-faktor yang berkaitan dengan
    dropout.
7.  **Prediction Prototype:** Mengembangkan prototype prediksi risiko
    dropout menggunakan model Machine Learning terpilih.

### Seleksi dan Pengujian Fitur

Seleksi kandidat fitur dilakukan dengan menggabungkan pertimbangan statistik dan kebutuhan deteksi dini. Untuk fitur numerik, perbedaan distribusi antara kelompok Dropout dan Graduate diuji menggunakan Mann–Whitney U. Untuk fitur kategorikal, hubungan dengan status akhir diuji menggunakan Chi-Square. P-value dari delapan kandidat fitur model dikoreksi dengan metode Holm pada tingkat signifikansi 0,05.

Ringkasan statistik numerik juga disajikan per status akhir, mencakup jumlah data, rata-rata, median, standar deviasi, nilai minimum, dan maksimum. Hasil pengujian statistik digunakan sebagai bukti asosiasi awal, bukan bukti sebab-akibat. Pemilihan akhir turut mempertimbangkan ketersediaan fitur paling lambat pada akhir semester pertama, sehingga fitur semester kedua tidak digunakan agar model dapat mendukung deteksi dini.

Ringkasan berikut memperlihatkan nilai rata-rata dan median empat fitur numerik yang digunakan dalam model. Notebook juga menampilkan jumlah data, standar deviasi, nilai minimum, dan maksimum untuk setiap fitur dan status.

| Fitur numerik | Dropout (mean) | Dropout (median) | Graduate (mean) | Graduate (median) |
|---|---:|---:|---:|---:|
| Age at enrollment | 26,07 | 23,00 | 21,78 | 19,00 |
| Admission grade | 124,96 | 123,60 | 128,79 | 127,40 |
| Curricular units 1st semester approved | 2,55 | 2,00 | 6,23 | 6,00 |
| Curricular units 1st semester grade | 7,26 | 10,93 | 12,64 | 13,00 |

Pengujian Mann–Whitney U menunjukkan perbedaan distribusi yang signifikan pada keempat fitur numerik setelah koreksi Holm (p-value terkoreksi < 0,05). Uji Chi-Square juga menunjukkan asosiasi yang signifikan untuk empat fitur kategorikal yang digunakan model, yaitu Course, Tuition_fees_up_to_date, Debtor, dan Scholarship_holder (p-value terkoreksi < 0,05). Detail statistik uji dan p-value ditampilkan pada tabel hasil pengujian fitur di notebook.

## Persiapan

### Sumber Data

Dataset yang digunakan adalah **Jaya Jaya Institut Students’
Performance** dari repositori dataset Dicoding.

- Dataset: [Jaya Jaya Institut Students’
  Performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

### Setup Environment

1. Aktifkan virtual environment dan pasang dependensi

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Jalankan prototype dari folder proyek:

```
streamlit run edu_app.py
```

## Business Dashboard

Dashboard **Student Retention Monitoring** dikembangkan menggunakan
Looker Studio untuk membantu Jaya Jaya Institut memantau distribusi
status siswa, mengidentifikasi faktor-faktor yang berkaitan dengan
dropout, serta melihat kelompok siswa yang membutuhkan perhatian lebih
lanjut.

[Dashboard Jaya Jaya Institut — Looker Studio](https://datastudio.google.com/reporting/343e3dcb-5db7-4aad-a46d-33ed28eafa9c)

### Komponen dan Insight Dashboard

#### 1. Ringkasan Status Siswa

| Indikator   | Jumlah |
|-------------|-------:|
| Total siswa |  4.424 |
| Graduate    |  2.209 |
| Dropout     |  1.421 |
| Enrolled    |    794 |

Sebanyak 49,9% siswa berstatus Graduate, 32,1% Dropout, dan 17,9% masih
Enrolled. Dropout perlu mendapatkan perhatian karena proporsinya
mencapai sekitar sepertiga dari keseluruhan siswa.

#### 2. Dropout Berdasarkan Kondisi Finansial

- Siswa dengan status pembayaran biaya kuliah belum lunas memiliki
  dropout rate **94,03%**.
- Siswa dengan pembayaran biaya kuliah yang sudah lunas memiliki dropout
  rate **30,66%**.
- Siswa yang memiliki tunggakan menunjukkan dropout rate **75,54%**.
- Siswa yang tidak memiliki tunggakan memiliki dropout rate **34,47%**.
- Siswa yang tidak menerima beasiswa memiliki dropout rate **48,37%**,
  sedangkan penerima beasiswa **13,83%**.

Hasil tersebut menunjukkan bahwa kondisi finansial merupakan salah satu
indikator penting yang berkaitan dengan risiko dropout.

#### 3. Dropout Berdasarkan Program Studi

| Program Studi                   | Dropout Rate |
|---------------------------------|-------------:|
| Biofuel Production Technologies |       88,89% |
| Informatics Engineering         |       86,79% |
| Equinculture                    |       65,00% |
| Management (evening attendance) |       63,55% |
| Basic Education                 |       59,86% |
| Agronomy                        |       49,71% |
| Management                      |       49,26% |
| Oral Hygiene                    |       47,83% |

Hasil ini dapat menjadi dasar evaluasi kebutuhan pendampingan akademik
dan layanan kemahasiswaan pada program studi dengan dropout rate tinggi.

#### 4. Dropout Berdasarkan Performa Akademik

| Status   | Semester 1 | Semester 2 |
|----------|-----------:|-----------:|
| Dropout  |       2,55 |       1,94 |
| Graduate |       6,23 |       6,18 |

Siswa yang mengalami dropout memiliki rata-rata unit akademik yang
disetujui lebih rendah dibandingkan siswa yang berhasil lulus. Performa
akademik pada semester awal dapat menjadi indikator untuk
mengidentifikasi siswa yang membutuhkan pendampingan.

#### 5. Dropout Berdasarkan Kelompok Usia

| Kelompok Usia | Dropout Rate |
|---------------|-------------:|
| ≤ 20 tahun    |       26,06% |
| 21–25 tahun   |       45,67% |
| 26–30 tahun   |       70,25% |
| > 30 tahun   |       61,42% |

Kelompok usia 26–30 tahun memiliki dropout rate tertinggi, yaitu 70,25%.

#### 6. Dropout Berdasarkan Jalur Pendaftaran dan Nilai Masuk

Dashboard menyajikan dropout rate berdasarkan jalur pendaftaran serta
kelompok nilai masuk siswa. Beberapa jalur pendaftaran menunjukkan
dropout rate yang tinggi sehingga dapat menjadi bahan evaluasi proses
penerimaan dan pendampingan siswa.

- Nilai rendah (< 110): **60,36%**
- Nilai menengah (110–130): **39,93%**
- Nilai tinggi (> 130): **32,57%**

Kelompok nilai masuk rendah memiliki dropout rate lebih tinggi
dibandingkan kelompok nilai masuk lainnya.

#### 7. Monitoring Risiko Siswa Enrolled

Berdasarkan hasil scoring terhadap 794 siswa yang masih berstatus
Enrolled:

| Tingkat Risiko | Jumlah Siswa |
|----------------|-------------:|
| Rendah         |          343 |
| Sedang         |          168 |
| Tinggi         |          283 |
| **Total**      |      **794** |

Sebanyak 283 siswa termasuk kategori risiko tinggi dan dapat menjadi
prioritas awal untuk program pendampingan. Skor tersebut merupakan hasil
prediksi model, bukan status akhir siswa.

## Menjalankan Sistem Machine Learning

Prototype Machine Learning dikembangkan untuk membantu pihak institusi
melakukan identifikasi awal terhadap siswa yang berpotensi mengalami
dropout.

Model klasifikasi dilatih dan dievaluasi menggunakan data siswa dengan
status akhir **Dropout** dan **Graduate**. Siswa yang masih berstatus
**Enrolled** dipisahkan sebagai data prediksi karena status akhirnya
belum diketahui.

Deploy Platform Streamlit [Streamlit App](https://problem-institusi-pendidikan.streamlit.app/).

## Model Machine Learning

Model Machine Learning yang digunakan adalah **Random Forest
Classifier**. Model dipilih berdasarkan perbandingan performa
menggunakan Stratified 5-Fold Cross-Validation dengan metrik utama Mean
PR-AUC (Average Precision).

### Perbandingan Model

| Model               | Mean CV PR-AUC | Std CV PR-AUC |
|---------------------|---------------:|--------------:|
| Random Forest       |    **0.920227** |      0.010307 |
| Logistic Regression |        0.905500 |      0.005296 |

Random Forest memperoleh Mean CV PR-AUC sebesar **0.920227**, lebih tinggi dibandingkan Logistic Regression sebesar **0.905500**. Oleh karena itu, Random Forest dipilih sebagai model terbaik berdasarkan hasil cross-validation tersebut.

### Konfigurasi Model Terpilih

- **Model:** Random Forest Classifier
- **Alasan pemilihan:** Memiliki Mean CV PR-AUC tertinggi dibandingkan
  Logistic Regression, yaitu 0.905500.
- **Parameter terbaik:** ditentukan otomatis oleh `GridSearchCV` pada data training. Nilai lengkapnya ditampilkan pada output `best_params_` di notebook dan disimpan bersama pipeline model. Hindari menyalin parameter dari eksperimen sebelumnya jika notebook telah dijalankan ulang.
- **File model:** `model/dropout_pipeline.joblib`
- **Threshold prediksi:** dipilih secara otomatis dari prediksi Out-of-Fold pada data training; nilai aktual ditampilkan sebagai `selected_threshold` pada output notebook dan disimpan dalam artefak model.

Threshold dipilih berdasarkan prediksi Out-of-Fold pada data training, dengan target Recall kelas Dropout minimal 0.90. Dari threshold yang memenuhi target tersebut, dipilih threshold dengan nilai F1-Score tertinggi. Jika tidak ada threshold yang memenuhi target, threshold dengan F1-Score tertinggi digunakan. Nilai threshold final mengikuti output `selected_threshold` pada notebook.

Pemilihan threshold bertujuan meningkatkan kemampuan model mendeteksi
siswa yang berpotensi mengalami dropout sehingga institusi dapat
melakukan intervensi lebih awal.

## Hasil Evaluasi Model

Evaluasi dilakukan menggunakan data testing sebanyak **726 siswa**,
terdiri dari 442 siswa Graduate dan 284 siswa Dropout. Distribusi kelas
asli tetap dipertahankan pada data pengujian.

| Metrik              |               Hasil |
|---------------------|--------------------:|
| Accuracy            |     0.7989 (79.89%) |
| Precision (Dropout) | **0.6725 (67.25%)** |
| Recall (Dropout)    | **0.9472 (94.72%)** |
| F1-Score (Dropout)  | **0.7865 (78.65%)** |
| ROC-AUC             | **0.9451 (94.51%)** |
| PR-AUC              | **0.9371 (93.71%)** |

### Interpretasi Hasil Evaluasi

1.  **Precision 67,25%** menunjukkan bahwa sekitar 67,25% dari seluruh
    prediksi Dropout yang diberikan model benar-benar merupakan siswa
    yang mengalami dropout.
2.  **Recall 94,72%** menunjukkan bahwa model berhasil mendeteksi
    sekitar 94,72% dari seluruh siswa yang sebenarnya mengalami dropout.
3.  **F1-Score 78,65%** menunjukkan keseimbangan antara Precision dan
    Recall dalam mengidentifikasi kelas Dropout.
4.  **ROC-AUC 94,51%** menunjukkan kemampuan model membedakan kelas
    Dropout dan Graduate berdasarkan probabilitas prediksi.
5.  **PR-AUC 93,71%** menunjukkan kemampuan model mengidentifikasi kelas
    Dropout dengan mempertimbangkan Precision dan Recall.

### Confusion Matrix

| Keterangan                                   | Jumlah |
|----------------------------------------------|-------:|
| True Negative (Graduate terdeteksi benar)    |    311 |
| False Positive (Graduate diprediksi Dropout) |    131 |
| False Negative (Dropout tidak terdeteksi)    |     15 |
| True Positive (Dropout terdeteksi benar)    |    269 |

Model berhasil mendeteksi 269 siswa yang benar-benar mengalami dropout,
sementara 15 siswa dropout belum berhasil teridentifikasi.

Dengan Recall sebesar 94,72%, model memiliki kemampuan yang baik dalam
mendeteksi siswa yang berpotensi mengalami dropout. Model dapat
dimanfaatkan sebagai sistem peringatan dini untuk membantu institusi
menentukan prioritas pendampingan siswa.

### Kesimpulan Evaluasi

Random Forest Classifier dipilih sebagai model final berdasarkan nilai Mean CV PR-AUC tertinggi. Threshold keputusan ditetapkan dari prediksi Out-of-Fold pada data training untuk mengutamakan deteksi kelas Dropout. Model ini lebih mengutamakan kemampuan menemukan siswa
yang berpotensi dropout agar risiko siswa yang terlewat dapat
diminimalkan.

Model kemudian dilatih kembali menggunakan seluruh data berlabel Dropout
dan Graduate sebelum disimpan dalam format Joblib untuk digunakan pada
prototype prediksi.

Siswa dengan status Enrolled tidak digunakan dalam proses training
maupun evaluasi, melainkan diberikan skor probabilitas dropout untuk
membantu institusi melakukan identifikasi risiko secara lebih dini.

## Kesimpulan

Berdasarkan analisis terhadap 4.424 data siswa Jaya Jaya Institut,
sebanyak **1.421 siswa atau 32,1%** mengalami dropout. Sementara itu,
**2.209 siswa atau 49,9%** berhasil menyelesaikan pendidikan dan **794
siswa atau 17,9%** masih berstatus Enrolled.

Hasil EDA dan dashboard menunjukkan beberapa indikator yang berkaitan
dengan dropout:

1.  **Kondisi finansial:** Siswa dengan pembayaran biaya kuliah belum
    lunas memiliki dropout rate 94,03%, dibandingkan 30,66% pada siswa
    yang pembayarannya sudah lunas. Siswa yang memiliki tunggakan juga
    menunjukkan dropout rate 75,54%.
2.  **Performa akademik:** Rata-rata unit akademik yang disetujui siswa
    Dropout pada semester pertama adalah 2,55, sedangkan siswa Graduate
    mencapai 6,23. Pada semester kedua, nilainya masing-masing 1,94 dan
    6,18.
3.  **Program studi:** Biofuel Production Technologies memiliki dropout
    rate 88,89%, sedangkan Informatics Engineering mencapai 86,79%.
4.  **Kelompok usia:** Kelompok usia 26–30 tahun menunjukkan dropout
    rate tertinggi sebesar 70,25%.
5.  **Monitoring Enrolled:** Dari 794 siswa Enrolled, terdapat 283 siswa
    dengan tingkat risiko tinggi, 168 siswa dengan risiko sedang, dan
    343 siswa dengan risiko rendah.

Model Random Forest Classifier dengan threshold hasil pemilihan Out-of-Fold memperoleh Recall
**94,72%** dan PR-AUC **93,71%** pada data pengujian. Hasil tersebut
menunjukkan kemampuan model dalam membantu mengidentifikasi siswa yang
berpotensi mengalami dropout.

Secara keseluruhan, kombinasi analisis data, dashboard Looker Studio,
dan sistem prediksi Machine Learning diharapkan membantu Jaya Jaya
Institut memahami faktor-faktor yang berkaitan dengan dropout, memantau
kondisi siswa, serta menyusun strategi retensi yang lebih terarah.

> [!NOTE]
> Video singkat penjelasan business dashboard dan kesimpulan proyek dapat dilihat melalui [YouTube](https://youtu.be/NqWJrgjPtCQ).

## Rekomendasi Action Items

### 1. Program Pendampingan Finansial untuk Siswa dengan Tunggakan

Siswa dengan pembayaran biaya kuliah belum lunas memiliki dropout rate
94,03%, sedangkan siswa yang memiliki tunggakan menunjukkan dropout rate
75,54%.

Institusi melalui bagian keuangan dan kemahasiswaan dapat
mengidentifikasi siswa dengan tunggakan, menyediakan konsultasi
pembayaran, serta mengevaluasi kemungkinan pemberian keringanan atau
skema cicilan.

- **PIC:** Bagian Keuangan dan Kemahasiswaan.
- **Waktu pelaksanaan:** Setiap awal semester.
- **Indikator keberhasilan:** Penurunan jumlah siswa dengan tunggakan
  dan penurunan dropout rate pada kelompok sasaran.

### 2. Penguatan Program Beasiswa dan Bantuan Pendidikan

Siswa yang tidak menerima beasiswa memiliki dropout rate 48,37%,
sedangkan penerima beasiswa 13,83%.

Institusi dapat mengevaluasi dan memperluas sosialisasi program beasiswa
kepada siswa yang membutuhkan, terutama siswa dengan kendala finansial.

- **PIC:** Bagian Kemahasiswaan dan Pengelola Beasiswa.
- **Waktu pelaksanaan:** Setiap periode penerimaan beasiswa.
- **Indikator keberhasilan:** Peningkatan jumlah penerima bantuan yang
  memenuhi kriteria dan penurunan dropout rate pada kelompok sasaran.

### 3. Pendampingan Akademik bagi Siswa dengan Performa Semester Awal Rendah

Rata-rata unit akademik yang disetujui siswa Dropout pada semester
pertama adalah 2,55, sedangkan siswa Graduate mencapai 6,23.

Institusi dapat mengadakan evaluasi akademik berkala, program tutoring,
konsultasi dengan dosen wali, serta pendampingan khusus bagi siswa yang
memiliki jumlah unit lulus rendah.

- **PIC:** Program Studi, Dosen Wali, dan Bagian Akademik.
- **Waktu pelaksanaan:** Evaluasi setiap akhir semester.
- **Indikator keberhasilan:** Peningkatan rata-rata unit akademik yang
  berhasil diselesaikan dan penurunan dropout pada semester berikutnya.

### 4. Evaluasi Program Studi dengan Dropout Rate Tinggi

Biofuel Production Technologies memiliki dropout rate 88,89%, sementara
Informatics Engineering mencapai 86,79%.

Institusi perlu mengevaluasi proses pembelajaran, beban akademik,
fasilitas pendukung, serta kebutuhan pendampingan pada program studi
tersebut.

- **PIC:** Ketua Program Studi dan Bagian Akademik.
- **Waktu pelaksanaan:** Setiap akhir semester.
- **Indikator keberhasilan:** Penurunan dropout rate pada program studi
  yang menjadi prioritas.

### 5. Intervensi Dini terhadap 283 Siswa Enrolled dengan Risiko Tinggi

Hasil prediksi menunjukkan terdapat 283 siswa yang masuk kategori risiko
tinggi.

Institusi dapat memanfaatkan hasil scoring model untuk menyusun daftar
prioritas pendampingan, kemudian melakukan konsultasi individual guna
memahami kendala akademik maupun finansial yang dihadapi siswa.

- **PIC:** Bagian Kemahasiswaan, Dosen Wali, dan Tim Akademik.
- **Waktu pelaksanaan:** Setiap awal semester dan diperbarui secara
  berkala.
- **Indikator keberhasilan:** Persentase siswa berisiko tinggi yang
  berhasil dihubungi, mengikuti pendampingan, dan tetap aktif
  melanjutkan pendidikan.

### 6. Monitoring dan Evaluasi Risiko Dropout secara Berkala

Dashboard Looker Studio dan prototype Machine Learning dapat digunakan
sebagai alat bantu pemantauan kondisi siswa.

Institusi disarankan memperbarui data secara berkala, mengevaluasi hasil
intervensi, dan mengukur perubahan dropout rate pada kelompok sasaran.

- **PIC:** Tim Data Analyst, Bagian Akademik, dan Manajemen Institusi.
- **Waktu pelaksanaan:** Setiap semester.
- **Indikator keberhasilan:** Tersedianya laporan monitoring berkala,
  tindak lanjut siswa berisiko, dan penurunan tingkat dropout dari
  periode sebelumnya.
