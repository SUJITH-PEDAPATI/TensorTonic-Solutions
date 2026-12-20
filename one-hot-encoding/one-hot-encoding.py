import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    
    oneHotEncodedMatrix = np.zeros((len(y),max(y)+1),dtype=int)
    if num_classes is not None:
        oneHotEncodedMatrix = np.zeros((len(y),num_classes),dtype=int)
        for i in range(0,len(y)):
            oneHotEncodedMatrix[i][y[i]] = 1
    else:
        for i in range(0,len(y)):
            oneHotEncodedMatrix[i][y[i]] = 1
    return oneHotEncodedMatrix