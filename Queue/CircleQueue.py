class Circlequeue:
    def __init__(self, s):
        self.arr = [-1]*s
        self.front = -1
        self.rear = -1
        self.size = s
    
    def enqueue(self, data):
        # check for queue is full
        if (self.rear == self.size - 1 and self.front == 0) or (self.front != 0 and self.rear == (self.front - 1) % (self.size -1)):
            print('queue is full')
            return False
        
        # for first element
        if self.front == -1:
            self.front = self.rear = 0
        elif self.rear == self.size - 1 and self.front != 0:    # to maintain circuler nature
            self.rear = 0
        else:  # normal flow
            self.rear += 1

        self.arr[self.rear] = data
        print(self.arr)
        return True

    def deueue(self):
        # check for queue empty
        if self.front == -1:
            print('queue is empty')
            return -1
        
        frontVal = self.arr[self.front]
        self.arr[self.front] = -1

        # single element is present
        if self.front == self.rear:
            self.front = self.rear = -1
        elif self.front == self.size - 1:      # to maintain circuler nature
            self.front = 0
        else: # normal flow
            self.front += 1

        return frontVal
    
    def get_front(self):
        # check for empty
        if self.front == -1:
            print('queue is empty')
            return -1      
        return self.arr[self.front]
    
    def is_empty(self):
        return self.front == -1
    

cq1 = Circlequeue(5)
cq1.enqueue(10)
cq1.enqueue(20)
cq1.enqueue(30)
cq1.enqueue(40)
cq1.enqueue(50)

print('front value', cq1.get_front())
cq1.deueue()
cq1.enqueue(60)
print('front value', cq1.get_front())
cq1.deueue()
print('front value', cq1.get_front())
cq1.deueue()
print('front value', cq1.get_front())
cq1.deueue()
print('front value', cq1.get_front())
cq1.deueue()
print('front value', cq1.get_front())



