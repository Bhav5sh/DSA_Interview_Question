class queue:
    def __init__(self, s):
        self.arr = [-1]*s
        self.front = 0
        self.rear = 0
        self.size = s

    def is_empty(self):
        return self.rear == self.front
    
    # insert at rear
    def enqueue(self, element):
        # check for queue is full
        if self.rear == self.size:
            print('Queue is full')
        else:
            self.arr[self.rear] = element
            self.rear += 1

    # delete from front
    def dequeue(self):
        # check for queue is empty  
        if self.front == self.rear:
            print('Queue is empty')
            return -1
        else:
            frontval = self.arr[self.front]
            self.arr[self.front] = -1
            self.front += 1
            if self.front == self.rear:
                self.front = 0
                self.rear = 0
            return frontval
    
    def get_front(self):
        if self.front == self.rear:
            return -1
        return self.arr[self.front]
    
    def get_rear(self):
        if self.front == self.rear:
            return -1
        return self.arr[self.rear - 1]

q1 = queue(10)
q1.enqueue(1)
q1.enqueue(5)
q1.enqueue(7)
q1.enqueue(8)
q1.enqueue(12)
print('front value', q1.get_front())
# print('rear value', q1.get_rear())
q1.dequeue()
print('front value', q1.get_front())
q1.dequeue()
print('front value', q1.get_front())



    