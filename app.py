from io import StringIO
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


st.set_page_config(page_title="CFRD Prediction Models", layout="wide")

FEATURES = [
    "H",
    "SF",
    "e",
    "MP",
    "IRS_M-MH",
    "IRS_MH-VH",
    "IRS_VH",
    "Fc_G",
    "Fc_R",
    "Fc_R-G",
]

MODEL_FILES = {
    "rf": Path("models/rf_model.joblib"),
    "xgb": Path("models/xgb_model.joblib"),
    "lgbm": Path("models/lgbm_model.joblib"),
}

MODEL_LABELS = {
    "rf": "Random Forest",
    "xgb": "XGBoost",
    "lgbm": "LightGBM",
}


@st.cache_resource
def load_model(model_key: str):
    return joblib.load(MODEL_FILES[model_key])


def validate_input_frame(frame: pd.DataFrame) -> pd.DataFrame:
    missing = [col for col in FEATURES if col not in frame.columns]
    extra = [col for col in frame.columns if col not in FEATURES]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if extra:
        raise ValueError(f"Unexpected columns: {extra}")

    return frame[FEATURES].copy()


st.title("Prediction of Concrete-Faced Rockfill Dams")
st.caption(
    "Interactive inference tool for the trained machine learning models accompanying the manuscript."
)

model_key = st.selectbox(
    "Select a trained model",
    options=list(MODEL_FILES.keys()),
    format_func=lambda key: MODEL_LABELS[key],
)

model = load_model(model_key)

st.subheader("Required Features")
st.write(pd.DataFrame({"feature_name": FEATURES}))
st.info(
    "Use the same variable definitions, units, and encoding rules as in the manuscript. "
    "For one-hot encoded groups, only one category in each group should usually be 1."
)

tab_manual, tab_batch = st.tabs(["Manual input", "Batch CSV upload"])

with tab_manual:
    default_values = {
        "H": 100.0,
        "SF": 1.0,
        "e": 0.2,
        "MP": 1.0,
        "IRS_M-MH": 0.0,
        "IRS_MH-VH": 1.0,
        "IRS_VH": 0.0,
        "Fc_G": 1.0,
        "Fc_R": 0.0,
        "Fc_R-G": 0.0,
    }

    values = {}
    col1, col2 = st.columns(2)
    for index, feature in enumerate(FEATURES):
        target_col = col1 if index % 2 == 0 else col2
        with target_col:
            values[feature] = st.number_input(feature, value=float(default_values[feature]))

    if st.button("Predict single sample"):
        input_frame = pd.DataFrame([values])[FEATURES]
        prediction = model.predict(input_frame)[0]
        st.success(f"Predicted value: {prediction:.6f}")
        st.dataframe(input_frame, use_container_width=True)

with tab_batch:
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
    st.download_button(
        label="Download sample_input.csv",
        data=Path("sample_input.csv").read_text(encoding="utf-8"),
        file_name="sample_input.csv",
        mime="text/csv",
    )

    if uploaded_file is not None:
        try:
            source = StringIO(uploaded_file.getvalue().decode("utf-8"))
            frame = pd.read_csv(source)
            frame = validate_input_frame(frame)
            result = frame.copy()
            result["prediction"] = model.predict(frame)

            st.success("Prediction completed.")
            st.dataframe(result, use_container_width=True)
            st.download_button(
                label="Download predictions.csv",
                data=result.to_csv(index=False),
                file_name="predictions.csv",
                mime="text/csv",
            )
        except Exception as exc:
            st.error(str(exc))
