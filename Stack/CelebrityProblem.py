def findCelebrity(arr):
    n = len(arr)
    persons = len(arr)
    stack = [i for i in range(persons)]

    while len(stack) != 1:
        a = stack.pop()
        b = stack.pop()

        if arr[a][b] == 1:
            stack.append(b)
        else:
            stack.append(a)

    celebrity = stack[-1]
    count_zero = 0
    count_one = 0
    
    for i in range(n):
        if arr[i][celebrity] == 1:
            count_one += 1
        
        if arr[celebrity][i] == 0:
            count_zero += 1

    if count_zero == n and count_one == n-1:
        return celebrity
    return -1

            
arr = [[0,1,1],[0,0,1],[0,0,0]]
person = findCelebrity(arr) 
print(person)