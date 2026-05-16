# Streamlit Project 2026

An interactive multi-page Streamlit application showcasing two machine learning projects and an e‑commerce dashboard. This repository includes training notebooks for models, Streamlit app pages, and a lightweight theme.

## What's included
- `app/` — Streamlit application pages and entry point.
- `notesbooks/` — Jupyter notebooks for training the models:
	- `student_salary_training.ipynb` — regression model to estimate student starting salary (LPA).
	- `healthcare_classification_training.ipynb` — classification model for patient readmission risk.
- `models/` — directory to store trained model artifacts (`*.pkl`).
- `datasets/` — CSV files used by the notebooks and demos.

## Quickstart (Windows)
1. Create and activate a virtual environment (from project root):

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies (create `requirements.txt` if missing):

```powershell
pip install -r requirements.txt
```

3. Train models (optional but required to use predictors in the app):

Run the training notebooks in Jupyter or execute them headless:

```powershell
jupyter notebook
# or headless execution
jupyter nbconvert --to notebook --execute notesbooks/student_salary_training.ipynb
jupyter nbconvert --to notebook --execute notesbooks/healthcare_classification_training.ipynb
```

Trained model files will be saved to `models/` (for example `models/salary_model.pkl`).

4. Run the Streamlit app (from project root):

```powershell
venv\Scripts\activate
streamlit run app/main.py
```

Open the URL printed by Streamlit in your browser and navigate to the desired page.

## Notes on the implementation
- The app includes defensive loading/inference logic to handle mismatched feature sets between the UI inputs and saved models.
- Notebooks include preprocessing, feature canonicalization, hyperparameter tuning, and model persistence using `joblib`.
- The UI uses Plotly for interactive charts and a cyberpunk/dark CSS theme located at `app/styles.css`.

## Contributing
- If you improve the notebooks or retrain models, please save resulting `*.pkl` files under `models/` and update `requirements.txt` with any new dependencies.

## 🎓 Learn More
If you'd like more hands-on AI and Data Science tutorials, walkthroughs, and project videos, subscribe to my YouTube channel:

👉 [CODE WITH BHUTTAG](https://www.youtube.com/@CODEWITHBHUTTAG)

---
Developed with ❤️ for the Data Science & AI community.


