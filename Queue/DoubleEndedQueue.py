class deque:
    def __init__(self, n):
        self.arr = [-1]*n 
        self.front = -1
        self.rear = -1
        self.size = n
    
    def push_front(self, data):
        # check queue is empty or not
        if (self.front == 0 and self.rear == self.size - 1)  or (self.front != 0 and self.rear == (self.front - 1) % (self.size -1)):
            print('queue is empty')
            return False
        # for first element
        if self.front == -1:
            self.front = self.rear = 0
        elif self.front == 0 and self.rear != self.size - 1:  # to maintain cyclic nature
            self.front = self.size - 1
        else: # normal flow
            self.front -= 1
        
        self.arr[self.front] = data
        return True

    def push_rear(self, data):
        # check queue is empty or not
        if (self.front == 0 and self.rear == self.size - 1)  or (self.front != 0 and self.rear == (self.front - 1) % (self.size -1)):
            print('queue is empty')
            return False
        # for first element
        if self.front == -1:
            self.front = self.rear = 0
        elif self.rear == self.size - 1 and self.front != 0:  # to maintain cyclic nature
            self.rear = 0
        else: # normal flow
            self.rear += 1
        
        self.arr[self.rear] = data
        return True
    
    def pop_front(self):
        # check for deque empty or not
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
    

    def pop_rear(self):
        # check for deque empty or not
        if self.front == -1:
            print('queue is empty')
            return -1
        
        rearVal = self.arr[self.rear]
        self.arr[self.rear] = -1

        # single element is present
        if self.front == self.rear:
            self.front = self.rear = -1
        elif self.rear == 0:      # to maintain circuler nature
            self.rear = self.size - 1
        else: # normal flow
            self.rear -= 1

        return rearVal
    

    def get_front(self):
        if self.front == -1:
            print('deque is empty')
            return -1
        return self.arr[self.front]
        
    def get_rear(self):
        if self.front == -1:
            print('deque is empty')
            return -1
        return self.arr[self.rear]
    
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.front == 0 and self.rear == self.size - 1)  or (self.front != 0 and self.rear == (self.front - 1) % (self.size -1))
    

dq1 = deque(5)
dq1.push_front(10)
dq1.push_rear(20)
dq1.push_rear(30)
dq1.push_front(40)

print('front value', dq1.get_front())
print('rear value', dq1.get_rear())
dq1.pop_rear()
print('front value', dq1.get_front())
print('rear value', dq1.get_rear())
dq1.pop_front()
print('front value', dq1.get_front())
print('rear value', dq1.get_rear())