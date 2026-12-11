import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    eucliedan_norm_a = np.linalg.norm(a)
    eucliedan_norm_b = np.linalg.norm(b)
    product = eucliedan_norm_a*eucliedan_norm_b
    if ( product == 0): return 0.0000
    dot_product = np.dot(a,b)
    return dot_product/product