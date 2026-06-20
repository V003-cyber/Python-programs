def armstong(n):
    sum=0
    power=len(str(n))
    tmp=n
    while tmp>0:
        d=tmp%10
        sum+=d**power
        tmp=tmp//10
    if n==sum:
        print(n,"is an armstront number")
    else:
        print (n,"is not an armstrong number")
num=int(input("Enter a number : "))
armstong(num)