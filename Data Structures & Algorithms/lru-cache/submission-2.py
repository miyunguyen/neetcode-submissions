class Node:
    def __init__(self, val: int = 0, prev: 'Node' = None, next: 'Node' = None):
        self.val = int(val)
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.size = 0
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.lookup = {}
        self.reverseLookup = {}

    def get(self, key: int) -> int:
        if key not in self.lookup:
            return -1
            
        node = self.lookup[key]

        self.detach(node)
        self.prepend(node)
        
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.lookup:
            node = self.lookup[key]
            self.detach(node)
            self.prepend(node)
            node.val = value
        else:
            self.size += 1
            self.trimCache()
            newNode = Node(value)
            self.lookup[key] = newNode
            self.reverseLookup[newNode] = key
            self.prepend(newNode)
        
    def prepend(self, node: 'Node') -> None:
        # first node
        if not self.head and not self.tail:
            self.head = self.tail = node
            return
        
        node.next = self.head
        self.head.prev = node
        self.head = node

    def detach(self, node: 'Node') -> None:
        # case only 1 node
        if self.head == self.tail:
            self.head = self.tail = None
            return

        # case head
        if node == self.head:
            self.head = self.head.next
            self.head.prev = None
            return

        # case tail
        if node == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
            return
            
        if node.next:
            node.next.prev = node.prev
        
        if node.prev:
            node.prev.next = node.next
        
        node.next = None
        node.prev = None

    def trimCache(self) -> None:
        if self.size <= self.capacity:
            return
        
        tail = self.tail
        self.detach(tail)

        key = self.reverseLookup[tail]

        self.lookup.pop(key)
        self.reverseLookup.pop(tail)