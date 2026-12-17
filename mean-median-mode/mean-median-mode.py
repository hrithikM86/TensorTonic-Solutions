from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x.sort()
    x = np.asarray(x)
    length, = x.shape
    
    # Mean
    summation = 0
    for nums in x:
        summation += nums
    mean = summation/length

    # Mode

    dict = Counter(x)
    mode = sorted([(k, v) for k, v in dict.items()], key = lambda x: x[1], reverse = True)[0][0]

    # Median
    if length % 2 == 1:
        median = x[length//2]
    else:
        median =( x[length//2-1] + x[length//2])/2

    return {"mean":mean, "median": median, "mode":mode}
    
    
    

    