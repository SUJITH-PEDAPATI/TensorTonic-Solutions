import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    
    """Step-I: generate the samples"""
    ## Random Generator
    rng = np.random.default_rng(seed)
    samples = [i for i in range(N)]
    if (shuffle):
        rng.shuffle(samples)

    """Step-II: Divide the samples"""
    ## Our goal is to divide the n samples into k groups
    numOfGroupElements = N//k
    extraElem = N%k
    numOfElemsGroups = []
    for i in range(k):
        numOfElemsGroups.append(numOfGroupElements)
    for i in range(extraElem):
        numOfElemsGroups[i] += 1
    
    '''Step-III: Form a val_indx with the respective number of elements in it'''
    val_index = []
    index = 0
    for i in range(k):
        temp = []
        for j in range(numOfElemsGroups[i]):
            temp.append(samples[index])
            index += 1
        val_index.append(temp)

    '''StepIV - Preparing train_indx'''
    mappings = {}
    train_idx = []
    for val in val_index:
        temp = []
        for value in samples:
            if value not in val: temp.append(value)
        train_idx.append(temp)

    '''Step-V: Prepare the Dictionary'''
    ans = []
    for i in range(len(train_idx)):
        temp = {}
        temp["train_idx"] = train_idx[i]
        temp["val_idx"] = val_index[i]
        ans.append(temp)
    return ans
        
                
        
                
    
    
        
    
    