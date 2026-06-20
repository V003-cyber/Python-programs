def odd_even(a):
    eve=[]
    odd=[]
    n=len(a)
    for i in range(n):
        if a[i] % 2 == 0 :
            res =eve.append(a[i])
        if a[i]%2!=0:
            res=odd.append(a[i])
    
    return eve , odd


arr=list(map(int,input("Enter list items : ").split(',')))
print(odd_even(arr))