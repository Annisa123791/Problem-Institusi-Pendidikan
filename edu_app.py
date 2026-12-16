from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Prediksi Risiko Dropout | Jaya Jaya Institut",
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

CAT_FEATURES = [
    "Course",
    "Tuition_fees_up_to_date",
    "Debtor",
    "Scholarship_holder",
]

COURSE_OPTIONS = {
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

@st.cache_resource
def load_artifact(model_path: str):
    return joblib.load(model_path)


def get_model_and_metadata(artifact):
    """Mendukung format artefak dictionary notebook dan pipeline langsung."""
    if isinstance(artifact, dict):
        model = artifact.get("model")
        feature_columns = artifact.get("feature_columns")
        threshold = artifact.get("threshold", 0.5)
        model_name = artifact.get("model_name", "Model tersimpan")
        risk_cutoffs = artifact.get(
            "risk_cutoffs", {"low_max": 0.40, "medium_max": 0.70}
        )
    else:
        model = artifact
        feature_columns = getattr(model, "feature_names_in_", None)
        threshold = 0.5
        model_name = type(model).__name__
        risk_cutoffs = {"low_max": 0.40, "medium_max": 0.70}

    if model is None:
        raise ValueError(
            "Artefak tidak memiliki key 'model'. "
            "Pastikan notebook menyimpan dictionary artefak seperti yang digunakan "
            "pada bagian Evaluation."
        )

    if feature_columns is None:
        feature_columns = getattr(model, "feature_names_in_", None)

    if feature_columns is None:
        raise ValueError(
            "Daftar fitur tidak ditemukan. Simpan key 'feature_columns' "
            "di dalam artefak model atau fit model menggunakan DataFrame."
        )

    return (
        model,
        list(feature_columns),
        float(threshold),
        str(model_name),
        risk_cutoffs,
    )

st.title("🎓 Prediksi Risiko Dropout Mahasiswa")
st.caption(
    "Prototype sistem pendukung keputusan Jaya Jaya Institut "
    "berdasarkan model Machine Learning hasil notebook."
)

st.info(
    "Isi data mahasiswa berdasarkan informasi yang tersedia hingga akhir "
    "semester pertama. Sistem akan memperkirakan probabilitas dropout sebagai "
    "sinyal awal untuk asesmen dan pendampingan, bukan sebagai keputusan final."
)

if not MODEL_PATH.exists():
    st.error(
        "File model tidak ditemukan. Pastikan file "
        "`dropout_pipeline.joblib` tersedia di folder `model/`."
    )
    st.code(
        "submission/\n"
        "├── app.py\n"
        "├── requirements.txt\n"
        "└── model/\n"
        "    └── dropout_pipeline.joblib"
    )
    st.stop()

try:
    artifact = load_artifact(str(MODEL_PATH))
    model, artifact_features, threshold, model_name, risk_cutoffs = (
        get_model_and_metadata(artifact)
    )
except Exception as exc:
    st.error(f"Gagal memuat artefak model: {exc}")
    st.stop()

# Pemeriksaan agar form tidak berbeda dengan fitur yang dipakai saat training.
if artifact_features != MODEL_FEATURES:
    st.error(
        "Ketidaksesuaian fitur antara aplikasi dan artefak model.\n\n"
        f"Fitur pada aplikasi: {MODEL_FEATURES}\n\n"
        f"Fitur pada artefak: {artifact_features}"
    )
    st.stop()

model_features = getattr(model, "feature_names_in_", None)
if model_features is not None and list(model_features) != MODEL_FEATURES:
    st.error(
        "Urutan/nama fitur pada Pipeline tidak sama dengan MODEL_FEATURES "
        "yang digunakan pada form. Periksa kembali notebook dan artefak model."
    )
    st.stop()

st.caption(f"Model aktif: **{model_name}**")
st.caption(f"Threshold keputusan Dropout: **{threshold:.2f}**")

st.divider()
st.subheader("Formulir Data Mahasiswa")
st.write(
    "Lengkapi seluruh informasi berikut. Kolom dan urutan fitur dibuat "
    "mengikuti `MODEL_FEATURES` pada notebook."
)

with st.form("dropout_prediction_form"):
    col_left, col_right = st.columns(2)

    with col_left:
        selected_course = st.selectbox(
            "Program studi",
            options=list(COURSE_OPTIONS.keys()),
            format_func=lambda code: COURSE_OPTIONS[code],
            help="Pilih program studi mahasiswa. Kode kategori dipetakan otomatis.",
        )

        tuition_label = st.selectbox(
            "Status pembayaran biaya kuliah",
            options=["Lunas / tepat waktu", "Belum lunas / terlambat"],
        )
        tuition_value = (
            1 if tuition_label == "Lunas / tepat waktu" else 0
        )

        debtor_label = st.selectbox(
            "Apakah mahasiswa memiliki tunggakan?",
            options=["Tidak memiliki tunggakan", "Memiliki tunggakan"],
        )
        debtor_value = 1 if debtor_label == "Memiliki tunggakan" else 0

        scholarship_label = st.selectbox(
            "Status penerima beasiswa",
            options=["Bukan penerima beasiswa", "Penerima beasiswa"],
        )
        scholarship_value = (
            1 if scholarship_label == "Penerima beasiswa" else 0
        )

    with col_right:
        age = st.number_input(
            "Usia saat mendaftar (tahun)",
            min_value=17,
            max_value=100,
            value=20,
            step=1,
        )

        admission_grade = st.number_input(
            "Nilai penerimaan (Admission Grade)",
            min_value=0.0,
            max_value=200.0,
            value=125.0,
            step=0.1,
            format="%.1f",
            help="Masukkan nilai sesuai skala pada dataset.",
        )

        first_sem_approved = st.number_input(
            "Jumlah unit mata kuliah semester 1 yang lulus",
            min_value=0,
            max_value=30,
            value=5,
            step=1,
        )

        first_sem_grade = st.number_input(
            "Nilai rata-rata semester 1",
            min_value=0.0,
            max_value=20.0,
            value=12.0,
            step=0.1,
            format="%.2f",
        )

    submitted = st.form_submit_button(
        "Prediksi Risiko Dropout",
        type="primary",
        use_container_width=True,
    )

if submitted:
    input_values = {
        "Course": str(selected_course),
        "Tuition_fees_up_to_date": str(tuition_value),
        "Debtor": str(debtor_value),
        "Scholarship_holder": str(scholarship_value),
        "Age_at_enrollment": int(age),
        "Admission_grade": float(admission_grade),
        "Curricular_units_1st_sem_approved": int(first_sem_approved),
        "Curricular_units_1st_sem_grade": float(first_sem_grade),
    }

    # Pastikan nama dan urutan kolom identik dengan data training.
    input_df = pd.DataFrame(
        [[input_values[column] for column in MODEL_FEATURES]],
        columns=MODEL_FEATURES,
    )

    try:
        probabilities = model.predict_proba(input_df)[0]
        classes = list(model.classes_)
        if 1 not in classes:
            raise ValueError(
                "Kelas target 1 (Dropout) tidak ditemukan pada model.classes_."
            )
        dropout_probability = float(probabilities[classes.index(1)])
        predicted_dropout = dropout_probability >= threshold

        low_max = float(risk_cutoffs.get("low_max", 0.40))
        medium_max = float(risk_cutoffs.get("medium_max", 0.70))

        if dropout_probability <= low_max:
            risk_label = "Rendah"
            risk_message = "Probabilitas model berada pada kategori risiko rendah."
        elif dropout_probability <= medium_max:
            risk_label = "Sedang"
            risk_message = "Mahasiswa disarankan untuk dipantau secara berkala."
        else:
            risk_label = "Tinggi"
            risk_message = (
                "Mahasiswa perlu diprioritaskan untuk asesmen dan pendampingan."
            )

        st.divider()
        st.subheader("Hasil Prediksi")

        result_col1, result_col2, result_col3 = st.columns(3)
        result_col1.metric(
            "Probabilitas Dropout",
            f"{dropout_probability * 100:.2f}%",
        )
        result_col2.metric("Kategori Risiko", risk_label)
        result_col3.metric(
            "Threshold Keputusan",
            f"{threshold * 100:.1f}%",
        )

        st.progress(
            min(max(dropout_probability, 0.0), 1.0),
            text=f"Probabilitas Dropout: {dropout_probability * 100:.2f}%",
        )

        if predicted_dropout:
            st.warning(
                "Prediksi model: **Dropout (berisiko)** berdasarkan threshold "
                f"{threshold:.2f}. {risk_message}"
            )
        else:
            st.success(
                "Prediksi model: **Graduate (tidak melewati threshold Dropout)**. "
                f"{risk_message}"
            )

        st.markdown("**Ringkasan input yang diproses**")
        summary = pd.DataFrame(
            {
                "Fitur": MODEL_FEATURES,
                "Nilai input": [input_values[column] for column in MODEL_FEATURES],
            }
        )
        st.dataframe(summary, hide_index=True, use_container_width=True)

        st.caption(
            "Catatan: hasil ini merupakan estimasi probabilitas dari model, "
            "bukan kepastian bahwa mahasiswa akan dropout atau lulus. "
            "Gunakan hasil sebagai alat penyaringan awal dan lakukan verifikasi "
            "serta pendampingan oleh pihak akademik."
        )

    except Exception as exc:
        st.error(f"Prediksi gagal dijalankan: {exc}")
