import numpy as np

def split_batches(shuffled: list, batch_size: int, drop_last: bool) -> list:
    lenX = len(shuffled)
    ans = []
    batches = lenX // batch_size
    last_elements = lenX % batch_size

    index = 0
    for i in range(batches):
        temp = []
        for j in range(batch_size):
            temp.append(shuffled[index])
            index += 1
        ans.append(temp)

    if (last_elements != 0):
        temp = []
        for i in range(index, lenX):
            temp.append(shuffled[i])
        ans.append(temp)

        if (drop_last): ans.pop()

    return ans

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    rng = np.random.default_rng(seed)

    indices = list(range(len(X)))
    rng.shuffle(indices)

    shuffledListX = [X[i] for i in indices]
    shuffledListY = [y[i] for i in indices]

    fans = []
    batchX = split_batches(shuffledListX, batch_size, drop_last)
    batchY = split_batches(shuffledListY, batch_size, drop_last)

    for i in range(len(batchX)):
        yield np.array(batchX[i]), np.array(batchY[i])