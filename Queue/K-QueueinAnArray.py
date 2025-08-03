class K_Queue:
    def __init__(self, n, k):
        self.arr = [0]*n
        self.front = [-1]*k
        self.rear = [-1]*k
        self.next =  [i + 1 for i in range(n)]
        self.next[-1] = -1
        self.freeSpot = 0
        
    def push(self, qn, data):
        # check overflow condition
        if self.freeSpot == -1:
            print(f'queue{qn} is full')
            return False
        # index, where we want to insert
        index = self.freeSpot

        # update freesopt
        self.freeSpot = self.next[index]

        # for first element
        if self.front[qn - 1] == -1:
            self.front[qn - 1] = index
        else:
            self.next[self.rear[qn - 1]] = index

        # now index is fill with data, so there is now free slot avaliable  
        self.next[index] = -1

        # update rear
        self.rear[qn - 1] = index

        # push element
        self.arr[index] = data
        print(self.arr)
        print('next', self.next)
        return True
    
    def pop(self, qn):
        # check underflow condition
        if self.front[qn - 1] == -1:
            print(f'queue{qn} is empty')
            return -1
        
        # find index , where we want to pop
        index = self.front[qn - 1]
        
        # update front
        self.front[qn - 1] = self.next[index]

        # manage freespot
        self.next[index] = self.freeSpot
        self.freeSpot = index

        # return delete element
        print('pop next ',self.next)
        # print('front', self.front)
        return self.arr[index]
    
    
    def get_front(self, qn):
        if self.front[qn - 1] == -1:
            print(f'queue{qn} is empty')
            return -1
        return self.arr[self.front[qn - 1]]
    
kq1 = K_Queue(10,3)
kq1.push(1,5)
kq1.push(1,10)
kq1.push(2,15)
kq1.push(2,20)
kq1.push(1,25)

# print(kq1.get_front(1))
print('fornt value of queue 1', kq1.get_front(1))
print('fornt value of queue 2', kq1.get_front(2))
kq1.pop(1)
print('fornt value of queue 1', kq1.get_front(1))
kq1.pop(1)
print('fornt value of queue 1', kq1.get_front(1))
kq1.pop(1)
print('fornt value of queue 1', kq1.get_front(1))