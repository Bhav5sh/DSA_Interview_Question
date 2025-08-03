def longestApWithGivenDiff(arr, d):
    dp = {} # this store length of ap for curr element
    ans = 0

    for i in range(len(arr)):
        temp = arr[i] - d       # calculate just before elemenet of d common diference A.p
        tempAns = 0

        if temp in dp:
            tempAns = dp[temp]
        
        dp[arr[i]] = 1 + tempAns

        ans = max(ans, dp[arr[i]])
    
    return ans


arr = [1,5,7,8,5,3,4,2,1]
d = -2
# d = -3
print(longestApWithGivenDiff(arr, d))