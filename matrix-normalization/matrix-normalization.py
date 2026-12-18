import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """

    matrix = np.asarray(matrix)
    n, d = matrix.shape

    if norm_type == "l1":
        # norm = np.sum(abs(matrix), axis = axis, keepdims = True)

        if axis == None:
            norm = np.sum(abs(matrix))

        elif axis == 0:
            norm = np.zeros((1, d))
            for i in range(n):
                for j in range(d):
                    norm[0][j] += abs(matrix[i][j])


        else:
            norm = np.zeros((n, 1))
            for i in range(n):
                for j in range(d):
                    norm[i][0] += abs(matrix[i][j])
            
        

    elif norm_type == "l2":
        norm_ = np.sum(np.multiply(matrix, matrix), axis = axis, keepdims = True)
        norm = np.sqrt(norm_)

    else:
        norm = np.max(abs(matrix), axis = axis, keepdims = True)
     
    norm = np.where(norm == 0, 1, norm)
    return matrix/norm

    
    