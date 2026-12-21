import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    if not a or not a[0]:
        return []

    reshape_matrix=[]
    r,c=new_shape

    flat=[item for row in a for item in row]

    if len(flat)!=r*c:
        return []

    idx=0
    for i in range(r):
        new_row=[]
        for j in range(c):
            new_row.append(flat[idx])
            idx+=1
        reshape_matrix.append(new_row)

    return reshape_matrix

    
    return reshape_matrix

