import streamlit as st
from importlib import import_module
import os
import sys
from pathlib import Path

import streamlit as st
from importlib import import_module
import os

st.set_page_config(page_title="Multi-App Dashboard", layout="wide")

CSS_PATH = os.path.join(os.path.dirname(__file__), "styles.css")

def load_css():
    try:
        with open(CSS_PATH, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception:
        pass


def main():
    # Ensure project root is on sys.path so `import_module('app.xxx')` works
    HERE = Path(__file__).resolve()
    PROJECT_ROOT = HERE.parent.parent
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))

    load_css()
    st.sidebar.title("Apps")
    app_choice = st.sidebar.radio("Choose an app", ("E-commerce Analytics", "Patient Risk Predictor", "Salary Estimator"))

    mapping = {
        "E-commerce Analytics": "app.ecommerce",
        "Patient Risk Predictor": "app.patient_predictor",
        "Salary Estimator": "app.salary_estimator",
    }

    mod_name = mapping.get(app_choice)
    try:
        mod = import_module(mod_name)
        run_fn = getattr(mod, "run", None)
        if callable(run_fn):
            run_fn()
        else:
            st.error(f"Module '{mod_name}' has no callable 'run()' function.")
    except Exception as e:
        st.error(f"Failed to load app module '{mod_name}': {e}")
        st.stop()

if __name__ == "__main__":
    main()