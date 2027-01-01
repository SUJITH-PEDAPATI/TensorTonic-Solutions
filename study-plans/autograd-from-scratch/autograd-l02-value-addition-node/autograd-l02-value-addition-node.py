def value_addition_node(left: dict, right: dict, output_id: str) -> dict:
    """
    Returns an addition node with id, data, grad, op, and the original parents.
    """
    leftVal = left["data"]
    rightVal = right["data"]
    parents = [left,right]
    ans = {
        "id": output_id,
        "data": leftVal+rightVal,
        "grad": 0.0,
        "op": "+",
        "parents": parents
    }
    return ans
