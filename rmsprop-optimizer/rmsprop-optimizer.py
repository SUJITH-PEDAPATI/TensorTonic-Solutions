import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    """
    Returns (new_w, new_s) with the same shapes as the inputs.
    """
    w = np.array(w, dtype=float)
    g = np.array(g, dtype=float)
    s = np.array(s, dtype=float)
    st = []
    wt = []
    for i in range(0,len(s)):
        val = (beta*s[i]) + (1-beta)*(g[i]*g[i])
        step_size = (lr)/(np.sqrt(val+eps))
        wt_val = (w[i]) - (step_size*g[i])
        st.append(val)
        wt.append(wt_val)
    return (wt,st)