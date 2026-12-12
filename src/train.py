"""Train, compare, test and save the intrusion-detection model.

Usage (from the src folder):
    python train.py <MachineLearningCSV.zip  OR  folder with the CSV files>

Pipeline: load -> clean -> split 70/15/15 -> median imputer (train only) -> sample <=5000 rows
per class for training -> baseline + Decision Tree + Random Forest + XGBoost -> choose the best
on VALIDATION weighted F1 -> evaluate ONCE on the test set -> save the model package.
"""
import os
import sys

import joblib
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

from data_loading import extract_zip, load_csv_folder
from evaluate import compare_models, print_report, weighted_metrics
from preprocessing import (build_features, clean_dataframe, encode_labels, impute_median,
                           remove_rare_classes, sample_training_set, split_data)
from utils import MODEL_PATH, SEED, set_seed


def main(data_path, out_path=MODEL_PATH):
    set_seed(SEED)
    folder = data_path
    if data_path.lower().endswith(".zip"):
        folder = extract_zip(data_path, os.path.join(os.path.dirname(os.path.abspath(data_path)), "CIC-IDS2017"))

    df = clean_dataframe(load_csv_folder(folder))
    df, rare = remove_rare_classes(df)
    print("Dataset:", df.shape, "| classes:", df["Label"].nunique(), "| removed rare classes:", rare)

    X, y = build_features(df)
    y_enc, label_encoder = encode_labels(y)
    X_train, X_val, X_test, y_train, y_val, y_test = split_data(X, y_enc)
    X_train, X_val, X_test, imputer = impute_median(X_train, X_val, X_test)
    X_fit, y_fit = sample_training_set(X_train, y_train)
    print("Train:", X_fit.shape, "| validation:", X_val.shape, "| test:", X_test.shape)

    models = {
        # simple baseline required by SOP-8.3 (added; not in the original notebook)
        "Baseline (majority class)": DummyClassifier(strategy="most_frequent"),
        "Decision Tree": DecisionTreeClassifier(max_depth=20, random_state=SEED, class_weight="balanced"),
        "Random Forest": RandomForestClassifier(n_estimators=100, max_depth=20, random_state=SEED,
                                                n_jobs=-1, class_weight="balanced"),
        "XGBoost": XGBClassifier(n_estimators=100, max_depth=8, learning_rate=0.1, random_state=SEED,
                                 eval_metric="mlogloss", n_jobs=-1),
    }
    for name, model in models.items():
        print("Training", name, "...")
        model.fit(X_fit, y_fit)

    results = compare_models(models, X_val, y_val)
    print("\nVALIDATION COMPARISON\n", results.round(4).to_string(index=False))

    candidates = results[~results["Model"].str.contains("Baseline")]
    best_name = candidates.iloc[0]["Model"]
    best_model = models[best_name]
    print("\nBest model (validation weighted F1):", best_name)

    print("\nFINAL TEST RESULTS (used once)")
    test_pred = best_model.predict(X_test)
    print({k: round(v, 4) for k, v in weighted_metrics(y_test, test_pred).items()})
    print_report(y_test, test_pred, label_encoder.classes_)

    normal_class = next(i for i, c in enumerate(label_encoder.classes_) if c.strip().lower() == "benign")
    joblib.dump({"model": best_model, "imputer": imputer, "label_encoder": label_encoder,
                 "feature_names": X.columns.tolist(), "best_model_name": best_name,
                 "normal_class": normal_class}, out_path)
    print("Saved:", out_path)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python train.py <MachineLearningCSV.zip or CSV folder>")
    main(sys.argv[1])
