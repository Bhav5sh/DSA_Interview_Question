def mincostTomakevalid(expression):
    # step 1: size of expression is odd, we can never make it valid
    if len(expression) % 2 == 1:
        return -1
    
    stack = []
    # remove valid part from give exprssion
    for i in range(len(expression)):
        if expression[i] == "{":
            stack.append(expression[i])
        else: # for "}" 
            if stack and stack[-1] == "{":
                stack.pop()
            else:
                stack.append(expression[i])
    
    open_bracket_count = 0
    close_bracket_count = 0
    
    # stack contain invalid part, count "{" and "}" from invalid part
    while stack:
        if stack[-1] == "{":
            open_bracket_count += 1
        
        if stack[-1] == "}":
            close_bracket_count += 1
        
        stack.pop()

    # return (a + 1)/2 + (b + 1)/2

    return (open_bracket_count + 1)//2 + (close_bracket_count + 1)//2


expression = "}}}}}}}}}{{{{}}}}}"
min_cost = mincostTomakevalid(expression)
if min_cost == -1:
    print('expression is not valid')
else:
    print(min_cost)