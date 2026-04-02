import numpy as np

def euclidean_distance(x, y):
    """
    Compute the Euclidean (L2) distance between vectors x and y.
    Must return a float.
    """
    x = np.array(x,dtype=float)
    y = np.array(y,dtype=float)
    return np.sqrt(np.sum((x-y)**2))

    