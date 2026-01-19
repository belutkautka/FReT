import numpy as np
from fret.utils import sliding_windows

def test_sliding_windows():
    x = np.arange(5)
    windows = list(sliding_windows(x, 3))
    assert windows[0][0].tolist() == [0,1,2]
    assert windows[0][1] == 3