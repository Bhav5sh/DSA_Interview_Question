def solve(nums1, nums2, index, swapped):
    # base case
    if index >= len(nums1):
        return 0
    
    ans = float('inf')
    prev1 = nums1[index - 1]
    prev2 = nums2[index - 1]

    if swapped:     # it means check previous indexes were swapped or not
        prev1, prev2 = prev2, prev1

    # no swap
    if nums1[index] > prev1 and nums2[index] > prev2:
        ans = solve(nums1, nums2, index + 1, 0)

    # swap
    if nums1[index] > prev2 and nums2[index] > prev1:
        ans = min(ans, 1 + solve(nums1, nums2, index + 1, 1))

    return ans  

def solveMem(nums1, nums2, index, swapped, dp):
    # base case
    if index >= len(nums1):
        return 0
    
    if dp[index][swapped] != -1:
        return dp[index][swapped]
    
    ans = float('inf')
    prev1 = nums1[index - 1]
    prev2 = nums2[index - 1]

    if swapped:     # it means check previous indexes were swapped or not
        prev1, prev2 = prev2, prev1

    # no swap
    if nums1[index] > prev1 and nums2[index] > prev2:
        ans = solveMem(nums1, nums2, index + 1, 0, dp)

    # swap
    if nums1[index] > prev2 and nums2[index] > prev1:
        ans = min(ans, 1 + solveMem(nums1, nums2, index + 1, 1, dp))

    dp[index][swapped] = ans 
    return dp[index][swapped]

def solveTab(nums1, nums2):
    n = len(nums1)
    # step 1: create dp array
    dp = [[0] * 2 for _ in range(n + 1)]

    # step 2: base case analysis and upadte

    # step 3: loop decide
    for index in range(n - 1, 0, -1):
        for swapped in range(1, -1, -1):
            ans = float('inf')
            prev1 = nums1[index - 1]
            prev2 = nums2[index - 1]

            if swapped:     # it means check previous indexes were swapped or not
                prev1, prev2 = prev2, prev1

            # no swap
            if nums1[index] > prev1 and nums2[index] > prev2:
                ans = dp[index + 1][0]

            # swap
            if nums1[index] > prev2 and nums2[index] > prev1:
                ans = min(ans, 1 + dp[index + 1][1])

            dp[index][swapped] = ans 

    return dp[1][0]

def solveSo(nums1, nums2):
    n = len(nums1)
    # step 1: create dp array
    # dp = [[0] * 2 for _ in range(n + 1)]
    swap = 0
    noSwap = 0
    currSwap = 0
    currNoSwap = 0

    # step 2: base case analysis and upadte

    # step 3: loop decide
    for index in range(n - 1, 0, -1):
        for swapped in range(1, -1, -1):
            ans = float('inf')
            prev1 = nums1[index - 1]
            prev2 = nums2[index - 1]

            if swapped:     # it means check previous indexes were swapped or not
                prev1, prev2 = prev2, prev1

            # no swap
            if nums1[index] > prev1 and nums2[index] > prev2:
                ans = noSwap

            # swap
            if nums1[index] > prev2 and nums2[index] > prev1:
                ans = min(ans, 1 + swap)

            # dp[index][swapped] = ans

            if swapped:
                currSwap = ans
            else:
                currNoSwap = ans

        swap = currSwap
        noSwap = currNoSwap 

    return min(swap, noSwap)

def miniSwapToMakeIncreasingSequence(nums1, nums2):
    nums1.insert(0, -1)
    nums2.insert(0, -1)
    # print(nums1)
    # print(nums2)
    swapped = 0
    # return solve(nums1, nums2, 1, swapped)

    # dp = [[-1] * 2 for _ in range(len(nums1))]
    # return solveMem(nums1, nums2, 1, swapped, dp)

    # return solveTab(nums1, nums2)

    return solveSo(nums1, nums2)

nums1 = [1,3,5,4]
nums2 = [1,2,3,7]
# nums1 = [1,3,5,4,6,10]
# nums2 = [1,2,3,7,8,9]
print(miniSwapToMakeIncreasingSequence(nums1, nums2))