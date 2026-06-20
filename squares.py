def sum_squares(n):
    s=int(n * (n+1) * (2*n+1) // 6)

    return s

num=int(input("Enter no. of terms : "))
print("Sum of Squares till " , num  ," is " , sum_squares(num))