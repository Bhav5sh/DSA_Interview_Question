stack = [14, 16, 3, 4, 5, 6, 7, 8]

def insertAtBottom(stack, val):

    # base case 
    if len(stack) == 0:
        stack.append(val)
        return
    
    num = stack[-1]
    stack.pop()
    
    # recursive call
    insertAtBottom(stack, val)


    stack.append(num)


val = 10
insertAtBottom(stack, val)

print(stack)