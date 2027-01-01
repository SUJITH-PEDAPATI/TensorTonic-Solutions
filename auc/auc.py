import numpy as np

def auc(fpr: list, tpr: list) -> float:
    """
    Returns the area as a float.
    """
    ans = 0
    for i in range(1,len(fpr)):
        ans += (fpr[i]-fpr[i-1])*((tpr[i-1]+tpr[i])/2)
    return ans