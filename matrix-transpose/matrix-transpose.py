import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A_t = np.zeros((len(A[0]), len(A)))
    for i in range(A_t.shape[1]):
        for j in range(A_t.shape[0]):
            A_t[j][i] = A[i][j]
    return A_t
