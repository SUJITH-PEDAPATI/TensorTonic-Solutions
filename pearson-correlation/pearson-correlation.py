import numpy as np
def covarianceMatrix(X: list) -> np.ndarray:
    mean = np.mean(X,axis = 0)
    xc = X - mean
    N = len(X)
    ans = ((xc.T @ xc)/(N-1))
    return ans
    
def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    covariance_matrix = covarianceMatrix(X)
    std = np.sqrt(np.diag(covariance_matrix))
    correlation_matrix = covariance_matrix/(np.outer(std,std)) ##np.outer() multiplies every element of the first array with everyelement of the second array
    return correlation_matrix