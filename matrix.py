import numpy as np
def add_matrix(r ,c):
    matrix=[]
    for i in range(r):
        row=[]
        for j in range(c):
            element=int(input(f"Enter element at position [{i}][{j}] : ",))
            row.append(element)
        matrix.append(row)

    matrix2=[[4,3],[2,1]]
    sum=np.add(matrix,matrix2)
    dif=np.subtract(matrix,matrix2)

    return sum  ,  dif

rows=int(input("Enetr number of rows : "))
col=int(input("Enter number of columns : "))
print(add_matrix(rows,col))