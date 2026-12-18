
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Student Retention Monitoring",
    page_icon="🎓",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "dropout_pipeline.joblib"

MODEL_FEATURES = [
    "Course",
    "Tuition_fees_up_to_date",
    "Debtor",
    "Scholarship_holder",
    "Age_at_enrollment",
    "Admission_grade",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_1st_sem_grade",
]

COURSES = {
    33: "Biofuel Production Technologies",
    171: "Animation and Multimedia Design",
    8014: "Social Service (evening attendance)",
    9003: "Agronomy",
    9070: "Communication Design",
    9085: "Veterinary Nursing",
    9119: "Informatics Engineering",
    9130: "Equinculture",
    9147: "Management",
    9238: "Social Service",
    9254: "Tourism",
    9500: "Nursing",
    9556: "Oral Hygiene",
    9670: "Advertising and Marketing Management",
    9773: "Journalism and Communication",
    9853: "Basic Education",
    9991: "Management (evening attendance)",
}

COURSE_LABELS = {label: code for code, label in COURSES.items()}

@st.cache_resource
def load_artifact():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Artefak model tidak ditemukan. Pastikan file ada di folder model/."
        )

    artifact = joblib.load(MODEL_PATH)

    required = {
        "model",
        "feature_columns",
        "threshold",
        "model_name",
        "risk_cutoffs",
    }

    if not isinstance(artifact, dict) or not required.issubset(artifact):
        raise ValueError("Format artefak model tidak sesuai dengan notebook.")

    # Validasi fitur pada artefak model
    artifact_features = list(artifact["feature_columns"])

    if artifact_features != MODEL_FEATURES:
        raise ValueError(
            "Urutan/nama fitur artefak berbeda dari form Streamlit. "
            "Jalankan ulang notebook dan salin artefak terbaru."
        )

    # Validasi feature_names_in_ sesuai instruksi reviewer
    fitted_model = artifact["model"]

    if not hasattr(fitted_model, "feature_names_in_"):
        raise ValueError(
            "Model tidak memiliki atribut feature_names_in_. "
            "Pastikan model dilatih menggunakan DataFrame dengan nama kolom."
        )

    model_features = list(fitted_model.feature_names_in_)

    if model_features != MODEL_FEATURES:
        raise ValueError(
            "Nama atau urutan fitur pada model berbeda dengan fitur aplikasi. "
            f"Fitur model: {model_features}. "
            f"Fitur aplikasi: {MODEL_FEATURES}."
        )

    return artifact

st.title("🎓 Student Retention Monitoring")

st.write(
    "Prototype ini membantu memperkirakan risiko dropout berdasarkan informasi "
    "mahasiswa yang tersedia hingga akhir semester pertama. Hasil prediksi "
    "merupakan bahan asesmen awal, bukan keputusan akademik otomatis."
)

try:
    artifact = load_artifact()

except Exception as exc:
    st.error(f"Tidak dapat memuat model: {exc}")
    st.info(
        "Gunakan versi scikit-learn yang sama dengan saat model disimpan "
        "(lihat requirements.txt), lalu jalankan ulang notebook jika diperlukan."
    )
    st.stop()

model = artifact["model"]
threshold = float(artifact["threshold"])
risk_cutoffs = artifact["risk_cutoffs"]

with st.sidebar:
    st.subheader("Informasi Model")
    st.write(f"**Model:** {artifact['model_name']}")
    st.write(f"**Threshold Dropout:** {threshold:.2f}")
    st.caption("Model dilatih pada data berstatus Dropout dan Graduate.")

st.subheader("Formulir Data Mahasiswa")

st.caption(
    "Masukkan data sesuai kondisi mahasiswa sampai akhir semester pertama."
)

with st.form("student_prediction_form"):

    c1, c2 = st.columns(2)

    with c1:
        course_label = st.selectbox(
            "Program Studi",
            list(COURSE_LABELS),
        )

        tuition_label = st.selectbox(
            "Status Pembayaran Biaya Kuliah",
            ["Lunas", "Belum lunas"],
        )

        debtor_label = st.selectbox(
            "Status Tunggakan",
            ["Tidak menunggak", "Menunggak"],
        )

        scholarship_label = st.selectbox(
            "Penerima Beasiswa",
            ["Ya", "Tidak"],
        )

        age = st.number_input(
            "Usia saat Mendaftar",
            min_value=17,
            max_value=70,
            value=20,
            step=1,
        )

    with c2:
        admission_grade = st.number_input(
            "Nilai Penerimaan",
            min_value=95.0,
            max_value=190.0,
            value=125.0,
            step=0.5,
        )

        approved_units = st.number_input(
            "Jumlah Unit Mata Kuliah Lulus Semester 1",
            min_value=0,
            max_value=26,
            value=5,
            step=1,
        )

        first_sem_grade = st.number_input(
            "Rata-rata Nilai Semester 1",
            min_value=0.0,
            max_value=18.875,
            value=10.0,
            step=0.125,
        )

    submitted = st.form_submit_button(
        "Prediksi Risiko Dropout",
        type="primary",
        use_container_width=True,
    )

if submitted:

    errors = []

    if approved_units == 0 and first_sem_grade > 0:
        errors.append(
            "Jumlah unit mata kuliah lulus adalah 0, sehingga periksa kembali "
            "rata-rata nilai semester pertama."
        )

    if approved_units > 0 and first_sem_grade == 0:
        errors.append(
            "Terdapat unit mata kuliah yang lulus, tetapi rata-rata nilai 0. "
            "Periksa kembali data yang dimasukkan."
        )

    if errors:
        for message in errors:
            st.error(message)

    else:
        row = pd.DataFrame(
            [[
                str(COURSE_LABELS[course_label]),
                str(1 if tuition_label == "Lunas" else 0),
                str(1 if debtor_label == "Menunggak" else 0),
                str(1 if scholarship_label == "Ya" else 0),
                int(age),
                float(admission_grade),
                int(approved_units),
                float(first_sem_grade),
            ]],
            columns=MODEL_FEATURES,
        )

        # Samakan nama dan urutan fitur dengan model
        row = row.reindex(
            columns=list(model.feature_names_in_)
        )

        # Prediksi probabilitas dropout
        probability = float(model.predict_proba(row)[0, 1])

        predicted_dropout = probability >= threshold

        # Kategorisasi risiko
        if probability <= float(risk_cutoffs["low_max"]):

            risk = "Rendah"
            color = "success"

            recommendation = (
                "Lanjutkan pemantauan akademik rutin dan pastikan mahasiswa "
                "tetap memperoleh informasi layanan kampus."
            )

        elif probability <= float(risk_cutoffs["medium_max"]):

            risk = "Sedang"
            color = "warning"

            recommendation = (
                "Tawarkan konsultasi dengan dosen wali untuk meninjau hambatan "
                "akademik maupun finansial."
            )

        else:

            risk = "Tinggi"
            color = "error"

            recommendation = (
                "Prioritaskan asesmen personal oleh dosen wali atau tim "
                "kemahasiswaan. Verifikasi kondisi mahasiswa sebelum menentukan "
                "bentuk bantuan."
            )

        st.divider()

        st.subheader("Hasil Prediksi")

        left, middle, right = st.columns(3)

        left.metric(
            "Probabilitas Dropout",
            f"{probability * 100:.2f}%",
        )

        middle.metric(
            "Kategori Risiko",
            risk,
        )

        right.metric(
            "Indikasi Model",
            "Terindikasi Dropout"
            if predicted_dropout
            else "Di bawah threshold",
        )

        if color == "success":
            st.success(f"Tingkat risiko: **{risk}**")

        elif color == "warning":
            st.warning(f"Tingkat risiko: **{risk}**")

        else:
            st.error(f"Tingkat risiko: **{risk}**")

        st.markdown("**Rekomendasi tindak lanjut**")

        st.write(recommendation)

        with st.expander("Ringkasan data yang dimasukkan"):

            summary = pd.DataFrame(
                {
                    "Informasi": [
                        "Program Studi",
                        "Status Pembayaran",
                        "Status Tunggakan",
                        "Penerima Beasiswa",
                        "Usia",
                        "Nilai Penerimaan",
                        "Unit Lulus Semester 1",
                        "Rata-rata Nilai Semester 1",
                    ],

                    "Nilai": [
                        course_label,
                        tuition_label,
                        debtor_label,
                        scholarship_label,
                        age,
                        admission_grade,
                        approved_units,
                        first_sem_grade,
                    ],
                }
            )

            st.dataframe(
                summary,
                hide_index=True,
                use_container_width=True,
            )

        st.caption(
            "Catatan: probabilitas adalah estimasi model. Kategori risiko "
            "menggunakan batas yang tersimpan pada konfigurasi notebook. "
            "Hasil harus diverifikasi manusia dan tidak boleh menjadi satu-satunya "
            "dasar keputusan terhadap mahasiswa."
        )
