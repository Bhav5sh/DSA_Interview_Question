class stack:
    def __init__(self, n, k) -> None:
        self.arr = [0]*n
        self.Top = [-1]*k
        self.next = [0]*n 
        self.freeSpot = 0

        for i in range(n):
            self.next[i] = i + 1
        
        self.next[n-1] = -1


    def push(self, val, sno):
        # check overflow 
        if self.freeSpot == -1:
            print('stack oevrflow')
            return False
        # find index, where we want to push in the arr
        index = self.freeSpot

        # update freespot
        self.freeSpot = self.next[index] 

        # insert in array
        self.arr[index] = val

        # update next
        self.next[index] = self.Top[sno - 1]

        # update top 
        self.Top[sno - 1] = index

        return True

    def pop(self, sno):
        # check underflow 
        if self.Top[sno - 1] == -1:
            print('stack underflow')
            return -1 
        
        # find index, where we want pop in the arr
        index = self.Top[sno - 1]
        
        # update top
        self.Top[sno - 1] = self.next[index]

        # pop value
        val = self.arr[index]

        # update next
        self.next[index] = self.freeSpot

        # update freespot
        self.freeSpot = index

        return val
    
    def top(self, sno):
        if self.Top[sno - 1] == -1:
            print('stack is empty')
            return -1
        return self.arr[self.Top[sno - 1]]

s1 = stack(10,3)
s1.push(2,1)
s1.push(3,1)
s1.push(5,2)
s1.push(6,2)
s1.push(8,1)
# print('pop from s1 ', s1.pop(1))
# print('pop from s2 ', s1.pop(2))
# print('pop from s2 ', s1.pop(2))
# print('pop from s2 ', s1.pop(2))
# print('pop from s1 ', s1.pop(1))
s1.push(9,1)
s1.push(10,1)
s1.push(11,2)
s1.push(16,2)
s1.push(18,1)
# print('pop from s1 ', s1.pop(1))
# print('pop from s2 ', s1.pop(2))
print('top of s1', s1.top(1))
print('top of s1', s1.top(2))

        