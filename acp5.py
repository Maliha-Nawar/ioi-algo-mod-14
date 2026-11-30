import heapq

class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._index = 0  # Tie-breaker for items with identical priorities

    def enqueue(self, value, priority):
        # We store (-priority, index, value) because heapq is a min-heap.
        # Negating priority ensures higher numbers sort to the top.
        # Index ensures FIFO stability if two items share the exact same priority.
        heapq.heappush(self._heap, (-priority, self._index, value))
        self._index += 1

    def peek(self):
        if not self._heap:
            return None
        # The value is the third element of the tuple at the root
        return self._heap[0][2]

    def dequeue(self):
        if not self._heap:
            return None
        # Pop the root and return its value
        return heapq.heappop(self._heap)[2]

    def size(self):
        return len(self._heap)


# Driver program
if __name__ == "__main__":
    pq = PriorityQueue()

    pq.enqueue(10, 2)
    pq.enqueue(14, 4)
    pq.enqueue(16, 4)
    pq.enqueue(12, 3)

    print("Top element (Highest Priority):", pq.peek())
    
    print("Dequeued:", pq.dequeue())
    print("New top element:", pq.peek())
    
    print("Dequeued:", pq.dequeue())
    print("New top element:", pq.peek())