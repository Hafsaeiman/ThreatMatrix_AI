# ThreatMatrix AI: Network Intrusion Detection and Threat Monitoring

CS-451 Artificial Intelligence, Final Semester Project, IIUI, Fall 2026. Supervisor: Dr. Ahmad Mustafa.

## Overview

A machine-learning web app that classifies network traffic records as benign or one of 14 attack types and gives every record a 0-100 risk score (Low / Medium / High). The model is trained on the CIC-IDS2017 dataset.

- **Track:** Track B (Product Development)
- **Live demo:** https://threatmatrixai-bwmqru3htllejyiygv3rbs.streamlit.app/#welcome-to-threat-matrix-ai
- **Report / slides / demo video:** see `reports/`

## Team

| Name | ID | Components led |
|---|---|---|
| Hafsa Eiman (team lead) | | Application, deployment |
| Madiha Pervaiz | | Data, modelling |
| Mahnoor Akram | | Dashboard, evaluation |

## Repository structure

```
README.md          this file
requirements.txt   libraries with versions
data/              data README (source, licence, download steps) + small sample CSV
notebooks/         01_eda.ipynb, 02_model_training.ipynb
src/               utils, data_loading, preprocessing, evaluate, train
app/               Streamlit app (app.py)
models/            saved model (network_intrusion_model.joblib)
reports/           report, slides, weekly log, AI-use statement
```

## Setup and run

```bash
pip install -r requirements.txt
streamlit run app/app.py
```

Python version used: 3.13. Random seed: 42. In the app, click "Use sample data" or upload a CIC-IDS2017 style CSV.

Retrain (needs the full dataset, see `data/README.md`):

```bash
cd src
python train.py <path_to_MachineLearningCSV.zip>
```

## Model summary

- **Intended use:** coursework demonstration of ML-based intrusion detection; not for protecting real networks.
- **Training data:** CIC-IDS2017 (2017 lab traffic), about 2.52 million records after cleaning, 78 features, 15 classes. Stratified 70/15/15 split; median imputer fitted on the training part only; at most 5,000 training rows per class.
- **Models compared:** Decision Tree, Random Forest, XGBoost. Selected on validation weighted F1: XGBoost.
- **Final test result** (test set used once): accuracy 0.9962, weighted precision 0.9973, weighted recall 0.9962, weighted F1 0.9966.
- **Known limits:** the data comes from one lab network in one year, so other networks and new attacks may behave differently. Rare classes show low precision (for example Bot about 0.33 and Web Attack XSS 0.33 in the classification report).

## Results

| Model | Accuracy | Weighted F1 |
|---|---|---|
| Decision Tree | 0.9862 | 0.9886 |
| Random Forest | 0.9893 | 0.9921 |
| **XGBoost** | **0.9962** | **0.9966** |

A baseline that always predicts BENIGN gets accuracy 0.8312 but macro-F1 only 0.0605. Per-class results and the confusion matrix are in `notebooks/02_model_training.ipynb`.

## Limitations

- The model is trained on one 2017 dataset and may miss new attack patterns.
- Normal traffic can be flagged as an attack, and rare attack types are predicted less well.
- The app analyses uploaded CSV files only. It does not monitor live traffic or block attacks.

## Responsible AI

Predictions can be wrong, so a person should review the results. The data is public flow data with no personal content. See the report, section 8.

## AI-use statement

See `reports/ai_use_statement.md`.

## References

I. Sharafaldin, A. H. Lashkari and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in Proc. ICISSP, 2018.
