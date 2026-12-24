import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    if len(v1)!=len(v2) or len(v1)==0:
        return 0.0

    dot_prod=sum(a*b for a,b in zip(v1,v2))
    v1_abs=np.sqrt(sum(a*a for a in v1))
    v2_abs=np.sqrt(sum(b*b for b in v2))

    if v1_abs==0.0 or v2_abs==0.0:
        return 0.0

    return dot_prod/(v1_abs*v2_abs)

    

    