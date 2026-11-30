class MinHeap:
    # Constructor function to initialize the heap
    def __init__(self, maxSize):
        self.maxSize = maxSize
        self.arr = [None] * maxSize
        self.heapSize = 0

    # Returns the index of the parent
    def parent(self, i):
        return (i - 1) // 2

    # Returns the index of the left child
    def lChild(self, i):
        return (2 * i + 1)

    # Returns the index of the right child
    def rChild(self, i):
        return (2 * i + 2)

    # Returns the minimum key (key at root) from the Min Heap
    def getMin(self):
        if self.heapSize > 0:
            return self.arr[0]
        return None

    def curSize(self):
        return self.heapSize

    # Heapifies a sub-tree taking the given index as the root
    def MinHeapify(self, i):
        l = self.lChild(i)
        r = self.rChild(i)
        smallest = i

        if l < self.heapSize and self.arr[l] < self.arr[i]:
            smallest = l
        if r < self.heapSize and self.arr[r] < self.arr[smallest]:
            smallest = r

        if smallest != i:
            self.arr[i], self.arr[smallest] = self.arr[smallest], self.arr[i]
            self.MinHeapify(smallest)

    # Removes the root (minimum element)
    def removeMin(self):
        if self.heapSize <= 0:
            return None
        if self.heapSize == 1:
            self.heapSize -= 1
            return self.arr[0]

        root = self.arr[0]
        self.arr[0] = self.arr[self.heapSize - 1]
        self.heapSize -= 1
        self.MinHeapify(0)

        return root

    # Decreases value of key at index 'i' to newVal
    def decreaseKey(self, i, newVal):
        self.arr[i] = newVal
        while i != 0 and self.arr[self.parent(i)] > self.arr[i]:
            self.arr[i], self.arr[self.parent(i)] = self.arr[self.parent(i)], self.arr[i]
            i = self.parent(i)

    # Inserts a new key 'x' in the Min Heap
    def insertKey(self, x):
        if self.heapSize == self.maxSize:
            print("\nOverflow: Could not insertKey\n")
            return

        self.heapSize += 1
        i = self.heapSize - 1
        self.arr[i] = x

        while i != 0 and self.arr[self.parent(i)] > self.arr[i]:
            self.arr[i], self.arr[self.parent(i)] = self.arr[self.parent(i)], self.arr[i]
            i = self.parent(i)

    # Deletes a key at given index i
    def deleteKey(self, i):
        # Decreases value to negative infinity, then removes root
        self.decreaseKey(i, float("-inf"))
        self.removeMin()


# Driver program to test the Min Heap
if __name__ == '__main__':
    h = MinHeap(15)

    print("Inserted 6 keys:- 3, 10, 12, 8, 2, 14 \n")
    h.insertKey(3)
    h.insertKey(10)
    h.insertKey(12)
    h.insertKey(8)
    h.insertKey(2)
    h.insertKey(14)

    print("The current size of the heap is " + str(h.curSize()) + "\n")
    print("The current minimum element is " + str(h.getMin()) + "\n")

    # Deleting key at index 2 (value 12)
    h.deleteKey(2)
    print("After deleting index 2, the minimum element is " + str(h.getMin()) + "\n")
    print("The current size of the heap is " + str(h.curSize()) + "\n")