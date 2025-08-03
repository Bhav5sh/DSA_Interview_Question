def checkPalidrome(str, i, j):
    # base case
    if i>j:
        return True
    
    if str[i] != str[j]:
        return False
    
    # rescursive call 
    return checkPalidrome(str, i+1, j-1)


str = 'bookoob'
ans  =  checkPalidrome(str, 0, len(str)-1)
if ans:
    print('Palidrome hai')
else:
    print('palidrome nai hai')