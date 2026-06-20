def simple_interest(p,r,t):
    c=(float)(p*r*t)/100
    return c
principal=(float)(input("Enter the principal amount: "))
rate=(int)(input("Enter the rate of interest : "))
time=(int)(input("Enter the time in years : "))
interet=simple_interest(principal,rate,time)
print("The simple interest is : ",interet)    