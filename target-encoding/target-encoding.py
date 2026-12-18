def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    mappings = {}
    for i in range(0,len(categories)):
        if categories[i] not in mappings:
            mappings[categories[i]] = []
        mappings[categories[i]].append(targets[i])
    
    for key,value in mappings.items():
        mappings[key] = sum(value)/len(value)
    result = []
    for category in categories:
        result.append(mappings[category])
    return result