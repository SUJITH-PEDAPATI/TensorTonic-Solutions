import numpy as np

def calculateForDimension1(x):
    ans = []
    m = np.max(x)
    sum = 0
    for val in x: sum += (np.exp(val-m))
    for val in x:
        num = np.exp(val-m)
        pi = num/sum
        ans.append(pi)
    return ans
    
def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    x = np.array(x,dtype=float)
    dimensions = x.ndim
    ans = []
    if (dimensions == 1):
        ans = calculateForDimension1(x)
    else:
        for value in x:
            individual = calculateForDimension1(value)
            ans.append(individual)
    ans = np.array(ans,dtype=float)
    return ans
            
        
            