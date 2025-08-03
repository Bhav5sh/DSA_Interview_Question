def sorted_insert(stack, val):
    # base case
    if len(stack) == 0:
        stack.append(val)
        return
    
    if stack[-1] <= val:
        stack.append(val)
        return
    
    num = stack.pop()

    # recursion call
    sorted_insert(stack, val)

    stack.append(num)


def sort_stack(stack):
    # base case
    if len(stack) == 0:
        return
    
    num = stack.pop()

    # recursion call
    sort_stack(stack)

    sorted_insert(stack, num)

stack = [903,-97,99,-221,590]
sort_stack(stack)
print(stack)