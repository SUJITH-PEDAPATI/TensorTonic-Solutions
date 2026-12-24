import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    gelu_value = []
    x = np.array(x,dtype= float)
    
    for val in x.flatten():
        error_val = math.erf(val/(np.sqrt(2)))
        value = (val/2) * (1 + error_val)
        gelu_value.append(value)
    return np.array(gelu_value).reshape(x.shape)