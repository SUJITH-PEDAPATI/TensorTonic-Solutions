import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    mean = np.mean(X,axis = 0)
    xc = X - mean
    N = len(X)
    ans = ((xc.T)@xc)/(N-1)
    return ans