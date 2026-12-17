import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """

    # Numpy Broadcasting
    # x = np.asarray(x, dtype = float)
    # p = np.asarray(p, dtype = float)
    
    # Ex = np.sum(x*p)



    # Loops
    Ex = 0
    for xi, pi in zip(x, p):
        Ex += xi*pi

    return Ex

    