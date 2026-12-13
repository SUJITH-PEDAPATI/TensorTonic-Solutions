import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    pmf = []
    for val in x:
        if ( val == 0): pmf.append(1-p)
        else : pmf.append(p)
    mean = p
    variance = p*(1-p)
    ans = {
        "pmf":pmf,
        "mean":mean,
        "variance":variance
    }
    return ans