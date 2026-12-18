import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    X = np.array(X,dtype = float)
    if strategy == "mean":
        fillValue = np.nanmean(X,axis = 0)
    else:
        fillValue = np.nanmedian(X,axis=0)
    fillValue = np.nan_to_num(fillValue, nan=0.0)
    X = np.where(np.isnan(X),fillValue,X)
    return X
    