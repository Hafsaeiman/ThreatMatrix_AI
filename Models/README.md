# Models

`network_intrusion_model.joblib` is a dictionary saved with joblib:

| Key | Content |
|-----|---------|
| `model` | the selected classifier (XGBoost) |
| `imputer` | median imputer fitted on the training data |
| `label_encoder` | attack name <-> number mapping |
| `feature_names` | the 78 input columns, in order |
| `best_model_name` | name of the selected algorithm |
| `normal_class` | index of the BENIGN class |

The app loads this file; it does not retrain at start-up (SOP-7.12).

Retrain: `cd src && python train.py <MachineLearningCSV.zip>` (needs the full dataset).
The library versions in `requirements.txt` must match the ones used for training, otherwise the file may not load.
