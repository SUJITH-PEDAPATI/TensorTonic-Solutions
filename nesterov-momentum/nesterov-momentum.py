import numpy as np

def nesterov_momentum_step(w: list, v: list, grad: list, lr: float = 0.01, momentum: float = 0.9) -> dict:
    """
    Returns a dictionary with new_w and new_v.
    """
    w = np.array(w,dtype=float)
    v = np.array(v,dtype=float)
    grad = np.array(grad,dtype=float)
    vt_val = 0
    new_w = []
    new_v = []
    for i in range(0,len(v)):
        vt_val = (momentum*v[i]) + (lr*grad[i])
        wt_val = (w[i] - vt_val)
        new_w.append(wt_val)
        new_v.append(vt_val)
    ans = {
        "new_w":new_w,
        "new_v":new_v
    }
    return ans