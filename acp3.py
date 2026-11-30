import heapq

class MedianFinder:
    def __init__(self):
        # Max-heap for the lower half (stored as negative numbers)
        self.small = []
        # Min-heap for the upper half
        self.large = []

    def addNum(self, num: int) -> None:
        # Step 1: Add to max-heap (small) by default
        heapq.heappush(self.small, -num)

        # Step 2: Ensure every element in small is <= every element in large
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Step 3: Balance sizes (small can have at most 1 more element than large)
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:
        # If odd total elements, the max-heap has the extra element
        if len(self.small) > len(self.large):
            return -self.small[0]
        # If even total elements, average the two roots
        return (-self.small[0] + self.large[0]) / 2.0


# Driver program
if __name__ == '__main__':
    finder = MedianFinder()
    
    stream = [5, 15, 1, 3, 8, 7]
    for num in stream:
        finder.addNum(num)
        print(f"Added {num:2d} | Current Median: {finder.findMedian()}")