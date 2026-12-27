import numpy as np

def k_means_assignment(points: list, centroids: list) -> list:
    fans = []
    for point in points:
        distance = []
        for i in range(len(centroids)):
            val = sum((point[j] - centroids[i][j]) ** 2 for j in range(len(point)))
            distance.append(val)
        distance = np.array(distance, dtype=float)
        mini = np.argmin(distance)
        fans.append(int(mini))
    return fans