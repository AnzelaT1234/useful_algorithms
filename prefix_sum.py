"""
Prefix sums are useful matrices that allow us to retrieve sums of sub matrices in O(1) time.
"""

def prefixSum(arr):
    p = [0]*(len(arr)+1)
    for i in range(len(arr)):
        p[i+1] = p[i] + arr[i]

    return p[1:]

def prefixSum2D(mat):
    """
    In this case, each element p[i][j] represents the sum of all the elements in the submatrix
    with top left corner mat[0][0] and bottom right corner mat[i][j]
    """
    # create a zero matrix with an extra row and column
    # the padding ensures there are no out of bounds errors in later calculations
    p = [[0]*(len(mat[0])+1) for _ in range(len(mat)+1)]

    for r in range(len(mat)):
        for c in range(len(mat[0])):
            p[r+1][c+1] = p[r][c+1] + p[r+1][c] + mat[r][c] - p[r][c]

    # remove padding and return the result
    p = [row[1:] for row in p]
    return p[1:]
