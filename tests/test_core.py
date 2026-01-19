import numpy as np
from fret.core import compute_distance_matrix, forecast

def test_distance_matrix():
    x = np.array([0, 2, 5])
    D = compute_distance_matrix(x)
    assert D.shape == (3,3)
    assert D[0,1] == 2

def test_forecast_simple():
    x = np.array([1,2,3,4,5])
    f = forecast(x, k=2)
    assert len(f) == 2