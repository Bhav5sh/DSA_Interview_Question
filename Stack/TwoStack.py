class Stack:
    def __init__(self, size):
        self.arr = [0]*size
        self.top1 = -1
        self.top2 = size
        self.size = size

    def push1(self, num):
        # atleast 1 empty space hai 
        if self.top2 - self.top1 > 1:
            self.top1 += 1
            self.arr[self.top1] = num
        else:
            print('Stack overFlow')

    def push2(self, num):
        if self.top2 - self.top1 > 1:
            self.top2 -= 1
            self.arr[self.top2] = num
        else:
            print('Stack overFlow')
    
    def pop1(self):
        if self.top1 >= 0:
            popelement = self.arr[self.top1] 
            self.top1 -= 1
            return popelement
        else:
            print('Stack underFlow ')

    def pop2(self):
        if self.top2 < self.size:
            popelement = self.arr[self.top2] 
            self.top2 += 1
            return popelement
        else:
            print('stack underFlow')

    def peek1(self):
        if self.top1 >= 0:
            return self.arr[self.top1]
        else:
            print('Stack is empty')

    def peek2(self):
        if self.top2 < self.size:
            return self.arr[self.top2]
        else:
            print('Stack is empty')
    
    def is_empty1(self):
        return self.top1 == -1
    
    def is_empty2(self):
        return self.top2 == self.size
    

st1 = Stack(5)
st1.push1(24)
st1.push1(16)
st1.push1(56)
st1.push1(90)
st1.push1(99)
print('stack1 top element', st1.peek1())
print('stack2 top element',st1.peek2())
# print('stack1 is empty or not ',st1.is_empty1())
# print('stack2 is empty or not ',st1.is_empty2())
st1.pop1()
st1.pop1()
st1.push2(55)
st1.push2(66)
st1.push2(77)
print('stack1 top element', st1.peek1())
print('stack2 top element',st1.peek2())