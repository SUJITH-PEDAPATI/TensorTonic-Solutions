def random_forest_vote(predictions: list) -> list:
    """
    Returns the majority-vote label for every sample.
    """
    result = []
    for j in range(len(predictions[0])):
        mappings = {}
        for i in range(len(predictions)):
            val = predictions[i][j]
            if val not in mappings:
                mappings[val] = 0
            mappings[val] += 1
        maxValue = 0
        ans = None
        for key, value in mappings.items():
            if value > maxValue:
                maxValue = value
                ans = key
            elif value == maxValue and key < ans:
                ans = key
        result.append(ans)
    return result