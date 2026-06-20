def largest_arr(a):
    max_val=0
    n=len(a)
    for i in range(n):
        if a[i]>max_val : 
            max_val=a[i]

    print('Largest Element of the Array is' ); return  max_val
arr=list(map(int,input("Enter array elements : ").split(',')))
print(largest_arr(arr))