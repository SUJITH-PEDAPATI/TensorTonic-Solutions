import numpy as np

def linear_regression_closed_form(X: list, y: list) -> list:
    """
    Returns the optimal weight vector as a list.
    """
    X = np.array(X,dtype=float)
    y = np.array(y,dtype=float)
    val = (X.T @ X)
    inverse_part = np.linalg.inv(val) @ (X.T)
    return inverse_part@y