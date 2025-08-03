def solve(digits, ans, output, index, mapping):
    # base case
    if index >= len(digits):
        ans.append(output)
        return
    
    number = int(digits[index])
    value = mapping[number]
    for i in range(len(value)):
        output += value[i]
        solve(digits, ans, output, index + 1, mapping)
        output = output[:-1]

digits = '23'
ans = []
output = ''
index = 0
mapping = ['', '', 'abc', 'def', 'ghi', 'jkl', 'mno', ' pqrs', 'tuv','wxyz']
# if len(digits)==0:
#     return ans
solve(digits, ans, output, index, mapping)
print('map_value', ans)