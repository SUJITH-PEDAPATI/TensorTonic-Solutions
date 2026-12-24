import numpy as np

def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    g_clipped = []
    val = 0
    g = np.array(g,dtype = float)
    flattened = g.flatten()
    for i in range(0, len(flattened)):
        val += flattened[i]**2
    g_norm = np.sqrt(val)
    if ( g_norm <= max_norm): return np.array(g)
    for i in range(0,len(g)):
        val = g[i] * (max_norm/g_norm)
        g_clipped.append(val)
    return np.array(g_clipped)