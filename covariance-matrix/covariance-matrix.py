import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    x = np.asarray(X, dtype = float)
    N, D = x.shape
    u = np.mean(x, axis = 0)

    xc = x - u

    numerator = np.matmul(xc.T, xc)

    denominator = N - 1

    return numerator/denominator

    
    