import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    x = np.array(x,dtype=float)
    rng = np.random.default_rng(seed)
    indices = rng.integers(0,x.size,size=(n_bootstrap,x.size))
    bootstrap_samples = x[indices]
    bootstrap_means = bootstrap_samples.mean(axis=1)
    bootstrap_mean = bootstrap_means.mean()
    alpha = 1 - ci
    lower = np.quantile(bootstrap_means, alpha/2)
    upper = np.quantile(bootstrap_means, 1 - alpha/2)
    ans = {
        "bootstrap_mean": bootstrap_mean,
        "lower": lower,
        "upper": upper
    }
    return ans