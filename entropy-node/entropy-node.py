import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    entropy = 0.0
    y = np.array(y,dtype=float)
    _,counts = np.unique(y,return_counts = True)
    probs = counts/counts.sum()
    for val in probs:
        if (val == 0): entropy += 0.0
        else: entropy += (val*(np.log2(val)))
    return -entropy