def generate_fibo(n):
    if n<=0:
        return []
    elif n==1:
        return[0]
    
    fibo_sequence =[0,1]
    for i in range(2,n):
        next_term = fibo_sequence[-1] + fibo_sequence[-2]
        fibo_sequence.append(next_term)
    return fibo_sequence


num=int(input("Enter the number of terms for the seriees : "))
print(generate_fibo(num))