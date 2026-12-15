class ListNode:
    def __init__(self, key, value, prev=None):
        self.key = key
        self.value = value
        self.next = next
        self.prev = prev

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.nodes = dict()
        self.length = 0

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        
        node = self.nodes[key]

        if node == self.tail:
            return node.value

        if node.prev:
            node.prev.next = node.next
            node.next.prev = node.prev
        else:
            self.head = self.head.next
            self.head.prev = None

        self.tail.next = node
        node.prev = self.tail
        node.next = None
        self.tail = node

        return node.value

    def put(self, key: int, value: int) -> None:
        if self.length == 0:
            self.nodes[key] = self.head = self.tail = ListNode(key, value)
            self.length += 1
        elif key not in self.nodes:
            self.tail.next = ListNode(key, value, prev=self.tail)
            self.nodes[key] = self.tail = self.tail.next
            self.length += 1
            
            if self.length == self.capacity + 1:
                self.nodes.pop(self.head.key)
                self.head = self.head.next
                self.head.prev = None
                self.length -= 1
        else:
            self.nodes[key].value = value
            self.get(key)
