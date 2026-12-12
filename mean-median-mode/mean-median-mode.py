from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    mean = np.mean(x)
    median = np.median(x)
    hash = {}
    for val in x:
        if val not in hash: hash[val] = 1
        else: hash[val] += 1
    maxVal = 0
    for val in hash:
        maxVal = max(maxVal,hash[val])
    mode = 0.0
    for val in hash:
        if hash[val] == maxVal:
            mode = float(val)
            break

    ans = {
        "mean":mean,
        "median": median,
        "mode": mode
    }
    return ans