string = "((((((({{{{{[[[[[[({})]]]]]]}}}}})))))))"


def Valid_parentheses(string):
    stack = []

    for i in range(len(string)):

        if string[i] == '[' or string[i] == '(' or string[i] == '{':
            stack.append(string[i])
        else:
            if stack:
                if (string[i] == ']' and stack[-1] == '[') or (string[i] == ')' and stack[-1] == '(') or (string[i] == '}' and stack[-1] == '{'):
                    stack.pop()
                else:
                    return False
            else:
                return False
        

    if len(stack) == 0:
        return True
    else:
        return False

print('string is valid', Valid_parentheses(string))