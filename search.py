def search_element(a , s):
    n=len(a)
    id1=None
    for i in range(n):
        if a[i] == s : 
            id1=i
    if id1 is not None :
        return 'Element Found at index : ' , id1
    else :
        return 'Element not Found'
arr=list(map(int,input("Enter list items : ").split(',')))
search=int(input("Enter item to be searched in the list : "))
print(search_element(arr , search))