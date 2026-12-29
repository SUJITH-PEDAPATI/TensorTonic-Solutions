def k_means_centroid_update(points: list, assignments: list, k: int) -> list:
    """
    Returns one updated centroid for each cluster.
    """
    mappings = {}
    for i in range(0,len(assignments)):
        if assignments[i] not in mappings:
            mappings[assignments[i]] = []
        mappings[assignments[i]].append(points[i])
    ans = []
    for cluster in range(0,k):
        centroid = []
        if cluster not in mappings:
            for i in range(0,len(points[0])):
                centroid.append(0.0)
            ans.append(centroid)
            continue
        # x_coord = 0
        # y_coord = 0
        # for val in mappings[cluster]:
        #     x_coord += val[0]
        #     y_coord += val[1]
        # centroid = []
        # centroid.append(x_coord/len(mappings[cluster]))
        # centroid.append(y_coord/len(mappings[cluster]))
        # ans.append(centroid)

        for i in range(0,len(points[0])):
            coord = 0
            for val in mappings[cluster]:
                coord += val[i]
            centroid.append(coord/len(mappings[cluster]))
        ans.append(centroid)
    return ans