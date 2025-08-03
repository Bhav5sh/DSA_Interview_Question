def solve(str, output, index, ans):
    if index >= len(str):
        if len(output)>0:
            ans.append(output)
        return 

    # exclude 
    solve(str, output, index + 1, ans)

    # include
    element = str[index]
    output += element
    solve(str, output, index + 1, ans)


str = 'abc'
ans = []
output = ''    # strings are immutable 
index = 0

solve(str, output, index, ans )   # when we call solve method with ouput string, means we pass copy of output.
print('subsequence is', ans)      