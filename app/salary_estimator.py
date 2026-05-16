"""Salary estimator Streamlit page.

This file was cleaned to remove duplicated/nested blocks and ensure proper
try/except structure so Streamlit can import the module.
"""

import re
import streamlit as st
import pandas as pd
from pathlib import Path
import joblib


def _extract_expected_features(est):
    if hasattr(est, 'feature_names_in_'):
        return list(getattr(est, 'feature_names_in_'))
    try:
        from sklearn.pipeline import Pipeline
        if isinstance(est, Pipeline):
            for _, step in reversed(list(est.named_steps.items())):
                if hasattr(step, 'feature_names_in_'):
                    return list(getattr(step, 'feature_names_in_'))
    except Exception:
        pass
    n = getattr(est, 'n_features_in_', None)
    if n is not None:
        return int(n)
    return None


def run():
    st.title("Salary Estimator (LPA)")
    base = Path(__file__).resolve().parents[1]
    model_path = base / "models" / "salary_model.pkl"

    with st.form("salary_form"):
        cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.0, step=0.01)
        python_skill = st.slider("Python Skill (1-10)", 1, 10, 6)
        dsa_skill = st.slider("DSA Skill (1-10)", 1, 10, 6)
        ml_skill = st.slider("ML Skill (1-10)", 1, 10, 5)
        web_dev = st.slider("Web Dev Skill (1-10)", 1, 10, 4)
        coding_score = st.number_input("Coding Score", min_value=0, max_value=100, value=60)
        aptitude_score = st.number_input("Aptitude Score", min_value=0, max_value=100, value=50)
        internships = st.number_input("Internships", min_value=0, max_value=10, value=0)
        projects = st.number_input("Projects", min_value=0, max_value=10, value=1)
        show_diag = st.checkbox("Show model diagnostics")
        submitted = st.form_submit_button("Estimate Salary")

    if not submitted:
        return

    try:
        model = joblib.load(model_path)
    except Exception as e:
        st.error(f"Model load failed: {e}")
        return

    X = pd.DataFrame([{
        "cgpa": cgpa,
        "python_skill": python_skill,
        "dsa_skill": dsa_skill,
        "ml_skill": ml_skill,
        "web_dev": web_dev,
        "coding_score": coding_score,
        "aptitude_score": aptitude_score,
        "internships": internships,
        "projects": projects
    }])

    expected = _extract_expected_features(model)

    if show_diag:
        st.write({
            'model_type': str(type(model)),
            'feature_names_in_': getattr(model, 'feature_names_in_', None),
            'n_features_in_': getattr(model, 'n_features_in_', None),
            'expected_extracted': expected
        })

    try:
        if isinstance(expected, list):
            exp_set = set(expected)
            for col in expected:
                if col not in X.columns:
                    X[col] = 0
            extra = [c for c in X.columns if c not in exp_set]
            if extra:
                X = X.drop(columns=extra)
            X = X[expected]
        elif isinstance(expected, int):
            if X.shape[1] > expected:
                X = X.iloc[:, :expected]
            elif X.shape[1] < expected:
                for i in range(expected - X.shape[1]):
                    X[f'pad_{i}'] = 0

        pred = model.predict(X)
        st.success(f"Estimated Salary (LPA): {pred[0]:.2f}")
        return
    except Exception as e:
        msg = str(e)
        unseen = re.findall(r"'([^']+)'", msg) + re.findall(r'"([^\"]+)"', msg)
        if not unseen:
            unseen = [c for c in X.columns if c in msg]

        unseen = [u for u in unseen if u in X.columns]
        tried = 0
        while unseen and tried < 3:
            st.warning(f"Dropping unseen columns and retrying prediction: {unseen}")
            X = X.drop(columns=unseen, errors='ignore')
            try:
                pred = model.predict(X)
                st.success(f"Estimated Salary (LPA): {pred[0]:.2f}")
                return
            except Exception as e2:
                msg = str(e2)
                unseen = re.findall(r"'([^']+)'", msg) + re.findall(r'"([^\"]+)"', msg)
                if not unseen:
                    unseen = [c for c in X.columns if c in msg]
                unseen = [u for u in unseen if u in X.columns]
                tried += 1

        details = []
        try:
            details.append(f"model_type={type(model)}")
            details.append(f"feature_names_in_={getattr(model, 'feature_names_in_', None)}")
            details.append(f"n_features_in_={getattr(model, 'n_features_in_', None)}")
        except Exception:
            pass
        st.error(f"Inference failed: {e}.\nDiagnostics: {' | '.join(details)}")