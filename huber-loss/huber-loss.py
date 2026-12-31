import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    errors = []
    for i in range(0,len(y_true)):
        errors.append(abs(y_true[i]-y_pred[i]))
    means = []
    for error in errors:
        if error <= delta: means.append(0.5*(error**2))
        else: means.append((delta*error) - (0.5*(delta**2)))
    means = np.array(means,dtype = float)
    return np.mean(means)