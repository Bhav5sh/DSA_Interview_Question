import bisect

def solveOptimally(n, arr):
    if n == 0:
        return 0
    
    ans = []
    ans.append(arr[0])

    for i in range(1, n):
        if arr[i] > ans[-1]:
            ans.append(arr[i])
        else:
            index = bisect.bisect_left(ans, arr[i])
            arr[index] = arr[i]
    
    return len(ans)

def russianDoll(envelopes):
    envelopes.sort(key = lambda x: (x[0], -x[1]))       # sort evvelopes in increasing order of width 
    # and if width same sort in decreasing order of height

    height = []
    for w, h in envelopes:
        height.append(h)

    n = len(height)
    return solveOptimally(n, height)

envelopes = [(5,4),(6,4),(6,7),(2,3)]
print(russianDoll(envelopes))
