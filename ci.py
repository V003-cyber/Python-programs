def ci(p,r,t):
    a=(float)(p*(1+r/100)**t)
    ci=(float)(a-p)
    return ci
principle=float(input("Enter the principle amount: "))
rate=float(input("Enter the rate of interest: "))
time=float(input("Enter the time in years: "))
compond_interest=ci(principle,rate,time)
print("The compound interest is: Rs. ",compond_interest)