def recursive_fibo(n):
    if n<=1:
        return n
    else:
        return recursive_fibo(n-1) + recursive_fibo(n-2)
    
num=int(input("Enter the number of terms for the series : "))
if num<=0 : 
    print("Please enter a positive number")
else:
    print("Fibonacci Series : ")
    for i in range(num): 
        print(recursive_fibo(i), end=" ")