
import numpy as np

def columnWiseSum(matrix: list) -> list:
    ans = []
    for j in range(len(matrix[0])):
        sum_ = 0
        for i in range(len(matrix)):
            sum_ += abs(matrix[i][j])
        ans.append(sum_)
    return ans


def rowWiseSum(matrix: list) -> list:
    ans = []
    for i in range(len(matrix)):
        sum_ = 0
        for j in range(len(matrix[0])):
            sum_ += abs(matrix[i][j])
        ans.append(sum_)
    return ans


def allSums(matrix: list) -> float:
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            total += abs(matrix[i][j])
    return total


def columnWiseSumL2(matrix: list) -> list:
    ans = []
    for j in range(len(matrix[0])):
        sum_ = 0
        for i in range(len(matrix)):
            sum_ += matrix[i][j] ** 2
        ans.append(sum_ ** 0.5)
    return ans


def rowWiseSumL2(matrix: list) -> list:
    ans = []
    for i in range(len(matrix)):
        sum_ = 0
        for j in range(len(matrix[0])):
            sum_ += matrix[i][j] ** 2
        ans.append(sum_ ** 0.5)
    return ans


def allSumsL2(matrix: list) -> float:
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            total += matrix[i][j] ** 2
    return total ** 0.5


def columnsWiseMax(matrix: list) -> list:
    ans = []
    for j in range(len(matrix[0])):
        maxi = 0
        for i in range(len(matrix)):
            maxi = max(maxi, abs(matrix[i][j]))
        ans.append(maxi)
    return ans


def rowWiseMax(matrix: list) -> list:
    ans = []
    for i in range(len(matrix)):
        maxi = 0
        for j in range(len(matrix[0])):
            maxi = max(maxi, abs(matrix[i][j]))
        ans.append(maxi)
    return ans


def allSumsMax(matrix: list) -> float:
    maxi = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            maxi = max(maxi, abs(matrix[i][j]))
    return maxi


def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:

    matrix = np.array(matrix, dtype=float)

    rows = len(matrix)
    cols = len(matrix[0])

    if norm_type == "l1":

        if axis == 0:
            sums = columnWiseSum(matrix)
            for j in range(cols):
                for i in range(rows):
                    if sums[j] != 0:
                        matrix[i][j] /= sums[j]

        elif axis == 1:
            sums = rowWiseSum(matrix)
            for i in range(rows):
                for j in range(cols):
                    if sums[i] != 0:
                        matrix[i][j] /= sums[i]

        else:
            total = allSums(matrix)
            for i in range(rows):
                for j in range(cols):
                    if total != 0:
                        matrix[i][j] /= total

    elif norm_type == "l2":

        if axis == 0:
            sums = columnWiseSumL2(matrix)
            for j in range(cols):
                for i in range(rows):
                    if sums[j] != 0:
                        matrix[i][j] /= sums[j]

        elif axis == 1:
            sums = rowWiseSumL2(matrix)
            for i in range(rows):
                for j in range(cols):
                    if sums[i] != 0:
                        matrix[i][j] /= sums[i]

        else:
            total = allSumsL2(matrix)
            for i in range(rows):
                for j in range(cols):
                    if total != 0:
                        matrix[i][j] /= total

    elif norm_type == "max":
        if axis == 0:
            maxima = columnsWiseMax(matrix)
            for j in range(cols):
                for i in range(rows):
                    if maxima[j] != 0:
                        matrix[i][j] /= maxima[j]

        elif axis == 1:
            maxima = rowWiseMax(matrix)
            for i in range(rows):
                for j in range(cols):
                    if maxima[i] != 0:
                        matrix[i][j] /= maxima[i]

        else:
            maximum = allSumsMax(matrix)
            for i in range(rows):
                for j in range(cols):
                    if maximum != 0:
                        matrix[i][j] /= maximum

    return matrix