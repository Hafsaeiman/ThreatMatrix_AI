# ThreatMatrix AI: Network Intrusion Detection and Threat Monitoring

CS-451 Artificial Intelligence, Final Semester Project, IIUI, Fall 2026. Supervisor: Dr. Ahmad Mustafa.

## Overview
A machine-learning web app that classifies network traffic records as benign or one of 14 attack types and gives every record a 0-100 risk score
(Low / Medium / High). The model is trained on the CIC-IDS2017 dataset.

- **Track:** FILL IN (Track A: R&D or Track B: Product)
- **Live demo:** https://YOUR-APP-NAME.streamlit.app  (replace after deploying)
- **Report / slides / demo video:** FILL IN links (or see `reports/`)

## Team
| Name | ID | Components led |
|------|----|----------------|
| FILL IN (team lead) | | |
| FILL IN | | |

## Repository structure
    README.md          this file
    requirements.txt   libraries with versions
    data/              data README (source, licence, download steps) + small sample CSV
    notebooks/         01_eda.ipynb, 02_model_training.ipynb
    src/               utils, data_loading, preprocessing, evaluate, train
    app/               Streamlit app (app.py)
    models/            saved model (network_intrusion_model.joblib)
    reports/           report, slides, weekly log, AI-use statement

## Setup and run
    pip install -r requirements.txt
    streamlit run app/app.py

Python version used: 3.13. Random seed: 42. In the app, click "Use sample data" or upload a CIC-IDS2017 style CSV.

Retrain (needs the full dataset, see `data/README.md`):

    cd src
    python train.py <path_to_MachineLearningCSV.zip>

## Model summary
- **Intended use:** coursework demonstration of ML-based intrusion detection; not for protecting real networks.
- **Training data:** CIC-IDS2017 (2017 lab traffic), about 2.52 million records after cleaning, 78 features, 15 classes.
  Stratified 70/15/15 split; median imputer fitted on the training part only; at most 5,000 training rows per class.
- **Models compared:** Decision Tree, Random Forest, XGBoost. Selected on validation weighted F1: XGBoost.
- **Final test result (from the training notebook, test set used once):** accuracy 0.9962, weighted precision 0.9973, weighted recall 0.9962, weighted F1 0.9966.
- **Known limits:** FILL IN in your own words (for example: one dataset from one lab network and one year; rare classes such as Bot show low precision in the notebook's classification report).

## Results
Per-class results and the confusion matrix are in `notebooks/02_model_training.ipynb`.

## Limitations
FILL IN in your own words.

## Responsible AI
See the report, section 8.

## AI-use statement
See `reports/ai_use_statement.md`.

## References
I. Sharafaldin, A. H. Lashkari and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in Proc. ICISSP, 2018.
