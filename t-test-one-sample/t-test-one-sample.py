import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    sumOfdiff = 0
    mean = np.mean(x)
    n = len(x)
    for i in range(1,n+1):
        sumOfdiff += (pow(x[i-1] - mean,2))
    sumOfdiff = (1/(len(x)-1))*sumOfdiff
    s = pow(sumOfdiff,0.5)
    t = (mean-mu0)/(s/(pow(n,0.5)))
    return t