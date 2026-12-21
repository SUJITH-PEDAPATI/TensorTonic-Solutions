def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    orderingIndex = {}
    ans = []
    for i in range(0,len(ordering)):
        if ordering[i] not in orderingIndex:
            orderingIndex[ordering[i]] = i
    for val in values:
        if val in orderingIndex:
            ans.append(orderingIndex[val])
    return ans