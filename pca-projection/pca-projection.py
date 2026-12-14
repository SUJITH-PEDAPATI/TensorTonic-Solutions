import numpy as np
def covarianceMatrix(X: list):
    mean = np.mean(X,axis = 0)
    xc = X - mean
    n = len(X)
    covariance_matrix = (xc.T@xc)/(n-1)
    return covariance_matrix,xc
    
def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    covariance_matrix,xc = covarianceMatrix(X)
    eigenValues,eigenVectors = np.linalg.eigh(covariance_matrix)
    indices = np.argsort(eigenValues)[::-1]
    eigenVectors = eigenVectors[:,indices]
    top_k_vectos = eigenVectors[:,:k]
    projectedVectors = (xc @ top_k_vectos)
    return projectedVectors