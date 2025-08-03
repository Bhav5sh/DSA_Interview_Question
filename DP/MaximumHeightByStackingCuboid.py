def check(base, newBox):

    if (newBox[0] <= base[0] and
        newBox[1] <= base[1] and
        newBox[2] <= base[2]
        ):
        return True
    else:
        return False

def solveTabSo(cuboids):
    n = len(cuboids)

    currRow = [0] * (n + 1)
    nextRow = [0] * (n + 1)

    for curr in range(n - 1, -1, -1):
        for prev in range(curr - 1, -2, -1):
            take = 0
            if prev == -1 or check(cuboids[curr], cuboids[prev]):
                take = cuboids[curr][2] + nextRow[curr + 1]

            notTake = 0 + nextRow[prev + 1]

            currRow[prev + 1] = max(take, notTake)

        nextRow = currRow

    return nextRow[0] 

def maximumHeightBystackingcuboid(cuboids):
    
    for cuboid in cuboids:
        cuboid.sort()
    
    cuboids.sort()
    
    return solveTabSo(cuboids)

cuboids = [[50,45,20],[95,37,53],[45,23,12]]
print(maximumHeightBystackingcuboid(cuboids))