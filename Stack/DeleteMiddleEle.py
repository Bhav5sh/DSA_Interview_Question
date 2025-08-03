stack = [2, 3, 4, 9, 6, 7, 8]
size = len(stack)

def delete_Middle(stack, count):
    # base case
    if count == size//2:
        stack.pop()
        return
    
    num = stack[-1]
    stack.pop()

    # recursive call
    delete_Middle(stack, count + 1)

    stack.append(num)

    

count = 0
delete_Middle(stack, count)

print(stack)