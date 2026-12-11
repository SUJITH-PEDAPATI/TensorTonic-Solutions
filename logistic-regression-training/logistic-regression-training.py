import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def binaryLossEntropy(pi,y):
    eps = 1e-15
    pi = np.clip(pi,eps,1-eps)
    loss = -np.mean((y*np.log(pi)) + ((1-y)*np.log(1-pi)))
    return loss

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    n_samples,n_features = X.shape
    weights = np.zeros(X.shape[1])
    bias = 0
    for i in range(steps):
        z = (np.dot(X,weights)+bias)
        p = _sigmoid(z)
        loss = binaryLossEntropy(p,y)
        delta_l_w = (1 / n_samples)*np.dot(X.T, (p-y))
        delta_b_w = (1 / n_samples)*np.sum(p-y)

        weights -= (lr*delta_l_w)
        bias -= (lr*delta_b_w)
    return weights,bias
        