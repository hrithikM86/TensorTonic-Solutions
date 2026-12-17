import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    x = np.asarray(x)
    pmf = np.zeros((x.shape))

    for i in range(len(x)):
        if x[i] == 1:
            pmf[i] = p
        else:
            pmf[i] = 1-p

    return {"pmf":pmf, "mean": p, "variance": p*(1-p)}
    