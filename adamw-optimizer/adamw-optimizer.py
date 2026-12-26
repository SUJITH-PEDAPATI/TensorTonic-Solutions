import numpy as np

def adamw_step(w: list, m: list, v: list, grad: list, lr: float = 0.001, beta1: float = 0.9, beta2: float = 0.999, weight_decay: float = 0.01, eps: float = 1e-8) -> dict:
    w = np.array(w,dtype=float)
    v = np.array(v,dtype=float)
    m = np.array(m,dtype=float)
    grad = np.array(grad,dtype=float)
    new_w = []
    new_m = []
    new_v = []
    for i in range(0,len(w)):
        m_t = beta1*m[i] + (1-beta1)*(grad[i])
        v_t = beta2*v[i] + (1-beta2)*(grad[i]**2)
        val = (m_t)/(np.sqrt(v_t) + eps)
        w_t = (w[i]) - (lr*val) - (lr*weight_decay*w[i])
        new_w.append(w_t)
        new_m.append(m_t)
        new_v.append(v_t)
    new_w = np.array(new_w,dtype= float)
    new_m = np.array(new_m,dtype= float)
    new_v = np.array(new_v,dtype= float)
    ans = {
        "new_w":new_w,
        "new_m":new_m,
        "new_v":new_v
    }
    return ans