def matrix_product(a):
    p=1
    n=len(a)
    for i in range(n):
        p=p*a[i]
    
    return p

arr=list(map(int,input("Enter list items : ").split(',')))
print("The product of all list items = " , matrix_product(arr))