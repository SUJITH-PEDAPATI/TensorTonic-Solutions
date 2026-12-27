import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    X = np.array(X,dtype=float)
    y = np.array(y,dtype=float)
    transpose_part = (X.T@X)
    I = np.eye(transpose_part.shape[0],transpose_part.shape[1])
    inverse_part = (X.T@X) + (lam*I)
    return np.linalg.inv(inverse_part)@(X.T)@y