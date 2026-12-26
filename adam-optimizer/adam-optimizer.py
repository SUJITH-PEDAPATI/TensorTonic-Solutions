import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    param = np.array(param,dtype = float)
    grad = np.array(grad,dtype = float)
    m = np.array(m,dtype = float)
    t = np.array(t,dtype = float)
    v = np.array(v,dtype = float)
    ans1 = []
    ans2 = []
    ans3 = []
    for i in range(0,len(m)):
        first_moment = (beta1*m[i]) + (1-beta1)*grad[i]
        second_moment = (beta2*v[i]) + (1-beta2)*(grad[i] ** 2)
        m_corrected = (first_moment)/(1-beta1**t)
        v_corrected = (second_moment)/(1-beta2**t)
        value = (m_corrected/(np.sqrt(v_corrected)+eps))
        new_param = (param[i])- (lr*value)
        ans1.append(new_param)
        ans2.append(first_moment)
        ans3.append(second_moment)
    ans1 = np.array(ans1,dtype=float)
    ans2 = np.array(ans2,dtype=float)
    ans3 = np.array(ans3,dtype=float)
    return (ans1,ans2,ans3)
        