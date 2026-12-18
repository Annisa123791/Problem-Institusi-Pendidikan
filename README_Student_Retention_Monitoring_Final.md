# Jaya Jaya Institut — Student Retention Monitoring

## Business Understanding

### Permasalahan Bisnis

Jaya Jaya Institut perlu memahami pola mahasiswa yang mengalami dropout dan menentukan prioritas pendampingan lebih awal. Dropout dapat berkaitan dengan berbagai kondisi, seperti performa akademik, kondisi finansial, usia, jalur penerimaan, dan program studi. Analisis data diperlukan agar institusi dapat melakukan monitoring secara lebih terarah.

### Cakupan Proyek

Proyek ini mencakup:
1. Data understanding dan exploratory data analysis untuk memahami distribusi status serta karakteristik mahasiswa.
2. Analisis asosiasi faktor akademik, finansial, demografis, dan penerimaan dengan status Dropout/Graduate.
3. Pembuatan Business Dashboard menggunakan Looker Studio.
4. Pengembangan model klasifikasi untuk membedakan Dropout dan Graduate.
5. Scoring mahasiswa Enrolled sebagai kelompok yang belum memiliki status akhir.
6. Prototype prediksi risiko dropout menggunakan Streamlit.

### Persiapan

Dataset yang digunakan adalah **Jaya Jaya Institut Students' Performance** dari repositori Dicoding:

[Dataset — Dicoding Academy](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

Notebook yang digunakan untuk analisis dan pemodelan adalah `Revisi Submission(1).ipynb`. Hasil notebook menghasilkan:
- `data/students_dashboard.csv`
- `data/enrolled_students_scored.csv`
- `model/model_comparison.csv`
- `model/holdout_metrics.csv`
- `model/dropout_pipeline.joblib`

Pastikan seluruh artefak tersebut berasal dari satu eksekusi notebook yang sama. File CSV dashboard yang digunakan sebagai acuan pada versi ini adalah `students_dashboard(1).csv` yang kemudian ditempatkan sebagai `data/students_dashboard.csv`.

---

## Business Dashboard

Dashboard **Student Retention Monitoring** dibuat menggunakan Looker Studio untuk memantau distribusi status mahasiswa, melihat faktor yang berasosiasi dengan dropout, dan menentukan prioritas monitoring mahasiswa Enrolled.

**Link dashboard:**  
https://datastudio.google.com/reporting/343e3dcb-5db7-4aad-a46d-33ed28eafa9c

**Sumber data dashboard:** `data/students_dashboard.csv` (4.424 baris, satu baris per mahasiswa).

### Definisi Denominator dan Calculated Fields

Gunakan definisi berikut secara konsisten pada seluruh grafik.

**1. Distribusi status mahasiswa**

Denominator adalah seluruh mahasiswa, yaitu 4.424 baris. Gunakan Record Count atau jumlah mahasiswa per Status.

**2. Dropout rate berdasarkan faktor**

Perhitungan hanya menggunakan mahasiswa dengan status Dropout dan Graduate. Denominator adalah 3.630 mahasiswa; Enrolled dikecualikan karena status akhirnya belum diketahui.

Calculated field `Eligible_Labeled`:

```sql
CASE
  WHEN Status = "Dropout" OR Status = "Graduate" THEN 1
  ELSE 0
END
```

Calculated field `Dropout_Flag`:

```sql
CASE
  WHEN Status = "Dropout" THEN 1
  ELSE 0
END
```

Calculated field `Dropout_Rate`:

```sql
SUM(Dropout_Flag) / SUM(Eligible_Labeled)
```

Atur format `Dropout_Rate` sebagai Percent.

Calculated field `Jumlah_Sampel`:

```sql
SUM(Eligible_Labeled)
```

Untuk setiap grafik faktor, tampilkan `Dropout_Rate` bersama `Jumlah_Sampel` agar pembaca dapat menilai besarnya sampel yang menjadi denominator.

**3. Distribusi risiko Enrolled**

Gunakan filter `Status = Enrolled`. Denominator untuk distribusi risiko keseluruhan adalah 794 mahasiswa Enrolled.

**4. Proporsi risiko per program studi**

Gunakan filter `Status = Enrolled`, dimensi `Course_name`, breakdown `Tingkat_Risiko`, dan visualisasi 100% stacked bar. Metric adalah Record Count. Dengan demikian, persentase dihitung dari jumlah Enrolled di masing-masing program studi, bukan dari total Enrolled seluruh institusi.

### Rancangan Halaman Dashboard

#### Halaman 1 — Student Overview

- KPI Total Mahasiswa: 4.424.
- KPI Graduate: 2.209.
- KPI Dropout: 1.421.
- KPI Enrolled: 794.
- Donut distribusi status dengan denominator 4.424.
- Dropout rate berdasarkan program studi, disertai jumlah sampel.
- Dropout rate berdasarkan jalur pendaftaran, disertai jumlah sampel.
- Filter program studi dan status.

Untuk peringkat program studi/jalur, tampilkan kategori dengan sampel minimal 30 pada grafik peringkat utama. Kategori dengan sampel di bawah 30 dapat ditampilkan terpisah atau diberi penanda sampel kecil. Batas ini adalah aturan penyaringan operasional, bukan jaminan signifikansi statistik.

#### Halaman 2 — Factors Associated with Dropout

- Dropout rate berdasarkan status pembayaran biaya kuliah.
- Dropout rate berdasarkan status tunggakan.
- Dropout rate berdasarkan status beasiswa.
- Dropout rate berdasarkan kelompok usia.
- Dropout rate berdasarkan kelompok nilai penerimaan.
- Rata-rata unit mata kuliah yang disetujui semester 1.
- Rata-rata unit mata kuliah yang disetujui semester 2.

Gunakan denominator 3.630 untuk grafik dropout rate. Pisahkan grafik rata-rata unit semester 1 dan semester 2; gunakan satu sumbu metrik pada masing-masing grafik dan label “Jumlah Unit Mata Kuliah Lulus”.

Gunakan label yang mudah dibaca:
- `Tuition_status`: Lunas / Belum lunas.
- `Debtor_status`: Tidak menunggak / Menunggak.
- `Scholarship_status`: Penerima beasiswa / Bukan penerima beasiswa.

#### Halaman 3 — Student Risk Monitoring

- Distribusi kategori risiko mahasiswa Enrolled.
- Proporsi kategori risiko per program studi (100% stacked bar).
- Tabel mahasiswa Enrolled yang diurutkan berdasarkan probabilitas dropout tertinggi.
- Kolom tabel yang disarankan: Nomor_Baris_Data, Course_name, Tuition_status, Curricular_units_1st_sem_approved, Probabilitas_Dropout_Persen, Tingkat_Risiko.
- Ganti label teknis `Probabilitas_Dropout_Persen` menjadi **Probabilitas Dropout (%)** pada tampilan tabel.
- Filter program studi dan kategori risiko.

### Angka Acuan dari File Dashboard yang Digunakan

Distribusi status:

| Status | Jumlah | Persentase dari 4.424 |
|---|---:|---:|
| Graduate | 2.209 | 49,9% |
| Dropout | 1.421 | 32,1% |
| Enrolled | 794 | 17,9% |
| **Total** | **4.424** | **100%** |

Distribusi risiko Enrolled pada CSV yang dipilih:

| Tingkat Risiko | Jumlah | Persentase dari 794 |
|---|---:|---:|
| Rendah | 327 | 41,2% |
| Sedang | 226 | 28,5% |
| Tinggi | 241 | 30,4% |
| **Total** | **794** | **100%** |

Faktor finansial (denominator 3.630 mahasiswa Dropout + Graduate):

| Faktor | Kelompok | Dropout rate | Sampel (n) |
|---|---|---:|---:|
| Pembayaran biaya kuliah | Belum lunas | 94,03% | 486 |
| Pembayaran biaya kuliah | Lunas | 30,66% | 3.144 |
| Tunggakan | Menunggak | 75,54% | 413 |
| Tunggakan | Tidak menunggak | 34,47% | 3.217 |
| Beasiswa | Bukan penerima | 48,37% | 2.661 |
| Beasiswa | Penerima | 13,83% | 969 |

Dropout rate program studi yang perlu dibaca bersama ukuran sampel:

| Program Studi | Dropout rate | Sampel (n) |
|---|---:|---:|
| Biofuel Production Technologies | 88,89% | 9 |
| Informatics Engineering | 86,79% | 106 |
| Equinculture | 65,00% | 120 |
| Management (evening attendance) | 63,55% | 214 |

Biofuel Production Technologies memiliki sampel hanya 9 pada kelompok Dropout + Graduate. Karena itu, persentase tersebut tidak boleh dipresentasikan sebagai peringkat yang stabil tanpa catatan ukuran sampel.

Perbandingan rata-rata unit mata kuliah yang disetujui:
- Semester 1: Dropout 2,55; Graduate 6,23.
- Semester 2: Dropout 1,94; Graduate 6,18.

Seluruh temuan faktor di atas adalah asosiasi pada dataset, bukan bukti hubungan sebab-akibat.

---

## Conclusion

Dataset mencakup 4.424 mahasiswa, terdiri dari 2.209 Graduate (49,9%), 1.421 Dropout (32,1%), dan 794 Enrolled (17,9%). Untuk analisis dropout rate berdasarkan faktor, hanya 3.630 mahasiswa Dropout dan Graduate yang digunakan; mahasiswa Enrolled tidak dimasukkan ke denominator karena status akhirnya belum diketahui.

Analisis menunjukkan adanya perbedaan dropout rate pada kelompok finansial. Mahasiswa dengan pembayaran biaya kuliah belum lunas memiliki dropout rate 94,03% (n=486), sedangkan mahasiswa dengan pembayaran lunas 30,66% (n=3.144). Kelompok menunggak memiliki dropout rate 75,54% (n=413), sedangkan kelompok tidak menunggak 34,47% (n=3.217). Dropout rate bukan penerima beasiswa 48,37% (n=2.661), dibanding penerima beasiswa 13,83% (n=969).

Dari sisi akademik, rata-rata unit mata kuliah yang disetujui kelompok Dropout adalah 2,55 pada semester 1 dan 1,94 pada semester 2. Pada kelompok Graduate, rata-ratanya 6,23 dan 6,18. Perbedaan ini menunjukkan performa akademik yang berkaitan dengan status mahasiswa, tetapi tidak membuktikan sebab-akibat.

Model Random Forest dipilih berdasarkan Mean CV PR-AUC sebesar 0,920227 (std 0,010307), lebih tinggi dibanding Logistic Regression sebesar 0,905500 (std 0,005296). Parameter Random Forest terbaik pada notebook ini adalah `max_depth=12`, `min_samples_leaf=3`, dan `n_estimators=300`.

Pada holdout test set berisi 726 mahasiswa dengan distribusi asli (442 Graduate dan 284 Dropout), threshold 0,25 menghasilkan Accuracy 79,89%, Precision Dropout 67,25%, Recall Dropout 94,72%, F1-Score 78,65%, ROC-AUC 94,51%, dan PR-AUC 93,71%. Confusion matrix adalah TN=311, FP=131, FN=15, TP=269. Artinya model mendeteksi 269 mahasiswa Dropout dengan benar dan melewatkan 15 mahasiswa Dropout; terdapat pula 131 mahasiswa Graduate yang ditandai berisiko.

Sebanyak 794 mahasiswa Enrolled diberi skor menggunakan model deployment yang dilatih pada seluruh data berlabel. Pada file dashboard yang digunakan, 327 mahasiswa berada pada kategori risiko rendah, 226 sedang, dan 241 tinggi. Hasil ini merupakan prioritas asesmen berdasarkan estimasi model, bukan label status akhir yang telah terkonfirmasi.

Dengan demikian, dashboard membantu institusi memantau pola dan kelompok mahasiswa, sedangkan model serta prototype Streamlit menyediakan sinyal awal untuk menentukan prioritas pendampingan. Hasil prediksi harus diverifikasi oleh petugas kampus dan tidak digunakan sebagai keputusan otomatis.

---

## Menjalankan Sistem Machine Learning

Prototype menggunakan Streamlit dan artefak pipeline yang disimpan oleh notebook.

**Aplikasi Streamlit:**  
https://problem-institusi-pendidikan.streamlit.app/

### Fitur Model

Model menggunakan delapan fitur yang tersedia hingga akhir semester pertama:
1. `Course`
2. `Tuition_fees_up_to_date`
3. `Debtor`
4. `Scholarship_holder`
5. `Age_at_enrollment`
6. `Admission_grade`
7. `Curricular_units_1st_sem_approved`
8. `Curricular_units_1st_sem_grade`

Model hanya dilatih menggunakan mahasiswa berstatus Dropout dan Graduate. Mahasiswa Enrolled disisihkan dari training dan evaluasi, lalu diberi skor risiko.

Threshold keputusan Dropout adalah 0,25. Kategori risiko menggunakan batas:
- Rendah: probabilitas ≤ 0,40.
- Sedang: probabilitas > 0,40 sampai dengan 0,70.
- Tinggi: probabilitas > 0,70.

### Menjalankan Secara Lokal

Struktur folder minimum:

```text
submission/
├── README.md
├── edu_app_revisi.py
├── requirements.txt
├── Revisi Submission(1).ipynb
├── data/
│   ├── students_dashboard.csv
│   └── enrolled_students_scored.csv
└── model/
    ├── dropout_pipeline.joblib
    ├── model_comparison.csv
    └── holdout_metrics.csv
```

1. Jalankan seluruh notebook dari awal sampai akhir di environment yang sama untuk menghasilkan ulang artefak model dan CSV.
2. Pastikan `model/dropout_pipeline.joblib` hasil run tersebut ditempatkan di folder `model/`.
3. Buat virtual environment dan pasang dependensi:

```bash
python -m venv .venv
```

Aktifkan environment, kemudian:

```bash
pip install -r requirements.txt
```

4. Jalankan aplikasi:

```bash
streamlit run edu_app_revisi.py
```

5. Buka alamat lokal yang ditampilkan Streamlit.

**Penting:** file joblib/pickle scikit-learn harus dibuka dengan versi scikit-learn yang kompatibel dengan versi saat artefak dibuat. Gunakan versi yang sama seperti environment notebook. Jangan mengganti versi scikit-learn tanpa menjalankan ulang notebook dan menyimpan ulang artefak.

### Batasan

- Holdout test terdiri dari 726 mahasiswa dari satu dataset; performa pada periode atau institusi lain dapat berbeda.
- Model memerlukan fitur yang tersedia hingga akhir semester pertama.
- Mahasiswa Enrolled belum memiliki label akhir, sehingga distribusi risiko tidak dapat diperlakukan sebagai metrik akurasi.
- False positive dapat menyebabkan mahasiswa yang akhirnya Graduate ikut ditandai berisiko; false negative berarti mahasiswa Dropout tidak terdeteksi.
- Model final untuk deployment dilatih ulang menggunakan seluruh data berlabel. Metrik generalisasi tetap mengacu pada holdout test, bukan skor training model final.
- Model perlu dievaluasi ulang secara berkala menggunakan data kohort terbaru.

---

## Rekomendasi Action Items

1. **Pendampingan finansial.** Bagian keuangan dan kemahasiswaan dapat menghubungi mahasiswa dengan tunggakan atau pembayaran belum lunas untuk memahami kendala dan menawarkan informasi opsi bantuan sesuai kebijakan kampus.
2. **Akses beasiswa.** Sosialisasikan program beasiswa dan bantuan pendidikan kepada mahasiswa yang memenuhi kriteria.
3. **Pendampingan akademik.** Tawarkan tutoring, konsultasi dosen wali, dan evaluasi beban studi kepada mahasiswa yang memiliki jumlah unit mata kuliah lulus semester pertama rendah.
4. **Evaluasi program studi.** Tinjau proses pembelajaran dan layanan pada program studi yang memiliki dropout rate relatif tinggi, dengan selalu mempertimbangkan ukuran sampel.
5. **Tindak lanjut risiko Enrolled.** Gunakan 241 mahasiswa kategori risiko tinggi pada CSV ini sebagai kelompok prioritas asesmen awal. Verifikasi kondisi individual sebelum menentukan bentuk pendampingan.
6. **Monitoring berkala.** Perbarui dashboard dan evaluasi performa model setiap periode akademik ketika status akhir mahasiswa tersedia.

Seluruh rekomendasi merupakan usulan tindak lanjut berbasis temuan data; keputusan bantuan harus mempertimbangkan asesmen individual dan kebijakan institusi.
