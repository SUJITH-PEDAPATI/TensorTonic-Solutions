import numpy as np

def split_classes(y: list, split_mask: list):
    mappings = {}
    for i in range(0,len(split_mask)):
        if split_mask[i] not in mappings:
            mappings[split_mask[i]] = []
        mappings[split_mask[i]].append(y[i])
    return mappings

def getAll(y: list) -> float:
    sum = 0.0
    mappings = {}
    for val in y:
        if val not in mappings:
            mappings[val] = []
        mappings[val].append(val)
    for key,val in mappings.items():
        indi = (len(val)/len(y))
        sum += (indi*np.log2(indi))
    return -sum
    
def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    mappings = split_classes(y,split_mask)
    # n_left = len(mappings[True])
    # n_right = len(mappings[False])
    n_left = len(mappings.get(True,[]))
    n_right = len(mappings.get(False,[]))
    n_t = n_left + n_right
    h_y = getAll(y)
    h_y_left = 0
    h_y_right = 0
    if (n_left != 0): h_y_left = getAll(mappings[True])
    if (n_right != 0): h_y_right = getAll(mappings[False])
    return h_y - ((n_left/n_t)*(h_y_left)) - ((n_right/n_t)*(h_y_right))