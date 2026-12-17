import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    pmf_ = pmf(n, p, k)
    cdf_ = 0
    for i in range(k+1):
        cdf_ += pmf(n, p, i)

    return {"pmf":pmf_, "cdf": cdf_}
    


def pmf(n, p, k):
    return math.comb(n,k) * (p**k) * ((1-p)**(n-k))
    