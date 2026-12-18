# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan yang perlu menjaga keberhasilan akademik dan keberlanjutan studi mahasiswanya. Salah satu permasalahan yang perlu mendapat perhatian adalah mahasiswa yang tidak menyelesaikan pendidikan atau mengalami *dropout*.

Tingginya angka dropout dapat berdampak pada kualitas pendidikan, efektivitas pengelolaan akademik, serta pencapaian target institusi. Oleh karena itu, diperlukan pendekatan berbasis data untuk memahami karakteristik mahasiswa yang berkaitan dengan dropout dan mengidentifikasi mahasiswa yang berpotensi membutuhkan pendampingan lebih awal.

Pada proyek ini dilakukan analisis data akademik dan demografi mahasiswa, pengembangan model *Machine Learning* untuk memperkirakan risiko dropout, serta pembuatan *business dashboard* dan prototype aplikasi berbasis Streamlit. Hasil analisis dan prediksi ditujukan sebagai bahan pendukung asesmen serta penentuan prioritas pendampingan, bukan sebagai keputusan akademik otomatis.

### Permasalahan Bisnis

Berdasarkan kebutuhan Jaya Jaya Institut, permasalahan bisnis yang ingin dijawab adalah:

1. **Bagaimana kondisi status akademik mahasiswa?**  
   Institusi membutuhkan gambaran jumlah dan proporsi mahasiswa berstatus Dropout, Enrolled, dan Graduate untuk memahami kondisi keberhasilan studi.

2. **Faktor apa saja yang berkaitan dengan risiko dropout?**  
   Institusi perlu memahami keterkaitan karakteristik demografi, latar belakang akademik, kondisi finansial, performa akademik, dan faktor makroekonomi dengan status akhir mahasiswa.

3. **Program studi mana yang memiliki proporsi dropout relatif tinggi?**  
   Informasi proporsi dropout per program studi diperlukan sebagai bahan evaluasi dan penentuan prioritas peninjauan dukungan mahasiswa.

4. **Bagaimana institusi dapat mengidentifikasi mahasiswa yang berpotensi dropout lebih awal?**  
   Diperlukan model Machine Learning yang memperkirakan probabilitas dropout menggunakan informasi yang tersedia paling lambat hingga akhir semester pertama.

5. **Bagaimana hasil analisis dapat dimanfaatkan untuk mendukung pengambilan keputusan?**  
   Hasil analisis perlu disajikan melalui dashboard dan prototype prediksi agar institusi dapat memantau kondisi mahasiswa serta menyusun prioritas asesmen dan pendampingan.

### Cakupan Proyek

Cakupan proyek meliputi tahapan berikut:

1. **Data Understanding**
   - Memahami struktur, tipe data, karakteristik, dan makna fitur pada dataset.
   - Memeriksa missing values, duplikasi, statistik deskriptif, dan distribusi target.
   - Mengidentifikasi kolom berkode angka yang sebenarnya merupakan fitur kategorikal.
   - Menganalisis hubungan karakteristik mahasiswa dengan status akhir.

2. **Exploratory Data Analysis (EDA)**
   - Menganalisis karakteristik demografi dan latar belakang akademik.
   - Membandingkan proporsi dropout berdasarkan kategori kondisi finansial dan program studi.
   - Menganalisis performa akademik semester pertama dan kedua.
   - Menganalisis indikator makroekonomi sebagai konteks.
   - Memperkuat temuan menggunakan uji Chi-Square dan Mann–Whitney U dengan koreksi Holm.

3. **Data Preparation dan Machine Learning**
   - Memisahkan mahasiswa Dropout dan Graduate sebagai data berlabel untuk pelatihan dan pengujian.
   - Memisahkan mahasiswa Enrolled untuk prediksi prospektif.
   - Menggunakan empat fitur kategorikal dan empat fitur numerik yang tersedia hingga akhir semester pertama.
   - Melakukan preprocessing menggunakan One-Hot Encoding dan StandardScaler di dalam Pipeline.
   - Membandingkan Logistic Regression dan Random Forest menggunakan Stratified 5-Fold Cross-Validation.
   - Memilih threshold berdasarkan prediksi out-of-fold pada data training.
   - Mengevaluasi model pada data uji dengan distribusi kelas asli.

4. **Business Dashboard**
   - Menampilkan distribusi status mahasiswa.
   - Menampilkan performa akademik semester pertama dan kedua.
   - Menampilkan proporsi dropout berdasarkan faktor finansial, demografi, jalur penerimaan, dan program studi.
   - Menampilkan distribusi risiko mahasiswa Enrolled dan menyediakan filter eksplorasi.

5. **Prototype Machine Learning**
   - Membuat aplikasi prediksi risiko dropout menggunakan Streamlit.
   - Menyediakan delapan input sesuai fitur model.
   - Menampilkan probabilitas, kategori risiko, indikasi berdasarkan threshold, dan rekomendasi tindak lanjut.

### Persiapan

**Sumber Data**

Dataset yang digunakan adalah data performa mahasiswa Jaya Jaya Institut yang bersumber dari repositori dataset Dicoding:

- Nama file: `data.csv`
- Jumlah observasi: 4.424 mahasiswa.
- Jumlah kolom pada dataset mentah: 37.
- Target: `Status`, dengan tiga kategori yaitu `Dropout`, `Enrolled`, dan `Graduate`.
- Pemisah kolom pada file sumber: titik koma (`;`).

Distribusi status pada dataset:

| Status | Jumlah | Persentase |
|---|---:|---:|
| Graduate | 2.209 | 49,93% |
| Dropout | 1.421 | 32,12% |
| Enrolled | 794 | 17,95% |
| **Total** | **4.424** | **100%** |

Berdasarkan inspeksi pada notebook, dataset tidak memiliki missing value dan tidak ditemukan baris duplikat. Mahasiswa Enrolled dipisahkan dari proses pelatihan dan pengujian karena status akhirnya belum diketahui.

**Setup Environment**

Bahasa pemrograman dan library yang digunakan:

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy
- Joblib
- Streamlit

Untuk menjalankan proyek secara lokal:

1. Clone repository proyek:

   ```bash
   git clone https://github.com/USERNAME/REPOSITORY.git
   ```

2. Masuk ke direktori proyek:

   ```bash
   cd REPOSITORY
   ```

3. Buat virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Aktifkan virtual environment.

   Windows:

   ```bash
   .venv\Scripts\activate
   ```

   Linux/macOS:

   ```bash
   source .venv/bin/activate
   ```

5. Instal dependensi sesuai versi yang digunakan saat model disimpan:

   ```bash
   pip install -r requirements.txt
   ```

6. Buka notebook untuk menjalankan analisis:

   ```bash
   jupyter notebook
   ```

Pastikan versi `scikit-learn` pada lingkungan aplikasi sama dengan versi yang digunakan saat artefak model dibuat. Ketidaksesuaian versi dapat menyebabkan artefak `joblib` gagal dimuat.

---

## Business Dashboard

Dashboard **Student Retention Monitoring** dibuat menggunakan Looker Studio untuk membantu Jaya Jaya Institut memantau kondisi akademik mahasiswa dan memahami karakteristik yang berkaitan dengan dropout.

Dashboard terdiri dari beberapa bagian berikut.

### 1. Ringkasan Status Mahasiswa

Bagian ini menyajikan KPI total mahasiswa dan distribusi status Dropout, Graduate, serta Enrolled.

Berdasarkan dataset, terdapat 4.424 mahasiswa, dengan 1.421 mahasiswa Dropout (32,12%), 2.209 Graduate (49,93%), dan 794 Enrolled (17,95%). Informasi ini memberikan gambaran awal mengenai kondisi keberlanjutan studi mahasiswa.

### 2. Dropout Rate Berdasarkan Program Studi

Visualisasi ini membandingkan proporsi dropout pada setiap program studi. Perbandingan menggunakan proporsi, bukan hanya jumlah mahasiswa, agar ukuran kelompok yang berbeda tetap dapat diperhitungkan.

Pada kelompok program studi dengan jumlah sampel minimal 30, Informatics Engineering memiliki proporsi dropout sebesar 86,79% dari 106 mahasiswa. Equinculture sebesar 65,00% dari 120 mahasiswa, sedangkan Management (evening attendance) sebesar 63,55% dari 214 mahasiswa.

Biofuel Production Technologies tidak ditampilkan dalam kelompok dengan batas sampel tersebut karena jumlah sampelnya hanya 9 mahasiswa. Persentase dari kelompok kecil perlu ditafsirkan secara hati-hati.

### 3. Dropout Rate Berdasarkan Jalur Pendaftaran

Bagian ini memperlihatkan proporsi dropout berdasarkan jalur pendaftaran. Pada kelompok dengan jumlah sampel minimal 30, kategori Over 23 years old memiliki proporsi dropout 65,51% (n=785), diikuti Holders of other higher courses sebesar 64,39% (n=139).

Informasi ini dapat digunakan sebagai bahan peninjauan karakteristik mahasiswa berdasarkan jalur penerimaan. Hasilnya menunjukkan keterkaitan, bukan hubungan sebab-akibat.

### 4. Analisis Kondisi Finansial dan Demografi

Dashboard menampilkan beberapa perbandingan proporsi dropout:

- **Status pembayaran biaya kuliah:** kelompok dengan status pembayaran belum tepat waktu memiliki proporsi dropout 94,03%, sedangkan kelompok dengan pembayaran tepat waktu 30,66%.
- **Status tunggakan:** kelompok dengan tunggakan memiliki proporsi dropout 75,54%, sedangkan kelompok tanpa tunggakan 34,47%.
- **Status beasiswa:** kelompok bukan penerima beasiswa memiliki proporsi dropout 48,37%, sedangkan penerima beasiswa 13,83%.
- **Kelompok usia:** proporsi dropout tertinggi pada kelompok usia 26–30 tahun sebesar 70,25%; kelompok usia di atas 30 tahun sebesar 61,42%.
- **Kelompok nilai masuk:** kategori nilai masuk rendah (<110) memiliki proporsi dropout 60,36%, kategori menengah (110–130) 39,93%, dan kategori tinggi (>130) 32,57%.

Angka tersebut menggambarkan proporsi pada kelompok yang dianalisis. Perbedaan proporsi tidak membuktikan bahwa karakteristik tersebut menyebabkan dropout dan perlu dipertimbangkan bersama ukuran sampel serta konteks mahasiswa.

### 5. Performa Akademik Semester 1 dan 2

Dashboard membandingkan rata-rata jumlah unit mata kuliah yang lulus pada mahasiswa Dropout dan Graduate.

Pada semester pertama, rata-rata unit lulus mahasiswa Dropout adalah 2,55, sedangkan Graduate 6,23. Pada semester kedua, rata-rata unit lulus Dropout adalah 1,94 dan Graduate 6,18.

Perbedaan ini menunjukkan bahwa capaian akademik pada semester awal berkaitan dengan status akhir mahasiswa. Temuan tersebut mendukung penggunaan informasi semester pertama sebagai salah satu sinyal untuk asesmen dini.

### 6. Distribusi Risiko Mahasiswa Enrolled

Notebook terbaru menghasilkan prediksi terhadap 794 mahasiswa Enrolled yang tidak digunakan dalam pelatihan model. Distribusi risiko yang menjadi acuan dokumentasi ini adalah:

| Kategori Risiko | Jumlah Mahasiswa | Persentase |
|---|---:|---:|
| Rendah | 325 | 40,9% |
| Sedang | 237 | 29,8% |
| Tinggi | 232 | 29,2% |
| **Total** | **794** | **100%** |

Sebanyak 232 mahasiswa berada pada kategori risiko tinggi dan dapat diprioritaskan untuk asesmen lebih lanjut. Hasil prediksi ini belum dapat diverifikasi dengan metrik klasifikasi karena status akhir mahasiswa Enrolled belum tersedia.

**Catatan konsistensi dashboard:** file `students_dashboard.csv` yang dilampirkan masih menunjukkan distribusi 327 Rendah, 226 Sedang, dan 241 Tinggi. Angka tersebut berbeda dari output notebook terbaru. Karena itu, file dashboard perlu dibuat ulang dari output notebook terbaru sebelum dashboard dipublikasikan atau screenshot dashboard diperbarui. Jangan menggunakan screenshot dashboard lama sebagai bukti bahwa distribusi 325/237/232 sudah tampil.

### 7. Filter Dashboard

Dashboard menyediakan filter untuk membantu eksplorasi data, antara lain:

- Program studi.
- Status mahasiswa.
- Waktu perkuliahan (Daytime/Evening), apabila tersedia pada tampilan dashboard.

Filter memungkinkan pengguna memeriksa karakteristik kelompok mahasiswa secara lebih terarah.

**Akses Dashboard:**

[Masukkan URL publik Looker Studio di sini]

**Screenshot Dashboard:**

Simpan screenshot dashboard versi terbaru setelah data prediksi diperbarui ke folder `assets/`, kemudian gunakan:

```markdown
![Student Retention Monitoring Dashboard](assets/dashboard.png)
```

---

## Menjalankan Sistem Machine Learning

Prototype Machine Learning dikembangkan menggunakan Streamlit untuk memperkirakan risiko dropout mahasiswa berdasarkan informasi yang tersedia hingga akhir semester pertama.

Model yang digunakan adalah Random Forest dalam bentuk Pipeline, yang mencakup preprocessing dan model klasifikasi. Aplikasi menyediakan formulir input manual dan menampilkan hasil prediksi.

### Fitur Input

Prototype menggunakan delapan fitur yang sama dengan fitur model pada notebook:

| No. | Fitur Model | Label pada Form |
|---:|---|---|
| 1 | `Course` | Program Studi |
| 2 | `Tuition_fees_up_to_date` | Status Pembayaran Biaya Kuliah |
| 3 | `Debtor` | Status Tunggakan |
| 4 | `Scholarship_holder` | Penerima Beasiswa |
| 5 | `Age_at_enrollment` | Usia saat Mendaftar |
| 6 | `Admission_grade` | Nilai Penerimaan |
| 7 | `Curricular_units_1st_sem_approved` | Jumlah Unit Mata Kuliah Lulus Semester 1 |
| 8 | `Curricular_units_1st_sem_grade` | Rata-rata Nilai Semester 1 |

Fitur kategorikal ditampilkan sebagai pilihan yang mudah dipahami, sedangkan fitur numerik dimasukkan melalui komponen angka. Data input disusun menjadi DataFrame dengan nama dan urutan kolom yang sesuai dengan fitur model.

### Tampilan Prototype

Berikut merupakan screenshot prototype Streamlit yang dilampirkan:

![Prototype Student Retention Monitoring](assets/prototype-streamlit.webp)

Prototype menampilkan informasi model dan threshold pada sidebar, formulir data mahasiswa, serta tombol **Prediksi Risiko Dropout**. Setelah formulir dikirim, aplikasi menampilkan probabilitas dropout, kategori risiko, indikasi model berdasarkan threshold, rekomendasi tindak lanjut, dan ringkasan data yang dimasukkan.

### Interpretasi Hasil Prediksi

Model menggunakan threshold dropout sebesar **0,25**. Jika probabilitas prediksi sama dengan atau lebih besar dari threshold tersebut, model memberikan indikasi Dropout. Threshold ini berbeda dari batas kategori risiko:

- **Rendah:** probabilitas ≤ 0,40.
- **Sedang:** probabilitas > 0,40 dan ≤ 0,70.
- **Tinggi:** probabilitas > 0,70.

Dengan demikian, indikasi klasifikasi berdasarkan threshold 0,25 tidak selalu sama dengan kategori risiko. Sebagai contoh, probabilitas 0,30 sudah berada di atas threshold klasifikasi, tetapi masih masuk kategori risiko Rendah berdasarkan batas kategori aplikasi.

Rekomendasi tindak lanjut pada aplikasi:
- Risiko rendah: lanjutkan pemantauan akademik rutin.
- Risiko sedang: tawarkan konsultasi dengan dosen wali untuk meninjau hambatan akademik maupun finansial.
- Risiko tinggi: prioritaskan asesmen personal oleh dosen wali atau tim kemahasiswaan.

Hasil prediksi merupakan estimasi model dan harus diverifikasi oleh pihak institusi. Prediksi tidak boleh menjadi satu-satunya dasar keputusan akademik terhadap mahasiswa.

### Cara Menjalankan Prototype Secara Lokal

Struktur berkas minimum aplikasi:

```text
REPOSITORY/
├── edu_app.py
├── requirements.txt
└── model/
    └── dropout_pipeline.joblib
```

Langkah menjalankan:

1. Aktifkan virtual environment.
2. Instal dependensi dari `requirements.txt`.
3. Pastikan artefak model tersedia pada lokasi `model/dropout_pipeline.joblib`.
4. Pastikan versi scikit-learn sesuai dengan versi saat artefak disimpan.
5. Jalankan aplikasi:

   ```bash
   streamlit run edu_app.py
   ```

6. Buka alamat lokal yang ditampilkan Streamlit pada browser.
7. Isi delapan informasi mahasiswa pada formulir.
8. Klik tombol **Prediksi Risiko Dropout** untuk melihat hasil.

**Akses Prototype Streamlit Community Cloud:**

[Masukkan URL publik Streamlit Community Cloud setelah deployment berhasil diuji]

---

## Model Machine Learning

### Pemilihan Model

Proyek membandingkan Logistic Regression sebagai model baseline dan Random Forest sebagai model pembanding. Pemilihan model dilakukan menggunakan Stratified 5-Fold Cross-Validation pada data training dengan metrik `average_precision` atau PR-AUC. Metrik ini dipilih karena fokus utama proyek adalah mendeteksi kelas Dropout pada distribusi kelas yang tidak seimbang.

Model terpilih adalah **Random Forest Classifier** dengan hasil validasi silang:

| Metrik | Nilai |
|---|---:|
| Mean CV PR-AUC | 0,91973 |
| Standard Deviation | 0,009079 |

Parameter terbaik Random Forest:

| Parameter | Nilai |
|---|---:|
| `n_estimators` | 150 |
| `max_depth` | `None` |
| `min_samples_leaf` | 3 |

Model dilatih menggunakan mahasiswa berstatus Dropout dan Graduate. Mahasiswa Enrolled dipisahkan untuk prediksi prospektif karena status akhirnya belum diketahui.

Pipeline final disimpan pada:

```text
model/dropout_pipeline.joblib
```

### Hasil Evaluasi Model

Evaluasi dilakukan pada data uji sebanyak 726 mahasiswa dengan distribusi kelas asli dan threshold 0,25. Data uji tidak digunakan dalam proses tuning maupun pemilihan threshold.

| Metrik | Nilai |
|---|---:|
| Accuracy | 0,8017 |
| Precision (Dropout) | 0,6777 |
| Recall (Dropout) | 0,9401 |
| F1-Score (Dropout) | 0,7876 |
| ROC-AUC | 0,9441 |
| PR-AUC | 0,9358 |

**Interpretasi hasil evaluasi:**

1. **Recall sebesar 0,9401 (94,01%)**  
   Model berhasil mendeteksi sekitar 94 dari setiap 100 mahasiswa yang benar-benar Dropout pada data uji. Recall yang tinggi penting untuk mengurangi mahasiswa berisiko yang terlewat dari proses identifikasi awal.

2. **Precision sebesar 0,6777 (67,77%)**  
   Dari seluruh mahasiswa yang diprediksi Dropout, sekitar 68 dari setiap 100 mahasiswa benar-benar berstatus Dropout pada data uji. Sebagian prediksi positif lainnya merupakan False Positive sehingga perlu diverifikasi melalui asesmen.

3. **F1-Score sebesar 0,7876 (78,76%)**  
   Nilai ini menggambarkan keseimbangan antara precision dan recall pada kelas Dropout.

4. **ROC-AUC sebesar 0,9441**  
   Nilai ini menunjukkan kemampuan model dalam membedakan kelas Dropout dan Graduate berdasarkan skor probabilitas prediksi.

5. **PR-AUC sebesar 0,9358**  
   Nilai ini menggambarkan hubungan precision dan recall pada berbagai threshold dan relevan untuk fokus identifikasi kelas Dropout.

### Pemilihan Threshold dan Confusion Matrix

Threshold sebesar **0,25** dipilih menggunakan prediksi *out-of-fold* pada data training. Proses pemilihan menargetkan recall minimal 0,90, kemudian memilih F1 tertinggi di antara threshold yang memenuhi target. Dengan demikian, pemilihan threshold tidak menggunakan data uji.

Confusion matrix pada data uji:

| Kondisi | Jumlah |
|---|---:|
| True Negative (TN) | 315 |
| False Positive (FP) | 127 |
| False Negative (FN) | 17 |
| True Positive (TP) | 267 |

Interpretasi dalam konteks institusi:

- **True Positive (267):** mahasiswa yang benar-benar Dropout dan berhasil dideteksi model.
- **True Negative (315):** mahasiswa Graduate yang berhasil dikenali sebagai bukan Dropout.
- **False Positive (127):** mahasiswa Graduate yang diprediksi berisiko Dropout. Kelompok ini dapat menerima asesmen tambahan yang ternyata tidak diperlukan.
- **False Negative (17):** mahasiswa yang sebenarnya Dropout tetapi tidak terdeteksi model. Kelompok ini berpotensi terlewat dari pendampingan.

False Negative perlu mendapat perhatian karena tujuan model adalah membantu institusi mengidentifikasi mahasiswa yang membutuhkan dukungan. Namun, False Positive juga perlu diperhatikan agar intervensi tetap proporsional dan tidak memberikan label negatif kepada mahasiswa.

### Perbandingan Performa Training dan Testing

Perbandingan performa digunakan untuk melihat kemampuan generalisasi model. Hasil notebook menunjukkan:

| Metrik | Training | Testing |
|---|---:|---:|
| F1-Score Dropout | 0,8627 | 0,7876 |
| PR-AUC | 0,9717 | 0,9358 |

Nilai training lebih tinggi daripada testing. Perbedaan tersebut menunjukkan adanya penurunan performa pada data yang tidak digunakan untuk pelatihan. Oleh karena itu, model tetap perlu dipantau dan dievaluasi pada data baru secara berkala.

### Feature Importance

Berdasarkan *permutation importance* pada fitur asli, fitur yang paling berkontribusi terhadap prediksi model adalah:

`Curricular_units_1st_sem_approved`

dengan nilai importance sebesar **0,181**.

Temuan ini sejalan dengan hasil EDA yang menunjukkan median jumlah unit mata kuliah yang lulus pada semester pertama sebesar 2 pada mahasiswa Dropout dan 6 pada mahasiswa Graduate.

Hal tersebut menunjukkan bahwa performa akademik semester pertama merupakan salah satu informasi penting dalam prediksi risiko dropout. Namun, permutation importance menunjukkan kontribusi fitur terhadap performa prediksi, bukan bukti bahwa fitur tersebut menyebabkan dropout.

### Prediksi Mahasiswa Enrolled

Setelah evaluasi, pipeline di-fit ulang menggunakan seluruh data berlabel Dropout dan Graduate untuk kebutuhan deployment. Model kemudian digunakan untuk memperkirakan risiko 794 mahasiswa Enrolled yang tidak dilibatkan dalam pelatihan.

Distribusi prediksi berdasarkan output notebook terbaru:

| Kategori Risiko | Jumlah | Persentase |
|---|---:|---:|
| Rendah | 325 | 40,9% |
| Sedang | 237 | 29,8% |
| Tinggi | 232 | 29,2% |
| **Total** | **794** | **100%** |

Sebanyak 232 mahasiswa berada pada kategori risiko tinggi dan dapat menjadi prioritas awal asesmen atau pendampingan. Hasil ini merupakan prediksi masa depan, bukan status akhir mahasiswa. Karena label aktual Enrolled belum tersedia, metrik evaluasi klasifikasi untuk kelompok ini belum dapat dihitung.

### Batasan Model

Beberapa batasan yang perlu diperhatikan:

1. Evaluasi dilakukan pada data uji sebanyak 726 mahasiswa, sehingga hasilnya belum tentu mewakili seluruh kondisi mahasiswa pada periode berikutnya.
2. Mahasiswa Enrolled belum memiliki status akhir sehingga hasil prediksinya belum dapat diverifikasi dengan label aktual.
3. Model menggunakan informasi hingga akhir semester pertama. Dengan demikian, prediksi membutuhkan data akademik semester pertama dan bukan hanya data pendaftaran.
4. Hasil prediksi merupakan estimasi probabilitas dan tidak dapat dijadikan keputusan otomatis untuk menentukan kelanjutan studi mahasiswa.
5. Performa model dapat berubah mengikuti karakteristik mahasiswa dan kebijakan akademik. Evaluasi serta pembaruan model perlu dilakukan secara berkala.
6. Pipeline yang digunakan untuk deployment di-fit ulang menggunakan seluruh data Dropout dan Graduate. Skor pada data pelatihan ulang tersebut bukan evaluasi independen; hasil generalisasi tetap mengacu pada evaluasi holdout test.
7. Artefak model harus dijalankan menggunakan versi library yang kompatibel dengan versi saat artefak disimpan.

---

## Conclusion

Berdasarkan analisis terhadap 4.424 mahasiswa Jaya Jaya Institut, diperoleh kesimpulan untuk menjawab permasalahan bisnis sebagai berikut.

1. **Kondisi status akademik mahasiswa**  
   Sebanyak 1.421 mahasiswa (32,12%) berstatus Dropout, 2.209 mahasiswa (49,93%) Graduate, dan 794 mahasiswa (17,95%) Enrolled. Informasi ini menunjukkan bahwa dropout merupakan permasalahan yang perlu mendapat perhatian institusi. Dashboard dapat digunakan untuk memantau distribusi status tersebut.

2. **Faktor yang berkaitan dengan dropout**  
   Hasil EDA menunjukkan adanya perbedaan karakteristik akademik dan finansial antara mahasiswa Dropout dan Graduate. Median jumlah unit mata kuliah yang lulus pada semester pertama adalah 2 pada kelompok Dropout dan 6 pada kelompok Graduate. Pada analisis finansial, proporsi dropout pada kelompok dengan pembayaran biaya kuliah belum tepat waktu mencapai 94,03%, sedangkan kelompok dengan pembayaran tepat waktu sebesar 30,66%. Kelompok dengan tunggakan memiliki proporsi dropout 75,54%, sedangkan kelompok tanpa tunggakan 34,47%. Temuan ini merupakan hubungan/asosiasi pada data, bukan bukti sebab-akibat.

3. **Program studi dengan proporsi dropout relatif tinggi**  
   Pada program studi dengan sampel minimal 30 mahasiswa, Informatics Engineering memiliki proporsi dropout sebesar 86,79% dengan 106 mahasiswa. Equinculture memiliki proporsi 65,00% dengan 120 mahasiswa, sedangkan Management (evening attendance) sebesar 63,55% dengan 214 mahasiswa. Informasi tersebut dapat menjadi bahan evaluasi program studi dengan tetap mempertimbangkan jumlah sampel dan konteks masing-masing kelompok.

4. **Identifikasi dini mahasiswa berisiko dropout**  
   Random Forest dipilih berdasarkan validasi silang dengan Mean CV PR-AUC sebesar 0,91973 dan standar deviasi 0,009079. Pada data uji sebanyak 726 mahasiswa, model memperoleh recall Dropout 94,01%, precision 67,77%, F1-Score 78,76%, ROC-AUC 0,9441, dan PR-AUC 0,9358 dengan threshold 0,25. Hasil ini menunjukkan kemampuan model dalam mendeteksi sebagian besar mahasiswa Dropout pada data uji, meskipun masih terdapat False Positive dan False Negative.

5. **Pemanfaatan hasil analisis untuk mendukung keputusan**  
   Prediksi terhadap 794 mahasiswa Enrolled menghasilkan 325 mahasiswa berisiko rendah, 237 sedang, dan 232 tinggi. Kelompok risiko tinggi dapat diprioritaskan untuk asesmen lebih lanjut. Prototype Streamlit menyediakan input delapan fitur dan menampilkan probabilitas, kategori risiko, indikasi threshold, serta rekomendasi tindak lanjut. Dashboard dan prototype dapat membantu institusi menyusun prioritas pemantauan dan pendampingan, tetapi hasilnya tetap harus diverifikasi oleh pihak terkait dan tidak menjadi keputusan akademik otomatis.

### Rekomendasi Action Items

1. **Memprioritaskan asesmen mahasiswa berisiko tinggi.**  
   Lakukan peninjauan personal terhadap 232 mahasiswa Enrolled yang masuk kategori risiko tinggi. Gunakan hasil prediksi sebagai daftar awal, kemudian verifikasi kondisi akademik dan kebutuhan mahasiswa melalui dosen wali atau tim kemahasiswaan.

2. **Memperkuat pemantauan performa akademik semester pertama.**  
   Pantau jumlah unit mata kuliah yang berhasil diselesaikan dan nilai semester pertama. Mahasiswa dengan capaian akademik rendah dapat ditawari konsultasi atau dukungan belajar lebih awal.

3. **Menyediakan dukungan finansial yang sesuai kebutuhan.**  
   Tinjau kondisi pembayaran dan tunggakan mahasiswa. Institusi dapat menawarkan konsultasi administrasi, informasi bantuan biaya, atau mekanisme pendampingan sesuai kebijakan yang berlaku.

4. **Melakukan evaluasi pada program studi dengan proporsi dropout relatif tinggi.**  
   Gunakan hasil dashboard untuk meninjau kebutuhan dukungan pada program studi seperti Informatics Engineering dan Equinculture. Evaluasi perlu mempertimbangkan jumlah sampel dan karakteristik mahasiswa, bukan hanya persentase dropout.

5. **Memperbarui dashboard dan memantau performa model secara berkala.**  
   Pastikan dashboard menggunakan file hasil prediksi terbaru agar angka distribusi risiko konsisten dengan notebook. Evaluasi kembali model menggunakan data mahasiswa dari periode berikutnya dan sesuaikan threshold dengan kapasitas pendampingan institusi.

6. **Menggunakan prediksi sebagai alat bantu, bukan keputusan otomatis.**  
   Setiap hasil prediksi perlu ditinjau bersama informasi aktual mahasiswa. Hindari pemberian label atau keputusan akademik hanya berdasarkan probabilitas model.

---

**Catatan sebelum submission:**
- Ganti `USERNAME` dan `REPOSITORY` dengan alamat repository GitHub yang sebenarnya.
- Masukkan URL publik Looker Studio dan Streamlit Community Cloud setelah keduanya dapat diakses.
- Perbarui `students_dashboard.csv` dari output notebook terbaru agar distribusi risiko menjadi 325/237/232.
- Tambahkan screenshot dashboard versi terbaru sebagai `assets/dashboard.png`. Screenshot dashboard yang saat ini dilampirkan masih memperlihatkan distribusi berbeda.
- Pastikan `requirements.txt` mencantumkan versi library yang kompatibel dengan artefak model.
- Pastikan aplikasi memeriksa kesesuaian `model.feature_names_in_` dengan delapan fitur input sebelum submission.
