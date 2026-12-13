import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    eigenValues, eigenVectors = np.linalg.eig(matrix)
    eigenValues = np.real(eigenValues)
    eigenValues.sort()
    return eigenValues