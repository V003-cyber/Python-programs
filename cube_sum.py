def cube_sum(n):
    c=int((n * (n+1) // 2) ** 2)
    return c

num=int(input("Enter no. of terms : "))
print("Cube Sum  till " , num ," is " , cube_sum(num))