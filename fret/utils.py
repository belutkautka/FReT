import pandas as pd
import numpy as np

def load_csv(file: str, col: str) -> np.ndarray:
    df = pd.read_csv(file)
    return df[col].values

def sliding_windows(x: np.ndarray, window: int):
    N = len(x)
    for i in range(N - window):
        yield x[i : i + window], x[i + window]