def sum_arrat(a):
    sum=0
    n=len(a)
    for i in range(n):
        sum=sum+a[i]

    return sum

array=list(map(int,input("Enter array  elements : ").split(',')))
print(sum_arrat(array))