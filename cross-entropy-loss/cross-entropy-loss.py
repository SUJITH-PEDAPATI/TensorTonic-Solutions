import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    pointer = 0
    loss = 0
    y_true = np.array(y_true,dtype=float)
    y_pred = np.array(y_pred,dtype=float)
    while ( pointer < len(y_true) ):
        index = y_true[pointer]
        predicted_value = y_pred[pointer][int(index)]
        loss += (np.log(predicted_value))
        pointer += 1
    return (-loss/pointer)
        