def power(a, b):
    # base case 
    if b == 0:
        return 1
    if  b == 1:
        return a
    
    # rescursiive call
    ans = power(a, b//2)

    # 1 case solve ker liya
    if b%2 == 0:
        return ans*ans
    else:
        return a*ans*ans

a = int(input("base val"))
b = int(input('power'))
ans = power(a, b)
print(f'{b} power of {a} is {ans}')


