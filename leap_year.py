def leap(year):
    result=bool(False)
    if year%4==0 and year%100!=0 or year%400==0:
        result=bool(True)

    return result
y=int(input("Enter year to be checked : "))
if leap(y)==True:
    print("Given year is leap year")
else:
    print("Given year not a leap year")