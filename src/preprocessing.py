"""Cleaning, feature preparation, splitting and sampling.

The split is done BEFORE the imputer is fitted, and the imputer is fitted on the
training set only, so nothing leaks from validation or test data (SOP-8.1).
"""
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from utils import ID_COLUMNS, LABEL_COL, SEED


def clean_dataframe(df):
    """Handle infinities, numeric types, empty columns, bad labels and duplicates."""
    df = df.copy()
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    for col in df.columns:
        if col != LABEL_COL:
            converted = pd.to_numeric(df[col], errors="coerce")
            if converted.notna().mean() >= 0.90:          # keep columns that are mostly numeric
                df[col] = converted
    df.dropna(axis=1, how="all", inplace=True)
    df.dropna(subset=[LABEL_COL], inplace=True)
    df[LABEL_COL] = df[LABEL_COL].astype(str).str.strip()
    df.drop_duplicates(inplace=True)
    return df.reset_index(drop=True)


def remove_rare_classes(df, min_records=3):
    """Drop classes that are too small for a stratified three-way split."""
    counts = df[LABEL_COL].value_counts()
    rare = counts[counts < min_records].index
    return df[~df[LABEL_COL].isin(rare)].reset_index(drop=True), list(rare)


def build_features(df):
    """Return numeric float32 features X and text labels y."""
    df = df.drop(columns=[c for c in ID_COLUMNS if c in df.columns])
    X = df.drop(columns=[LABEL_COL]).copy()
    y = df[LABEL_COL].copy()
    X = X.select_dtypes(include=[np.number])
    X = X.replace([np.inf, -np.inf], np.nan).dropna(axis=1, how="all")
    return X.astype("float32"), y


def encode_labels(y):
    """Turn attack names into numbers; returns the encoded labels and the encoder."""
    encoder = LabelEncoder()
    return encoder.fit_transform(y), encoder


def split_data(X, y_encoded, seed=SEED):
    """Stratified 70% train / 15% validation / 15% test split."""
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y_encoded, test_size=0.30, random_state=seed, stratify=y_encoded)
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.50, random_state=seed, stratify=y_temp)
    return X_train, X_val, X_test, y_train, y_val, y_test


def impute_median(X_train, X_val, X_test):
    """Median imputation, fitted on the training data only."""
    imputer = SimpleImputer(strategy="median")
    X_train = imputer.fit_transform(X_train).astype("float32")
    X_val = imputer.transform(X_val).astype("float32")
    X_test = imputer.transform(X_test).astype("float32")
    return X_train, X_val, X_test, imputer


def sample_training_set(X_train, y_train, max_per_class=5000, seed=SEED):
    """Keep at most max_per_class training rows per class (limits benign dominance and memory)."""
    index_df = pd.DataFrame({"row_index": np.arange(len(y_train)), LABEL_COL: y_train})
    chosen = (index_df.groupby(LABEL_COL, group_keys=False)
              .apply(lambda g: g.sample(n=min(len(g), max_per_class), random_state=seed),
                     include_groups=False)["row_index"].to_numpy())
    return X_train[chosen], y_train[chosen]
