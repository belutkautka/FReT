# FReT Forecasting

Реализация алгоритма Forecasting through Recurrent Topology (FReT)

## Установка

```sh
pip install -r requirements.txt

```

## Пример использования
```python
from fret.core import forecast
from fret.utils import load_csv
from fret.plots import plot_forecast
import numpy as np

x = load_csv("data/AirPassengers.csv", "Passengers")
pred = forecast(x, k=24)

plot_forecast(x, pred, "Air Passengers Forecast")
```