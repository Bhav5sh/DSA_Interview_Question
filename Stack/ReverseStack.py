def insertAtBottom(stack, val):
    # base case
    if len(stack) == 0:
        stack.append(val)
        return
    
    num = stack.pop()
    
    # recursion call
    insertAtBottom(stack, val)

    stack.append(num)


def reverse_stack(stack):
    # base case
    if len(stack) == 0:
        return

    num = stack[-1]
    stack.pop()

    # recursion  call
    reverse_stack(stack)

    insertAtBottom(stack, num)


stack = [9,7,4,3]
reverse_stack(stack)
print(stack)