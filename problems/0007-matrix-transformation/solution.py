import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:

    if not A or not A[0] or not T or not T[0] or not S or not S[0]:
        return -1

    if len(T)!=len(T[0]) or len(S)!=len(T[0]):
        return -1

    if np.isclose(np.linalg.det(T),0) or np.isclose(np.linalg.det(S),0):
        return -1

    if len(T[0])!=len(A) and len(A[0])!=len(S[0]):
        return -1

    transform_matrix=[]
    inv_T=np.linalg.inv(T)
    np_A=np.array(A)
    np_S=np.array(S)
    transform_matrix=inv_T@A@S
        


    return transform_matrix