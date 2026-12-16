from pathlib import Path
from typing import Any

import sys
import sklearn
import joblib
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Prediksi Risiko Dropout | Jaya Jaya Institut",
    page_icon="🎓",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "dropout_pipeline.joblib"

# Harus identik dengan MODEL_FEATURES pada notebook revisi.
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

# DATA_DICTIONARY["Course"] dari notebook revisi.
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

@st.cache_resource(show_spinner="Memuat model Machine Learning...")
def load_artifact(model_path: str) -> Any:
    """Memuat artefak Joblib yang dihasilkan notebook."""
    return joblib.load(model_path)

def get_model_metadata(artifact: Any) -> dict:
    """
    Membaca format dictionary artefak dari notebook.
    Mendukung pipeline langsung sebagai fallback.
    """
    if isinstance(artifact, dict):
        model = artifact.get("model")
        feature_columns = artifact.get("feature_columns")
        threshold = artifact.get(
            "threshold", artifact.get("selected_threshold", 0.5)
        )
        model_name = artifact.get("model_name", "Model tersimpan")
        categorical_columns = artifact.get(
            "categorical_columns", CAT_FEATURES
        )
        risk_cutoffs = artifact.get(
            "risk_cutoffs", {"low_max": 0.40, "medium_max": 0.70}
        )
    else:
        model = artifact
        feature_columns = getattr(model, "feature_names_in_", None)
        threshold = 0.5
        model_name = type(model).__name__
        categorical_columns = CAT_FEATURES
        risk_cutoffs = {"low_max": 0.40, "medium_max": 0.70}

    if model is None:
        raise ValueError(
            "Artefak tidak memiliki objek model pada key 'model'. "
            "Jalankan kembali cell penyimpanan artefak pada notebook."
        )
    if not hasattr(model, "predict_proba"):
        raise TypeError(
            "Model tidak memiliki method predict_proba(). "
            "Pastikan notebook menyimpan pipeline klasifikasi."
        )
    if feature_columns is None:
        feature_columns = getattr(model, "feature_names_in_", None)
    if feature_columns is None:
        raise ValueError(
            "Daftar fitur tidak ditemukan. Pastikan artefak menyimpan "
            "key 'feature_columns'."
        )

    try:
        threshold = float(threshold)
        low_max = float(risk_cutoffs["low_max"])
        medium_max = float(risk_cutoffs["medium_max"])
    except (TypeError, ValueError, KeyError) as exc:
        raise ValueError(
            "Metadata threshold atau risk_cutoffs pada artefak tidak valid."
        ) from exc

    if not 0 <= threshold <= 1:
        raise ValueError("Threshold harus berada pada rentang 0 sampai 1.")
    if not (0 <= low_max < medium_max <= 1):
        raise ValueError(
            "Batas risiko tidak valid. Pastikan 0 <= low_max < medium_max <= 1."
        )

    return {
        "model": model,
        "feature_columns": list(feature_columns),
        "threshold": threshold,
        "model_name": str(model_name),
        "categorical_columns": list(categorical_columns),
        "risk_cutoffs": {"low_max": low_max, "medium_max": medium_max},
    }

def validate_model_metadata(metadata: dict) -> None:
    """Memastikan fitur aplikasi sama persis dengan fitur saat training."""
    artifact_features = metadata["feature_columns"]

    if artifact_features != MODEL_FEATURES:
        missing = [c for c in MODEL_FEATURES if c not in artifact_features]
        extra = [c for c in artifact_features if c not in MODEL_FEATURES]
        raise ValueError(
            "Nama atau urutan fitur aplikasi berbeda dari artefak model.\n\n"
            f"Fitur aplikasi: {MODEL_FEATURES}\n\n"
            f"Fitur artefak: {artifact_features}\n\n"
            f"Fitur yang hilang: {missing or '-'}\n"
            f"Fitur tambahan: {extra or '-'}"
        )

    if metadata["categorical_columns"] != CAT_FEATURES:
        raise ValueError(
            "Daftar fitur kategorikal aplikasi berbeda dari artefak.\n\n"
            f"Aplikasi: {CAT_FEATURES}\n"
            f"Artefak: {metadata['categorical_columns']}"
        )

    model_features = getattr(metadata["model"], "feature_names_in_", None)
    if model_features is not None and list(model_features) != MODEL_FEATURES:
        raise ValueError(
            "Nama atau urutan fitur yang dikenali pipeline tidak sesuai "
            "dengan MODEL_FEATURES pada aplikasi."
        )

def get_dropout_probability(model: Any, input_df: pd.DataFrame) -> float:
    """Mengambil probabilitas kelas Dropout (label target = 1)."""
    probabilities = model.predict_proba(input_df)
    classes = list(model.classes_)

    dropout_index = None
    for index, class_label in enumerate(classes):
        try:
            if int(class_label) == 1:
                dropout_index = index
                break
        except (TypeError, ValueError):
            continue

    if dropout_index is None:
        raise ValueError(
            "Label kelas Dropout (1) tidak ditemukan pada model.classes_. "
            f"Kelas model: {classes}"
        )

    return float(probabilities[0][dropout_index])

def classify_risk(probability: float, cutoffs: dict) -> tuple[str, str]:
    """Kategori risiko menggunakan batas yang disimpan dari notebook."""
    if probability <= cutoffs["low_max"]:
        return "Rendah", "Pemantauan rutin tetap disarankan."
    if probability <= cutoffs["medium_max"]:
        return "Sedang", "Mahasiswa disarankan dipantau secara berkala."
    return "Tinggi", "Prioritaskan asesmen dan pendampingan mahasiswa."

st.title("🎓 Prediksi Risiko Dropout Mahasiswa")
st.caption("Student Retention Monitoring — Jaya Jaya Institut")
st.markdown(
    """
    Prototype sistem pendukung keputusan untuk membantu mengidentifikasi
    mahasiswa yang berpotensi mengalami dropout berdasarkan informasi
    yang tersedia hingga akhir semester pertama.
    """
)
st.info(
    "Hasil prediksi merupakan estimasi probabilitas, bukan kepastian status "
    "akhir mahasiswa. Gunakan sebagai sinyal awal untuk asesmen dan "
    "pendampingan, bukan sebagai keputusan final."
)

if not MODEL_PATH.exists():
    st.error(
        "File model tidak ditemukan. Pastikan artefak notebook tersedia "
        "di folder `model/`."
    )
    st.code(
        "submission/\n"
        "├── edu_app.py\n"
        "├── requirements.txt\n"
        "└── model/\n"
        "    └── dropout_pipeline.joblib",
        language="text",
    )
    st.stop()

try:
    artifact = load_artifact(str(MODEL_PATH))
    metadata = get_model_metadata(artifact)
    validate_model_metadata(metadata)

    model = metadata["model"]
    threshold = metadata["threshold"]
    model_name = metadata["model_name"]
    risk_cutoffs = metadata["risk_cutoffs"]
except Exception as exc:
    st.error("Aplikasi gagal menyiapkan model.")
    st.exception(exc)
    st.warning(
        "Pastikan file model/dropout_pipeline.joblib dibuat dari cell "
        "penyimpanan artefak pada notebook revisi terbaru."
    )
    st.stop()

with st.sidebar:
    st.header("Informasi Model")
    st.write(f"**Model aktif:** {model_name}")
    st.write(f"**Threshold Dropout:** {threshold:.2f}")
    st.write("**Label target:** Dropout = 1, Graduate = 0")
    st.divider()
    st.caption(
        "Model dan preprocessing dimuat dari artefak Joblib hasil notebook."
    )

st.divider()
st.subheader("Formulir Data Mahasiswa")
st.write(
    "Lengkapi data mahasiswa. Nama dan urutan fitur mengikuti notebook "
    "pemodelan."
)

with st.form("dropout_prediction_form", clear_on_submit=False):
    left_col, right_col = st.columns(2)

    with left_col:
        selected_course = st.selectbox(
            "Program studi",
            options=list(COURSE_OPTIONS.keys()),
            format_func=lambda code: COURSE_OPTIONS[code],
            help="Kode program studi akan dipetakan otomatis.",
        )

        tuition_label = st.selectbox(
            "Status pembayaran biaya kuliah",
            ["Lunas / tepat waktu", "Belum lunas / terlambat"],
        )
        tuition_value = 1 if tuition_label == "Lunas / tepat waktu" else 0

        debtor_label = st.selectbox(
            "Status tunggakan",
            ["Tidak memiliki tunggakan", "Memiliki tunggakan"],
        )
        debtor_value = 1 if debtor_label == "Memiliki tunggakan" else 0

        scholarship_label = st.selectbox(
            "Status penerima beasiswa",
            ["Bukan penerima beasiswa", "Penerima beasiswa"],
        )
        scholarship_value = (
            1 if scholarship_label == "Penerima beasiswa" else 0
        )

    with right_col:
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
            help="Masukkan nilai sesuai skala dataset.",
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
    # Kolom kategorikal dikonversi menjadi string seperti pada notebook.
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

    # Urutan kolom dijaga identik dengan data training.
    input_df = pd.DataFrame(
        [[input_values[column] for column in MODEL_FEATURES]],
        columns=MODEL_FEATURES,
    )

    try:
        dropout_probability = get_dropout_probability(model, input_df)
        predicted_dropout = dropout_probability >= threshold
        risk_label, risk_message = classify_risk(
            dropout_probability, risk_cutoffs
        )

        st.divider()
        st.subheader("Hasil Prediksi")

        col1, col2, col3 = st.columns(3)
        col1.metric(
            "Probabilitas Dropout",
            f"{dropout_probability * 100:.2f}%",
        )
        col2.metric("Kategori Risiko", risk_label)
        col3.metric("Threshold Keputusan", f"{threshold * 100:.1f}%")

        st.progress(
            min(max(dropout_probability, 0.0), 1.0),
            text=f"Probabilitas Dropout: {dropout_probability * 100:.2f}%",
        )

        if predicted_dropout:
            st.warning(
                "**Prediksi model: Dropout (melewati threshold).** "
                f"{risk_message}"
            )
        else:
            st.success(
                "**Prediksi model: tidak melewati threshold Dropout.** "
                "Ini bukan jaminan mahasiswa akan lulus. "
                f"{risk_message}"
            )

        st.markdown("#### Interpretasi")
        if predicted_dropout:
            decision_text = (
                "Probabilitas tersebut memenuhi kriteria prediksi Dropout."
            )
        else:
            decision_text = (
                "Probabilitas tersebut belum mencapai kriteria prediksi Dropout."
            )
        st.write(
            f"Model memperkirakan probabilitas dropout sebesar "
            f"**{dropout_probability * 100:.2f}%**. "
            f"Threshold keputusan model adalah **{threshold:.2f}**. "
            f"{decision_text}"
        )

        st.markdown("#### Ringkasan data yang diproses")
        summary_df = pd.DataFrame(
            {
                "Fitur": MODEL_FEATURES,
                "Nilai input": [input_values[c] for c in MODEL_FEATURES],
            }
        )
        st.dataframe(
            summary_df,
            hide_index=True,
            use_container_width=True,
        )

        with st.expander("Informasi kategori risiko"):
            st.write(
                f"- **Rendah:** probabilitas ≤ {risk_cutoffs['low_max']:.2f}\n"
                f"- **Sedang:** {risk_cutoffs['low_max']:.2f} < probabilitas "
                f"≤ {risk_cutoffs['medium_max']:.2f}\n"
                f"- **Tinggi:** probabilitas > {risk_cutoffs['medium_max']:.2f}"
            )

        st.caption(
            "Model dilatih menggunakan mahasiswa berstatus Dropout dan "
            "Graduate. Mahasiswa Enrolled tidak digunakan dalam training "
            "maupun evaluasi karena status akhirnya belum diketahui. "
            "Hasil prediksi perlu diverifikasi oleh pihak akademik."
        )

    except Exception as exc:
        st.error("Prediksi gagal dijalankan.")
        st.exception(exc)
        st.info(
            "Periksa kembali kesesuaian versi library, nama kolom, tipe data, "
            "dan artefak model yang dihasilkan notebook revisi."
        )

st.divider()
st.caption(
    "Jaya Jaya Institut — Student Retention Monitoring | "
    "Prototype Machine Learning untuk deteksi dini risiko dropout."
)
