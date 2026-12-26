import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x = np.array(x,dtype= float)
    ans = []
    for val in x:
        numerator = (np.exp(val)-np.exp(-val))
        denominator = (np.exp(val) + np.exp(-val))
        ans.append(numerator/denominator)
    ans = np.array(ans,dtype=float)
    return ans