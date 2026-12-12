import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    mean_value = np.mean(x)
    sum = 0
    count = 0
    for val in x:
        diff = (val - mean_value)
        sum = sum + (pow(diff,2))
        count += 1
    variance = sum/(count-1)
    standardDeviation = pow(variance,0.5)
    ans = {
        "variance": variance,
        "standard_deviation": standardDeviation
    }
    return ans