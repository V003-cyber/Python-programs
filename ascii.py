def ASCII(c):
    length=len(c)
    if length==1:
        return int(ord(c))
    
    return None

character=input("Enter a character : ")
print("Ascii value of the ",character , " is " ,ASCII(character))