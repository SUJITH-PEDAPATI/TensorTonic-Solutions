import numpy as np

def r2_score(y_true: list, y_pred: list) -> float:
    """
    Returns the coefficient of determination as a Python float.
    """
    actual_pred = 0
    actual_mean = 0
    for i in range(0,len(y_true)):
        actual_pred += ((y_true[i]-y_pred[i])*(y_true[i]-y_pred[i]))
    mean = np.mean(y_true)
    for val in y_true:
        actual_mean += ((val - mean)*(val-mean))
    if ( actual_mean != 0): return 1 - (actual_pred/actual_mean)
    if ( actual_pred == 0): return 1.0
    return 0.0
    