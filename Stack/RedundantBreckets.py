def isRedundantBreckets(expression):
    stack = []

    for i in range(len(expression)):
        if expression[i] == '(' or expression[i] == '+' or expression[i] == '-' or expression[i] == '*' or expression[i] == '/':
            stack.append(expression[i])
        elif expression[i] == ')':
            if stack[-1] == '+' or stack[-1] == '-' or stack[-1] == '*' or stack[-1] == '/':   # condition for not redundant brackets
                # pop all operators in between ( +,-,*,/ ) brackets 
                while stack[-1] != '(':
                    stack.pop()

                # pop "(" from corresponding ")"
                stack.pop()
                
            else: # redundant bracket is avaliable
                return True
    
    return False


expression = "((b+h)*(y/k) - (a * a) / (v /r) * (e + m)) - (f * b)"

if isRedundantBreckets(expression):
    print('expression is contain redundants brackets')
else:
    print('expression is not contain redundants brackets')
