# Cyber Bullying Detection

Light-weight project for detecting cyberbullying / hate speech in tweets using classical ML. Includes a data exploration notebook, preprocessing, model experiments, and a small Flask demo app.

## Contents
- `Cyberbooling_final.ipynb` — exploratory analysis and model experiments.
- `app.py` — minimal Flask app to serve the model (demo).
- `cyberbullying_cleaned_dataset.csv` — cleaned dataset used for training/analysis.
- `Twitter_hate_speech_labeled_data.csv` — original labeled tweets dataset.
- `templates/home.html` — simple UI for the Flask demo.

## Requirements
- Python 3.8+
- Recommended packages: `pandas`, `numpy`, `scikit-learn`, `flask`, `nltk`, `joblib`, `matplotlib`, `seaborn`.

Install with pip (inside a virtual environment):

```powershell
python -m venv venv
venv\Scripts\activate
pip install pandas numpy scikit-learn flask nltk joblib matplotlib seaborn
```

Optionally create a `requirements.txt`:

```powershell
pip freeze > requirements.txt
```

## Usage

1. Jupyter notebook
   - Open and run `Cyberbooling_final.ipynb` to explore the data, preprocessing steps, and model training experiments.

2. Run the Flask demo
   - Ensure dependencies installed and any trained model file expected by `app.py` is present (the notebook can be used to train and export a model).
   - Start the app:

```powershell
python app.py
# Then open http://127.0.0.1:5000 in your browser
```

Notes:
- If `app.py` expects a serialized model (for example `model.joblib`), generate/export it from the notebook or adjust `app.py` to point to your model filename.
- Preprocessing in the notebook includes tokenization, stopword removal, and simple vectorization; adapt as needed for production.

## Datasets and Attribution
- `Twitter_hate_speech_labeled_data.csv` appears to be a public Twitter hate speech dataset; verify licensing and usage restrictions before publishing results.

## Next steps / Suggestions
- Add a `requirements.txt` for reproducible installs.
- Add instructions or a script to export the final trained model (e.g., `export_model.py`).
- Add tests for model inference and the Flask endpoints.

## License
This repository does not include an explicit license. If you intend to share or publish the code, add a `LICENSE` file (for example MIT or Apache-2.0).

---
Created for a lightweight cyberbullying detection demo and analysis.
