import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    sum = 0.0
    for i in range(0,len(x)):
        sum += (x[i]*p[i])
    return sum