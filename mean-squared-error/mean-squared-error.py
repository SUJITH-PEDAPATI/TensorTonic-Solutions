import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    n = len(y_pred)
    val = 0
    for i in range(0,n):
        val+= (y_pred[i] - y_true[i])*(y_pred[i] - y_true[i])
    return val/n