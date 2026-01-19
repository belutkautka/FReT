import numpy as np

# Матрица попарных расстояний
def compute_distance_matrix(x: np.ndarray) -> np.ndarray:
    xm = x.reshape(-1, 1)
    return np.abs(xm - xm.T)

# Нормализация/топологическая обработка матрицы
def compute_topology_matrix(dist: np.ndarray) -> np.ndarray:
    return np.exp(-dist / np.std(dist))

# Находит индексы предыдущих состояний,наиболее похожих на последнее.
def find_best_archetypes(topology: np.ndarray) -> np.ndarray:
    last = topology[-1]
    scores = last[:-1]
    return np.argsort(-scores)

def forecast(x: np.ndarray, k: int = 5) -> np.ndarray:
    dist = compute_distance_matrix(x)
    topo = compute_topology_matrix(dist)
    archetypes = find_best_archetypes(topo)

    best_idx = archetypes[0]
    forecast_vals = []

    for step in range(1, k+1):
        idx = best_idx + step
        if idx < len(x):
            forecast_vals.append(x[idx])
        else:
            forecast_vals.append(x[-1])
    return np.array(forecast_vals)
