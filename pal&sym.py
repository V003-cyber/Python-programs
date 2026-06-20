def palindrome(s):
    i, j = 0, len(s)-1
    is_palindrome=True
    while i < j:
        if s[i] != s[j] :
            is_palindrome=False
            break 

        i += 1
        j -= 1
    
    return "Palindrome" if is_palindrome else "not Palindrome"

def symmetrical(s):
    half=len(s) // 2
    sym=True
    for i in range(half):
        if len(s)%2 == 0 :
            if s[i] != s[i+half] :
                sym=False
                break
           
        else:
            if s[i] != s[i + half  + 1] :
              sym=False
              break
    
    return "Symmetrical" if sym else "not Symmetrical"



str=input("Enter the String  : ")
print(palindrome(str))
print(symmetrical(str))    