def arraysum(arr):
    sum=0
    a=len(arr)
    max=arr[0]
    for i in range(a):
        if max < arr[i]:
            max=arr[i]
    
    return max

ar=list(map(int,input("Enter elements of the array").split(',')))
print("Largest element = ",arraysum(ar))
