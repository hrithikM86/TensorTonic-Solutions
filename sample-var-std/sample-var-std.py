import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x, dtype = float)
    n, = x.shape
    mean = np.mean(x)

    numerator = np.sum((x - mean)**2)
    denominator = n - 1

    variance =  numerator/denominator
    std = np.sqrt(variance)

    return {"variance": variance, "standard_deviation": std}

    