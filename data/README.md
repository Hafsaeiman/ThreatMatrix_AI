# Data

**Dataset:** CIC-IDS2017, Canadian Institute for Cybersecurity (CIC), University of New Brunswick.
**Content:** labelled network-flow records: benign traffic plus several attack types. Public data, no personal information.
**Licence / terms:** FILL IN after reading the dataset page and confirming it allows coursework use (SOP-9.1):
https://www.unb.ca/cic/datasets/ids-2017.html (users are asked to cite the paper below).

## Download steps
1. Open the dataset page and download the **MachineLearningCSV** package (`MachineLearningCSV.zip`).
2. Keep the zip in Google Drive (for example `MyDrive/ThreatMatrix_AI/dataset/`) or on your computer. It is **not** committed to GitHub because it is large.
3. Notebook `02_model_training.ipynb` and `src/train.py` read the zip directly.

## Size
8 CSV files, about 2.52 million rows after cleaning, 78 numeric features, 15 traffic classes (including BENIGN).

## What is committed
Only `sample_traffic.csv`: a small balanced sample (up to 300 rows per class) used by the app's "Use sample data" button and by `01_eda.ipynb`.

## Citation
I. Sharafaldin, A. H. Lashkari and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in Proc. 4th Int. Conf. Information Systems Security and Privacy (ICISSP), 2018.
