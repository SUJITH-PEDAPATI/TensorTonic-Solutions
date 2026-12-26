import numpy as np

def hinge_loss(y_true: list, y_score: list, margin: float = 1.0, reduction: str = "mean") -> float:
    """
    Returns the loss as a float.
    """
    loss = 0.0
    for i in range(0,len(y_true)):
        loss += (max(0,margin - (y_true[i]*y_score[i])))
    if (reduction == "mean"): return loss/(len(y_true))
    return loss
        