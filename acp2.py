class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, curr, key):
        if curr is None:
            return Node(key)
        if key < curr.key:
            curr.left = self._insert_recursive(curr.left, key)
        elif key > curr.key:
            curr.right = self._insert_recursive(curr.right, key)
        return curr

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, curr, key):
        if curr is None or curr.key == key:
            return curr is not None
        if key < curr.key:
            return self._search_recursive(curr.left, key)
        return self._search_recursive(curr.right, key)

    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, curr, result):
        if curr:
            self._inorder_recursive(curr.left, result)
            result.append(curr.key)
            self._inorder_recursive(curr.right, result)

bst = BinarySearchTree()

print('BST Menu')
print('insert <data>')
print('search <data>')
print('traverse inorder')
print('quit')

while True:
    do = input('\nWhat would you like to do? ').split()
    if not do:
        continue

    operation = do[0].strip().lower()
    
    if operation == 'insert':
        if len(do) > 1:
            data = int(do[1])
            bst.insert(data)
            print(f'Inserted {data}')
        else:
            print('Please provide a value to insert.')
            
    elif operation == 'search':
        if len(do) > 1:
            data = int(do[1])
            found = bst.search(data)
            print(f'Value {data} found: {found}')
        else:
            print('Please provide a value to search.')
            
    elif operation == 'traverse':
        if len(do) > 1 and do[1].strip().lower() == 'inorder':
            print('In-order Traversal (Sorted):', bst.inorder_traversal())
        else:
            print('Unknown traversal type. Try: traverse inorder')
            
    elif operation == 'quit':
        break