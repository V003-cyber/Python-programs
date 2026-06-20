def pos_neg(a):
    pos=[]
    neg=[]
    n=len(a)
    for i in range(n):
        if a[i]>0:
            pos.append(a[i])
        if a[i]<0:
            neg.append(a[i])
    
    return pos , neg

arr=list(map(int,input("Enter list items : ").split(',')))
print(pos_neg(arr))