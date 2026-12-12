"""Load the CIC-IDS2017 MachineLearningCSV files."""
import glob
import os
import zipfile

import pandas as pd


def extract_zip(zip_path, out_dir):
    """Extract MachineLearningCSV.zip into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(out_dir)
    return out_dir


def find_csv_files(folder):
    """Return every CSV file under folder, sorted by name."""
    files = sorted(glob.glob(os.path.join(folder, "**", "*.csv"), recursive=True))
    if not files:
        raise FileNotFoundError(f"No CSV files found in {folder}")
    return files


def clean_column_names(df):
    """Strip and collapse spaces in column names and drop duplicated columns."""
    df = df.copy()
    df.columns = df.columns.str.strip().str.replace(r"\s+", " ", regex=True)
    return df.loc[:, ~df.columns.duplicated()]


def load_csv_folder(folder):
    """Read all CSV files in a folder and join them into one DataFrame."""
    frames = []
    for path in find_csv_files(folder):
        try:
            part = pd.read_csv(path, low_memory=False, encoding="utf-8")
        except UnicodeDecodeError:
            part = pd.read_csv(path, low_memory=False, encoding="latin1")
        frames.append(clean_column_names(part))
    df = pd.concat(frames, ignore_index=True, sort=False)
    if "Label" not in df.columns:
        raise ValueError("Target column 'Label' was not found. Check the dataset.")
    return df
