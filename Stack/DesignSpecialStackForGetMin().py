class SpecialStack:
    def __init__(self):
        self.arr = []
        self.mini  = float('inf')

    
    def push(self, curr):
        # push for first element
        if len(self.arr) == 0:
            self.arr.append(curr)
            self.mini = curr
        elif curr < self.mini:  # if currrent value is smaller than mini value 
            val = 2*curr - self.mini
            self.arr.append(val)
            self.mini = curr
        else: # normal  push
            self.arr.append(curr)


    def pop(self):
        curr = self.arr[-1]
        # curr element is larget that min element that normal pop
        if curr > self.mini:
            self.arr.pop()
        else: # curr ele lower or elqal than update mini 
            val = 2*self.mini - curr
            self.mini = val
            self.arr.pop()

    def get_min(self):
        return self.mini
    

s1 =  SpecialStack()
s1.push(5)
s1.push(3)
s1.push(8)
s1.push(2)
s1.push(4)

print('min value is stack',s1.get_min())
s1.pop()
print('min value is stack',s1.get_min())
s1.pop()
print('min value is stack',s1.get_min())
s1.pop()
print('min value is stack',s1.get_min())
s1.pop()
print('min value is stack',s1.get_min())
s1.pop()
print('min value is stack',s1.get_min())