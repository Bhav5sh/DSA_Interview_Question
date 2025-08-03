class heap:
    def __init__(self):
        self.arr = [-1]*100
        self.size = 0
    
    def insert(self, val):
        # step 1: insert at last in array
        self.size = self.size + 1   # for 1 - based indexing
        index = self.size
        self.arr[index] = val
        
        # step 2: take currect postition of new element
        parentIndex = index // 2

        while index > 1 and self.arr[parentIndex] < self.arr[index]:
            self.arr[parentIndex], self.arr[index] = self.arr[index], self.arr[parentIndex]
            index = parentIndex
            parentIndex = index // 2
    
    def delete(self):
        if self.size == 0:
            print('nothing to delete')
            return
        # step 1: put last element to root index
        self.arr[1] = self.arr[self.size]
        self.arr[self.size] = -1
        self.size -= 1  # remove last element

        # step 2: take root node to it's correct postion
        i = 1
        while i < self.size:
            leftIndex = 2 * i 
            rightIndex = 2 * i + 1

            if leftIndex < self.size  and self.arr[leftIndex] > self.arr[i]:
                self.arr[leftIndex], self.arr[i] = self.arr[i], self.arr[leftIndex]
                i = leftIndex
            elif rightIndex < self.size  and self.arr[rightIndex] > self.arr[i]:
                self.arr[rightIndex], self.arr[i] = self.arr[i], self.arr[rightIndex]
                i = rightIndex
            else:
                return
            
        
    def printheap(self):
        if self.size == 0:
            print('heap is empty')
        else:
            for i in range(1, self.size + 1):
                print(self.arr[i], end=' ')


h = heap()

h.insert(55)
h.insert(54)
h.insert(53)
h.insert(50)
h.insert(52)
h.printheap()
h.delete()
print('after delete')
h.printheap()