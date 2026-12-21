def calculate_matrix_mean(a: list[list[float]], mode: str) -> list[float]:
    if not a or not a[0]:
        return []
    
    means=[]

    if mode=='row':
        for i in range(len(a)):
            sum=0.0
            for j in range(len(a[0])):
                sum+=a[i][j]
            means.append(sum/len(a[0]))
    else:
        for i in range(len(a[0])):
            sum=0.0
            for j in range(len(a)):
                sum+=a[j][i]
            means.append(sum/len(a))
        
    return means
