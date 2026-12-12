"""Shared settings and helpers."""
import os
import random

import numpy as np

SEED = 42
LABEL_COL = "Label"
ID_COLUMNS = ["Flow ID", "Source IP", "Destination IP", "Timestamp"]   # identify single flows, not features
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "network_intrusion_model.joblib")


def set_seed(seed=SEED):
    """Fix random seeds so the results can be repeated (SOP-7.7)."""
    random.seed(seed)
    np.random.seed(seed)
