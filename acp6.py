class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # Maps key to Node
        
        # Dummy head and tail nodes to eliminate edge cases 
        # when adding/removing from the ends of the linked list
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        """Removes a node from the doubly linked list."""
        p = node.prev
        n = node.next
        p.next = n
        n.prev = p

    def _add(self, node):
        """Adds a node right after the head (marking it as most recently used)."""
        n = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = n
        n.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            # Move accessed node to the front (most recently used)
            self._remove(node)
            self._add(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Remove old node if updating an existing key
            self._remove(self.cache[key])
        
        # Create a new node and place it at the front
        newNode = Node(key, value)
        self._add(newNode)
        self.cache[key] = newNode

        # If capacity is exceeded, evict the least recently used item (node right before tail)
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]


# Driver code
if __name__ == "__main__":
    # Create an LRU cache with a capacity of 2
    lru = LRUCache(2)

    lru.put(1, 1) # cache is {1=1}
    lru.put(2, 2) # cache is {1=1, 2=2}
    print(lru.get(1))    # returns 1 (accesses key 1, making it most recently used)
    
    lru.put(3, 3) # evicts key 2 because capacity is 2 and key 2 is least recently used
    print(lru.get(2))    # returns -1 (not found)
    
    lru.put(4, 4) # evicts key 1
    print(lru.get(1))    # returns -1 (not found)
    print(lru.get(3))    # returns 3
    print(lru.get(4))    # returns 4