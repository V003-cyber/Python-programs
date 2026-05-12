def arraysum(arr):
    sum=0
    a=len(arr)
    for i in range(a):
        sum=sum+arr[i]
    
    return sum

ar=list(map(int,input("Enter elements of the array").split(',')))
print("Sum of the elements=",arraysum(ar))
