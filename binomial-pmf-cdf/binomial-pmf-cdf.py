import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pdf = math.comb(n,k)*(pow(p,k))*pow(1-p,n-k)
    cdf = 0
    for i in range(0,k+1):
        cdf += (math.comb(n,i)*pow(p,i)*pow(1-p,n-i))
    ans = {
        "pmf":pdf,
        "cdf": cdf
    }
    return ans