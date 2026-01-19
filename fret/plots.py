import matplotlib.pyplot as plt
import numpy as np

def plot_forecast(x: np.ndarray, forecast: np.ndarray, title: str = ""):
    t = np.arange(len(x))
    t_fore = np.arange(len(x), len(x) + len(forecast))

    plt.figure(figsize=(10,5))
    plt.plot(t, x, label="Actual")
    plt.plot(t_fore, forecast, label="Forecast", linestyle='--')
    plt.title(title)
    plt.legend()
    plt.show()