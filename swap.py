def swap_elements(a , n1 , n2):
    temp=0
    n=len(a)
    id1=None
    id2=None
    for i in range(n):
        if a[i]==n1:
            id1=i
        elif a[i]==n2:
            id2=i
    if  id1 is not None and id2 is not None :
        temp=a[id1]
        a[id1]=a[id2]
        a[id2]=temp
    return a

arr=list(map(int,input("Enter elements : ").split(',')))
num1=int(input("Enter first element to be swapped : "))
num2=int(input("Enter second element to be swapped : "))
print(swap_elements(arr,num1,num2))