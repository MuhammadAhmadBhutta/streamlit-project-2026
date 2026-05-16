import streamlit as st
import pandas as pd
from pathlib import Path
import joblib


def run():
    st.title("Patient Risk Predictor")
    base = Path(__file__).resolve().parents[1]
    model_path = base / "models" / "healthcare_model.pkl"

    with st.form("patient_form"):
        age_group = st.selectbox("Age Group", ["0-18", "18-35", "35-50", "50+"])
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        region = st.text_input("Region", "")
        department = st.text_input("Department", "")
        visit_type = st.selectbox("Visit Type", ["Emergency", "Inpatient", "Outpatient"])
        length_of_stay = st.number_input("Length of Stay (days)", min_value=0, value=1)
        submitted = st.form_submit_button("Predict")

    if submitted:
        try:
            model = joblib.load(model_path)
        except Exception as e:
            st.error(f"Model load failed: {e}")
            return

        try:
            X = pd.DataFrame([{
                "age_group": age_group,
                "gender": gender,
                "region": region,
                "department": department,
                "visit_type": visit_type,
                "length_of_stay": length_of_stay
            }])
            pred = model.predict(X)
            label = "High Risk" if int(pred[0]) == 1 else "Low Risk"
            st.success(f"Prediction: {label}")
            try:
                prob = model.predict_proba(X)[0].max()
                st.write(f"Confidence: {prob:.2f}")
            except Exception:
                pass
        except Exception as e:
            st.error(f"Inference failed: {e}")
import streamlit as st
import pandas as pd
from pathlib import Path
import joblib

def run():
    st.title("Patient Risk Predictor")
    base = Path(__file__).resolve().parents[1]
    model_path = base / "models" / "healthcare_model.pkl"

    with st.form("patient_form"):
        age_group = st.selectbox("Age Group", ["0-18","18-35","35-50","50+"])
        gender = st.selectbox("Gender", ["Male","Female","Other"])
        region = st.text_input("Region", "e.g., North")
        department = st.text_input("Department", "e.g., Cardiology")
        visit_type = st.selectbox("Visit Type", ["Emergency","Inpatient","Outpatient"])
        length_of_stay = st.number_input("Length of Stay (days)", min_value=0, value=1)
        submitted = st.form_submit_button("Predict")

    if submitted:
        try:
            model = joblib.load(model_path)
        except Exception as e:
            st.error(f"Model load failed: {e}")
            return

        try:
            X = pd.DataFrame([{
                "age_group": age_group,
                "gender": gender,
                "region": region,
                "department": department,
                "visit_type": visit_type,
                "length_of_stay": length_of_stay
            }])
            pred = model.predict(X)
            prob = None
            try:
                prob = model.predict_proba(X)[0].max()
            except Exception:
                pass

            label = "High Risk" if (pred[0] in [1,"High","high"]) else "Low Risk"
            st.success(f"Prediction: {label}")
            if prob is not None:
                st.write(f"Confidence: {prob:.2f}")
        except Exception as e:
            st.error(f"Inference failed: {e}")