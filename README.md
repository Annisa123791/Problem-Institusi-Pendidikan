# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan yang menghadapi
tantangan dalam mempertahankan mahasiswa agar dapat menyelesaikan
pendidikan hingga lulus. Salah satu permasalahan yang perlu mendapatkan
perhatian adalah tingginya jumlah mahasiswa yang mengalami *dropout*
sebelum menyelesaikan masa studinya.

Berdasarkan dataset yang dianalisis, terdapat 4.424 mahasiswa dengan
rincian 1.421 mahasiswa berstatus *Dropout*, 2.209 mahasiswa berstatus
*Graduate*, dan 794 mahasiswa berstatus *Enrolled*. Jumlah mahasiswa
yang mengalami *dropout* mencapai 32,12% dari keseluruhan data.

Permasalahan tersebut dapat berdampak pada keberhasilan akademik
mahasiswa maupun keberlangsungan institusi. Oleh karena itu, diperlukan
pemanfaatan data untuk memahami karakteristik mahasiswa,
mengidentifikasi faktor-faktor yang berkaitan dengan *dropout*, serta
membangun sistem yang dapat membantu institusi melakukan deteksi dini
terhadap mahasiswa yang berpotensi berhenti studi.

Pada proyek ini dilakukan analisis data menggunakan pendekatan Data
Science dan Machine Learning. Hasil analisis disajikan melalui dashboard
interaktif menggunakan Looker Studio dan prototipe sistem prediksi
risiko *dropout* menggunakan Streamlit.

### Permasalahan Bisnis

Permasalahan bisnis yang ingin diselesaikan dalam proyek ini adalah:

1.  **Tingginya jumlah mahasiswa yang mengalami dropout.** Jaya Jaya
    Institut perlu mengetahui distribusi status mahasiswa, baik yang
    berhasil lulus, mengalami *dropout*, maupun yang masih berstatus
    *Enrolled*.
2.  **Belum teridentifikasinya faktor-faktor yang berkaitan dengan
    dropout.** Institusi perlu memahami keterkaitan kondisi finansial,
    performa akademik, karakteristik demografis, program studi, dan
    jalur pendaftaran dengan status akhir mahasiswa.
3.  **Belum optimalnya deteksi dini mahasiswa berisiko dropout.**
    Institusi membutuhkan pendekatan berbasis data untuk
    mengidentifikasi mahasiswa yang berpotensi mengalami *dropout* agar
    pendampingan dapat dilakukan lebih awal.
4.  **Belum optimalnya pemantauan kondisi dan performa mahasiswa.**
    Dibutuhkan dashboard yang informatif untuk membantu pihak institusi
    memantau kondisi mahasiswa dan menentukan prioritas program
    pendampingan.

### Cakupan Proyek

Cakupan pekerjaan dalam proyek ini meliputi:

1.  **Data Understanding:** Memahami struktur dataset, jumlah data, tipe
    atribut, distribusi status mahasiswa, serta kualitas data.
2.  **Exploratory Data Analysis (EDA):** Menganalisis karakteristik
    mahasiswa berdasarkan faktor akademik, finansial, demografis,
    program studi, dan jalur pendaftaran.
3.  **Statistical Analysis:** Melakukan pengujian Chi-Square untuk
    atribut kategorikal dan Mann--Whitney U untuk atribut numerik, serta
    koreksi Holm untuk pengujian hipotesis berganda.
4.  **Data Preparation:** Melakukan pemilihan fitur, pemisahan data
    training dan testing, serta preprocessing menggunakan One-Hot
    Encoding dan StandardScaler.
5.  **Machine Learning Modeling:** Membangun dan membandingkan algoritma
    Logistic Regression dan Random Forest menggunakan Stratified 5-Fold
    Cross-Validation serta optimasi parameter.
6.  **Model Evaluation:** Mengevaluasi model menggunakan Accuracy,
    Precision, Recall, F1-Score, ROC-AUC, PR-AUC, dan Confusion Matrix.
7.  **Business Dashboard:** Membuat dashboard interaktif menggunakan
    Looker Studio untuk memantau distribusi status mahasiswa dan
    faktor-faktor yang berkaitan dengan *dropout*.
8.  **Machine Learning Prototype:** Mengembangkan aplikasi prediksi
    risiko *dropout* menggunakan Streamlit dengan model Random Forest
    yang telah dilatih.

Dalam proses pemodelan, digunakan delapan fitur yang tersedia hingga
akhir semester pertama, yaitu `Course`, `Tuition_fees_up_to_date`,
`Debtor`, `Scholarship_holder`, `Age_at_enrollment`, `Admission_grade`,
`Curricular_units_1st_sem_approved`, dan
`Curricular_units_1st_sem_grade`.

Data dengan status akhir *Dropout* dan *Graduate* digunakan untuk
pelatihan dan pengujian model. Sementara itu, data *Enrolled* dipisahkan
untuk proses prediksi karena status akhir mahasiswa tersebut belum
diketahui.

### Persiapan

Dataset yang digunakan adalah **Jaya Jaya Institut Students’
Performance** dari repositori dataset Dicoding.

Dataset: 
[Jaya Jaya Institut Students Performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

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
Looker Studio untuk membantu Jaya Jaya Institut memantau kondisi
mahasiswa, memahami faktor-faktor yang berkaitan dengan *dropout*, serta
menentukan prioritas pendampingan berdasarkan hasil analisis data.

Dashboard dapat diakses melalui tautan berikut:

[Dashboard Jaya Jaya Institut - Looker Studio](https://datastudio.google.com/reporting/343e3dcb-5db7-4aad-a46d-33ed28eafa9c)

### Komponen Dashboard dan Insight

**1. Ringkasan Status Mahasiswa**

Bagian ini menampilkan indikator utama berupa total mahasiswa serta
jumlah mahasiswa berdasarkan status Graduate, Dropout, dan Enrolled.

  Status Mahasiswa        Jumlah   Persentase
  ------------------ ----------- ------------
  Graduate                 2.209       49,93%
  Dropout                  1.421       32,12%
  Enrolled                   794       17,95%
  **Total**            **4.424**     **100%**

Sebanyak 32,12% mahasiswa mengalami *dropout*. Kondisi ini menunjukkan
perlunya perhatian institusi terhadap upaya peningkatan retensi
mahasiswa.

**2. Analisis Dropout Berdasarkan Kondisi Finansial**

Visualisasi ini membandingkan proporsi dropout berdasarkan ketepatan
pembayaran biaya kuliah, status tunggakan, dan kepemilikan beasiswa.

Beberapa temuan yang diperoleh:

-   Mahasiswa dengan pembayaran biaya kuliah belum tepat waktu memiliki
    proporsi dropout sebesar 94,03%, sedangkan mahasiswa dengan
    pembayaran tepat waktu sebesar 30,66%.
-   Mahasiswa yang memiliki tunggakan memiliki proporsi dropout sebesar
    75,54%, sedangkan mahasiswa tanpa tunggakan sebesar 34,47%.
-   Mahasiswa yang tidak menerima beasiswa memiliki proporsi dropout
    sebesar 48,37%, sedangkan penerima beasiswa sebesar 13,83%.

Temuan ini dapat digunakan sebagai dasar untuk mengevaluasi dukungan
finansial dan program bantuan pendidikan bagi mahasiswa.

**3. Analisis Dropout Berdasarkan Program Studi**

Visualisasi ini memperlihatkan perbandingan proporsi dropout pada setiap
program studi.

Beberapa program studi dengan proporsi dropout tinggi adalah:

  Program Studi                       Dropout Rate
  --------------------------------- --------------
  Biofuel Production Technologies           88,89%
  Informatics Engineering                   86,79%
  Equinculture                              65,00%
  Management (evening attendance)           63,55%

Informasi tersebut dapat membantu institusi menentukan program studi
yang perlu mendapatkan evaluasi dan pendampingan akademik lebih lanjut.

**4. Analisis Performa Akademik**

Visualisasi ini membandingkan rata-rata jumlah unit mata kuliah yang
disetujui mahasiswa berdasarkan status akhir pada semester pertama dan
kedua.

  Status       Semester 1   Semester 2
  ---------- ------------ ------------
  Dropout            2,55         1,94
  Graduate           6,23         6,18

Mahasiswa yang mengalami dropout memiliki rata-rata jumlah unit mata
kuliah yang disetujui lebih rendah dibandingkan mahasiswa yang berhasil
lulus. Performa akademik semester awal dapat menjadi salah satu
indikator untuk menentukan kebutuhan pendampingan.

**5. Analisis Berdasarkan Kelompok Usia**

Visualisasi ini menunjukkan proporsi dropout berdasarkan kelompok usia
mahasiswa saat mendaftar.

Kelompok usia 26--30 tahun memiliki proporsi dropout sebesar 70,25%,
sedangkan kelompok usia di atas 30 tahun sebesar 61,42%. Informasi ini
dapat menjadi bahan pertimbangan dalam menyusun dukungan akademik yang
sesuai dengan karakteristik mahasiswa.

**6. Analisis Berdasarkan Nilai Penerimaan**

Visualisasi ini membandingkan proporsi dropout berdasarkan kelompok
nilai penerimaan mahasiswa.

-   Nilai rendah (di bawah 110): 60,36%.
-   Nilai menengah (110--130): 39,93%.
-   Nilai tinggi (di atas 130): 32,57%.

Kelompok mahasiswa dengan nilai penerimaan rendah menunjukkan proporsi
dropout yang lebih tinggi dibandingkan kelompok lainnya.

**7. Monitoring Risiko Mahasiswa Enrolled**

Bagian ini menampilkan hasil prediksi risiko dropout terhadap 794
mahasiswa yang masih berstatus Enrolled. Data tersebut tidak digunakan
dalam pelatihan model karena status akhir mahasiswa belum diketahui.

Hasil pengelompokan risiko berdasarkan probabilitas prediksi adalah:

  Kategori Risiko     Jumlah Mahasiswa   Persentase
  ----------------- ------------------ ------------
  Rendah                           327       41,18%
  Sedang                           226       28,46%
  Tinggi                           241       30,35%
  **Total**                    **794**     **100%**

Sebanyak 241 mahasiswa termasuk kategori risiko tinggi. Kelompok ini
dapat menjadi prioritas awal untuk mendapatkan asesmen dan pendampingan
dari pihak institusi.

Kategori risiko menggunakan batas probabilitas berikut:

-   Rendah: probabilitas ≤ 0,40.
-   Sedang: probabilitas \> 0,40 sampai dengan 0,70.
-   Tinggi: probabilitas \> 0,70.

Hasil prediksi merupakan indikasi risiko berdasarkan model dan bukan
keputusan otomatis mengenai status akademik mahasiswa.

### Filter Dashboard

Untuk mempermudah analisis berdasarkan kelompok mahasiswa, dashboard
perlu menyediakan kontrol filter yang memungkinkan pengguna menyaring
data berdasarkan:

-   **Program Studi:** untuk melihat kondisi dan proporsi dropout pada
    program studi tertentu.
-   **Mode Perkuliahan:** untuk membandingkan kondisi mahasiswa
    berdasarkan waktu perkuliahan, seperti daytime dan evening.

Filter tersebut membantu pihak institusi melakukan eksplorasi data
secara lebih terarah tanpa harus melihat keseluruhan data sekaligus.

## Menjalankan Sistem Machine Learning

Prototipe sistem Machine Learning dikembangkan menggunakan Streamlit
untuk membantu pihak Jaya Jaya Institut melakukan identifikasi awal
terhadap mahasiswa yang berpotensi mengalami *dropout*.

### Model Machine Learning

Model yang digunakan adalah **Random Forest Classifier**. Pemilihan
model dilakukan melalui perbandingan dengan Logistic Regression
menggunakan Stratified 5-Fold Cross-Validation dengan metrik utama
PR-AUC (*Average Precision*).

Hasil perbandingan model:

  Model                   Mean CV PR-AUC   Std CV PR-AUC
  --------------------- ---------------- ---------------
  Random Forest                 0,920227        0,010307
  Logistic Regression           0,905500        0,005296

Random Forest dipilih karena menghasilkan nilai rata-rata PR-AUC
cross-validation yang lebih tinggi dibandingkan Logistic Regression.

### Hasil Evaluasi Model

Model dievaluasi menggunakan data testing sebanyak 726 mahasiswa dengan
threshold klasifikasi sebesar 0,25.

Hasil evaluasi model:

  Metrik                   Nilai
  --------------------- --------
  Accuracy                79,89%
  Precision (Dropout)     67,25%
  Recall (Dropout)        94,72%
  F1-Score (Dropout)      78,65%
  ROC-AUC                 94,51%
  PR-AUC                  93,71%

Nilai Recall sebesar 94,72% menunjukkan bahwa model mampu mendeteksi
sebagian besar mahasiswa yang benar-benar mengalami *dropout* pada data
testing. Namun, Precision sebesar 67,25% menunjukkan masih terdapat
mahasiswa yang diprediksi berisiko *dropout* tetapi sebenarnya berstatus
*Graduate*. Oleh karena itu, hasil prediksi perlu diverifikasi sebelum
digunakan sebagai dasar pendampingan.

### Fitur Input Aplikasi

Aplikasi menggunakan delapan fitur yang sama dengan fitur pada pipeline
model:

1.  Program studi.
2.  Status pembayaran biaya kuliah.
3.  Status tunggakan.
4.  Status penerima beasiswa.
5.  Usia saat mendaftar.
6.  Nilai penerimaan.
7.  Jumlah unit mata kuliah yang disetujui pada semester pertama.
8.  Rata-rata nilai semester pertama.

Pengguna dapat memasukkan data mahasiswa melalui formulir yang tersedia.
Selanjutnya, aplikasi akan menampilkan probabilitas *dropout*, kategori
risiko, indikasi klasifikasi berdasarkan threshold model, serta
rekomendasi tindak lanjut.

Kategori risiko mengikuti konfigurasi pada aplikasi:

-   Rendah: probabilitas ≤ 0,40.
-   Sedang: probabilitas \> 0,40 sampai dengan 0,70.
-   Tinggi: probabilitas \> 0,70.

Kategori risiko berbeda dengan keputusan klasifikasi model. Klasifikasi
*Dropout* menggunakan threshold 0,25, sedangkan kategori risiko
menggunakan batas 0,40 dan 0,70.

### Link Prototype Streamlit

Deploy Platform [Streamlit App](https://problem-institusi-pendidikan.streamlit.app/)

### Keterbatasan Model

Meskipun model Random Forest mampu menghasilkan performa yang baik dalam
mendeteksi mahasiswa yang berpotensi mengalami dropout, terdapat
beberapa keterbatasan yang perlu diperhatikan sebelum model diterapkan
sebagai dasar pengambilan keputusan institusi.

1.  **Ukuran data pengujian terbatas.** Evaluasi model dilakukan
    menggunakan 726 data testing yang berasal dari dataset yang
    tersedia. Hasil pengujian tersebut belum tentu menggambarkan
    performa model pada seluruh populasi mahasiswa atau periode akademik
    yang berbeda.

2.  **Status mahasiswa Enrolled belum diketahui.** Sebanyak 794
    mahasiswa yang masih berstatus Enrolled digunakan sebagai data
    prediksi, bukan data pelatihan maupun pengujian. Oleh karena itu,
    hasil prediksi risiko terhadap kelompok tersebut belum dapat
    dibandingkan dengan status akhir yang sebenarnya.

3.  **Ketergantungan pada ketersediaan fitur.** Model menggunakan
    delapan fitur yang tersedia hingga akhir semester pertama, termasuk
    informasi akademik semester pertama. Dengan demikian, model belum
    dapat digunakan sepenuhnya pada saat proses penerimaan mahasiswa
    apabila informasi semester pertama belum tersedia.

4.  **Adanya kemungkinan kesalahan prediksi.** Nilai Precision kelas
    Dropout sebesar 67,25% menunjukkan bahwa masih terdapat prediksi
    dropout yang tidak sesuai dengan status aktual mahasiswa. Oleh
    karena itu, hasil prediksi perlu ditindaklanjuti melalui pemeriksaan
    dan asesmen langsung.

5.  **Perubahan karakteristik data.** Perubahan kondisi mahasiswa,
    kebijakan akademik, sistem pembayaran, maupun karakteristik
    penerimaan pada periode berikutnya dapat memengaruhi performa model.
    Model perlu dievaluasi kembali secara berkala menggunakan data
    terbaru.

6.  **Hasil prediksi bukan keputusan otomatis.** Kategori risiko yang
    dihasilkan model hanya berfungsi sebagai alat bantu untuk menentukan
    prioritas pendampingan. Keputusan terkait mahasiswa tetap harus
    mempertimbangkan hasil komunikasi, asesmen, dan kebijakan institusi.

## Conclusion

Berdasarkan hasil analisis terhadap 4.424 data mahasiswa Jaya Jaya
Institut, diketahui bahwa sebanyak 1.421 mahasiswa atau 32,12% mengalami
*dropout*, 2.209 mahasiswa atau 49,93% berhasil menyelesaikan
pendidikan, dan 794 mahasiswa atau 17,95% masih berstatus *Enrolled*.

Hasil analisis menunjukkan beberapa karakteristik yang berkaitan dengan
status *dropout*. Dari sisi finansial, mahasiswa dengan pembayaran biaya
kuliah belum tepat waktu memiliki proporsi *dropout* sebesar 94,03%,
sedangkan mahasiswa dengan pembayaran tepat waktu sebesar 30,66%.
Mahasiswa yang memiliki tunggakan juga menunjukkan proporsi *dropout*
sebesar 75,54%.

Dari sisi akademik, rata-rata jumlah unit mata kuliah yang disetujui
mahasiswa *Dropout* pada semester pertama adalah 2,55, sedangkan
mahasiswa *Graduate* mencapai 6,23. Selain itu, terdapat beberapa
program studi dengan proporsi *dropout* tinggi, seperti Biofuel
Production Technologies sebesar 88,89% dan Informatics Engineering
sebesar 86,79%.

Pada proses Machine Learning, Random Forest dipilih sebagai model
terbaik berdasarkan hasil Stratified 5-Fold Cross-Validation dengan Mean
PR-AUC sebesar 0,920227. Pada data testing, model memperoleh Recall
sebesar 94,72%, Precision sebesar 67,25%, F1-Score sebesar 78,65%,
ROC-AUC sebesar 94,51%, dan PR-AUC sebesar 93,71%.

Model juga diterapkan pada 794 mahasiswa yang masih berstatus
*Enrolled*. Hasil prediksi menunjukkan 327 mahasiswa berada pada
kategori risiko rendah, 226 mahasiswa pada kategori risiko sedang, dan
241 mahasiswa pada kategori risiko tinggi.

Dengan adanya dashboard Looker Studio dan prototipe prediksi berbasis
Streamlit, Jaya Jaya Institut dapat memanfaatkan informasi berbasis data
untuk memantau kondisi mahasiswa, mengidentifikasi kelompok yang
membutuhkan perhatian, serta menentukan prioritas pendampingan. Namun,
hasil prediksi tetap perlu ditindaklanjuti melalui verifikasi dan
asesmen langsung oleh pihak institusi.

> [!NOTE]
> Video singkat penjelasan business dashboard dan kesimpulan proyek dapat dilihat melalui [YouTube](https://youtu.be/sv231gz2bVI)

### Rekomendasi Action Items

Berdasarkan hasil analisis data, dashboard, dan pemodelan Machine
Learning, terdapat beberapa tindakan yang direkomendasikan kepada Jaya
Jaya Institut untuk membantu mengurangi risiko dropout dan meningkatkan
retensi mahasiswa.

**1. Membuat Program Pendampingan Finansial bagi Mahasiswa dengan
Tunggakan**

**Temuan:** Mahasiswa dengan pembayaran biaya kuliah belum tepat waktu
memiliki proporsi dropout sebesar 94,03%. Mahasiswa yang memiliki
tunggakan juga menunjukkan proporsi dropout sebesar 75,54%.

**Tindakan:** Institusi perlu mengidentifikasi mahasiswa yang mengalami
tunggakan, menyediakan konsultasi keuangan, memberikan informasi
mengenai skema pembayaran bertahap, serta mengevaluasi kemungkinan
pemberian keringanan biaya pendidikan bagi mahasiswa yang memenuhi
persyaratan.

-   **PIC:** Bagian Keuangan dan Bagian Kemahasiswaan.
-   **Waktu pelaksanaan:** Pada awal setiap semester dan pemantauan
    setiap bulan.
-   **Indikator keberhasilan:** Berkurangnya jumlah mahasiswa dengan
    tunggakan serta menurunnya proporsi dropout pada kelompok mahasiswa
    yang mendapatkan pendampingan dibandingkan periode sebelumnya.

**2. Mengevaluasi dan Memperluas Program Beasiswa**

**Temuan:** Mahasiswa yang tidak menerima beasiswa memiliki proporsi
dropout sebesar 48,37%, sedangkan mahasiswa penerima beasiswa sebesar
13,83%.

**Tindakan:** Institusi perlu mengevaluasi mekanisme pemberian beasiswa,
meningkatkan sosialisasi program bantuan pendidikan, dan
mengidentifikasi mahasiswa yang memiliki kendala finansial tetapi belum
memperoleh bantuan.

-   **PIC:** Bagian Kemahasiswaan dan Pengelola Program Beasiswa.
-   **Waktu pelaksanaan:** Setiap periode penerimaan beasiswa dan
    evaluasi pada akhir semester.
-   **Indikator keberhasilan:** Meningkatnya jumlah mahasiswa yang
    memperoleh bantuan sesuai kriteria serta menurunnya proporsi dropout
    pada kelompok sasaran.

**3. Mengadakan Pendampingan Akademik Sejak Semester Pertama**

**Temuan:** Rata-rata jumlah unit mata kuliah yang disetujui mahasiswa
Dropout pada semester pertama adalah 2,55, sedangkan mahasiswa Graduate
mencapai 6,23.

**Tindakan:** Program studi dan dosen wali perlu melakukan pemantauan
hasil akademik secara berkala, memberikan konsultasi kepada mahasiswa
dengan capaian akademik rendah, serta menyediakan program tutoring atau
pembelajaran tambahan.

-   **PIC:** Ketua Program Studi, Dosen Wali, dan Bagian Akademik.
-   **Waktu pelaksanaan:** Pemantauan setiap bulan dan evaluasi pada
    akhir semester.
-   **Indikator keberhasilan:** Meningkatnya rata-rata jumlah unit mata
    kuliah yang berhasil diselesaikan dan menurunnya proporsi dropout
    pada kelompok mahasiswa yang mendapatkan pendampingan.

**4. Melakukan Evaluasi pada Program Studi dengan Proporsi Dropout
Tinggi**

**Temuan:** Biofuel Production Technologies memiliki proporsi dropout
sebesar 88,89%, sedangkan Informatics Engineering sebesar 86,79%.

**Tindakan:** Institusi perlu melakukan evaluasi terhadap proses
pembelajaran, beban akademik, metode pengajaran, fasilitas pendukung,
serta kebutuhan pendampingan mahasiswa pada program studi yang memiliki
proporsi dropout tinggi.

-   **PIC:** Ketua Program Studi, Dekan, dan Bagian Akademik.
-   **Waktu pelaksanaan:** Evaluasi pada akhir setiap semester.
-   **Indikator keberhasilan:** Tersusunnya rencana perbaikan program
    studi dan menurunnya proporsi dropout pada periode akademik
    berikutnya.

**5. Melakukan Intervensi Dini terhadap Mahasiswa Enrolled dengan Risiko
Tinggi**

**Temuan:** Hasil prediksi model terhadap 794 mahasiswa Enrolled
menunjukkan 241 mahasiswa berada pada kategori risiko tinggi.

**Tindakan:** Institusi dapat menggunakan hasil prediksi sebagai daftar
prioritas untuk melakukan asesmen individual. Mahasiswa yang
teridentifikasi berisiko tinggi perlu dihubungi oleh dosen wali atau
bagian kemahasiswaan untuk mengetahui kendala akademik, finansial,
maupun faktor lainnya yang dapat memengaruhi keberlanjutan studi.

-   **PIC:** Bagian Kemahasiswaan, Dosen Wali, dan Program Studi.
-   **Waktu pelaksanaan:** Segera setelah hasil prediksi tersedia,
    dilanjutkan dengan pemantauan setiap bulan.
-   **Indikator keberhasilan:** Seluruh mahasiswa dalam daftar prioritas
    mendapatkan tindak lanjut dan asesmen, serta meningkatnya jumlah
    mahasiswa yang dapat melanjutkan studi pada periode berikutnya.

**6. Melakukan Monitoring dan Evaluasi Model Machine Learning secara
Berkala**

**Temuan:** Model Random Forest memperoleh Recall sebesar 94,72% dan
PR-AUC sebesar 93,71% pada data testing. Namun, performa model dapat
berubah apabila karakteristik mahasiswa pada periode berikutnya berbeda
dari data pelatihan.

**Tindakan:** Institusi perlu melakukan evaluasi performa model
menggunakan data akademik terbaru, membandingkan hasil prediksi dengan
status aktual mahasiswa setelah tersedia, serta melakukan pelatihan
ulang apabila ditemukan penurunan performa.

-   **PIC:** Tim Data Analyst dan Tim IT.
-   **Waktu pelaksanaan:** Setiap akhir semester atau setelah data
    status akademik terbaru tersedia.
-   **Indikator keberhasilan:** Tersedianya laporan evaluasi model
    secara berkala, terukurnya perubahan performa model, dan
    terpeliharanya kemampuan model dalam mendeteksi mahasiswa yang
    berpotensi dropout.
