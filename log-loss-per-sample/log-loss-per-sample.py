import math

def log_loss(y_true: list, y_pred: list, eps: float = 1e-15) -> list:
    """
    Returns a list of loss values.
    """
    loss = []
    for i in range(0,len(y_pred)):
        p_cap = min(1-eps,max(eps,y_pred[i]))
        val = -((y_true[i]*math.log(p_cap))+(1-y_true[i])*math.log(1-p_cap))
        loss.append(val)
    return loss