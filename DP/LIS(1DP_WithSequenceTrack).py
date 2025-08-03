def LIS(arr):
    n = len(arr)

    dp = [0] * n
    longest = 0

    for i in range(n):
        j = i - 1

        flag = True
        while j >= 0:
            if arr[i] > arr[j]:
                dp[i] = max(dp[i], 1 + dp[j])
                flag = False

            j -= 1

        if flag:
            dp[i] = 1
        
        longest = max(longest, dp[i])
    
    return longest

arr = [5,8,3,7,9,1]
arr = [9,1,10,4,21,13,6,89,31,90]
print(LIS(arr))        