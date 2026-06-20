def greatest(a,b):
    if a>b:
        return a 
    elif b>a:
        return b
    else:
        return "Both numbers are equal"
    
num1=int(input("Enter the First Number : "))
num2=int(input("Enter the second number  :"))
print("The Greatest Number is : ",greatest(num1,num2))