import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    mappings = {}
    for val in tokens:
        if val not in mappings:
            mappings[val] = 0
        mappings[val] += 1
    ans = []
    for val in vocab:
        if val not in mappings:
            ans.append(0)
        else:
            ans.append(mappings[val])
    return np.array(ans,dtype=int)