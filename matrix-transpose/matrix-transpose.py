import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    rows = int(len(A))
    cols = int(len(A[0]))
    finalAns = np.zeros((cols,rows))
    for i in range(0,rows):
        for j in range(0,cols):
            finalAns[j][i] = A[i][j]
    return finalAns
