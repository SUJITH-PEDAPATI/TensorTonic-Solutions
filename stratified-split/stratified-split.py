# import numpy as np
# def get_test_train(mapping,index,val):
#     test = []
#     train = []
#     for i in range(0,len(mapping[val])):
#         if i in index: 
#             test.append(mapping[val][i])
#         else:
#             train.append(mapping[val][i])
#     return test,train

# def get_keys(mapping,values):
#     keys = []
#     for val in values:
#         if val in mapping[0]:
#             keys.append(0)
#         else:
#             keys.append(1)
#     return keys
    
# def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
#     """
#     Returns a dictionary with X_train, X_test, y_train, and y_test.
#     """
#     mapping = {}
#     for i in range(0,len(y)):
#         if y[i] not in mapping:
#             mapping[y[i]] = []
#         mapping[y[i]].append(i)
#     size_of_each_class = [len(mapping[0]),len(mapping[1])]
#     n_test_0 = int(np.round(size_of_each_class[0]*test_size))
#     n_test_1 = int(np.round(size_of_each_class[1]*test_size))

#     rng = np.random.default_rng(seed)
#     index_0 = np.arange(size_of_each_class[0])
#     rng.shuffle(index_0)
#     index_0 = index_0[:n_test_0]
#     test_0,train_0 = get_test_train(mapping,index_0,0)

#     index_1 = np.arange(size_of_each_class[1])
#     rng.shuffle(index_1)
#     index_1 = index_1[:n_test_1]
#     test_1,train_1 = get_test_train(mapping,index_1,1)
    
#     test_0 = np.array(test_0,dtype=int)
#     train_0 = np.array(train_0,dtype=int)
#     test_1 = np.array(test_1,dtype=int)
#     train_1 = np.array(train_1,dtype=int)

#     X_train = np.union1d(train_0,train_1)
#     X_test = np.union1d(test_0,test_1)

#     y_train = np.array(get_keys(mapping,X_train),dtype=int)
#     y_test = np.array(get_keys(mapping,X_test),dtype=int)

#     ans = {
#         "X_train":np.array(X)[X_train],
#         "X_test":np.array(X)[X_test],
#         "y_train":y_train,
#         "y_test":y_test
#     }
#     return ans
import numpy as np

def get_test_train(mapping,index,val):
    test = []
    train = []
    for i in range(0,len(mapping[val])):
        if i in index:
            test.append(mapping[val][i])
        else:
            train.append(mapping[val][i])
    return test,train

def get_keys(mapping,values):
    keys = []
    for val in values:
        for key in mapping:
            if val in mapping[key]:
                keys.append(key)
                break
    return keys

def stratified_split(X: list, y: list, test_size: float = 0.2, seed: int = 42) -> dict:
    mapping = {}
    for i in range(0,len(y)):
        if y[i] not in mapping:
            mapping[y[i]] = []
        mapping[y[i]].append(i)
    rng = np.random.default_rng(seed)
    X_train = np.array([],dtype=int)
    X_test = np.array([],dtype=int)
    
    for val in sorted(mapping):
        size_of_each_class = len(mapping[val])
        n_test = int(np.round(size_of_each_class*test_size))
        index = np.arange(size_of_each_class)
        rng.shuffle(index)
        index = index[:n_test]
        test,train = get_test_train(mapping,index,val)
        test = np.array(test,dtype=int)
        train = np.array(train,dtype=int)

        X_train = np.union1d(X_train,train)
        X_test = np.union1d(X_test,test)

    y_train = np.array(get_keys(mapping,X_train))
    y_test = np.array(get_keys(mapping,X_test))

    ans = {
        "X_train":np.array(X)[X_train],
        "X_test":np.array(X)[X_test],
        "y_train":y_train,
        "y_test":y_test
    }
    return ans