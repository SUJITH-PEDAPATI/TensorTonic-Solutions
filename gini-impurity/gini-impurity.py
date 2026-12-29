import numpy as np
def getMappings(y: list) -> dict:
    mappings = {}
    for val in y:
        if val not in mappings:
            mappings[val] = 0
        mappings[val] += 1
    return mappings

def calculateGiniImpurity(mappings: dict, n: int) -> float:
    squares = 0.0
    for cluster,val in mappings.items():
        proba = val/n
        squares += (proba**2)
    return 1-squares

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    n_left = len(y_left)
    n_right = len(y_right)
    n_t = n_left + n_right
    mappings1 = getMappings(y_left)
    mappings2 = getMappings(y_right)
    g_sl = 0
    g_sr = 0
    if (n_left != 0):
        g_sl = calculateGiniImpurity(mappings1,n_left)
    if (n_right != 0):
        g_sr = calculateGiniImpurity(mappings2,n_right)
    if (n_t == 0): return 0.0
    return ((n_left/n_t)*(g_sl))+((n_right/n_t)*(g_sr))