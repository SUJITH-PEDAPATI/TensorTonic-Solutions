import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    """
    Returns the divergence as a float.
    """
    p = np.array(p,dtype=float)
    q = np.array(q,dtype=float)
    val = 0
    for i in range(0,len(p)):
        if (p[i] == 0): continue
        num = p[i]
        denominator = np.maximum(q[i],eps)
        val += (p[i]*np.log(num/denominator))
    return float(val)