class Node:
    def __init__(self, key, prev):
        self.key = key
        self.prev = prev
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.d: dict[int, tuple[int, Node]] = {}
        self.d_size = 0

    def get(self, key: int) -> int:
        if key in self.d:
            val = self.d[key][0]
            self._refresh(key)
            return val
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.d:
            node = self._refresh(key)
        else:
            node = Node(key, self.tail)
            if self.head is None:
                self.head = node
            if self.tail is None:
                self.tail = node
            else:
                self.tail.next = node
                self.tail = node
            if self.d_size == self.capacity:
                del self.d[self.head.key]
                new_head = self.head.next
                self.head.next = None
                if new_head is None:
                    self.head = node
                else:
                    new_head.prev = None
                self.head = new_head
            else:
                self.d_size += 1
        self.d[key] = (value, node)

    def _refresh(self, key):
        node = self.d[key][1]
        if node is self.tail:
            return node
        prev, next = node.prev, node.next
        if prev is not None:
            prev.next = next
        if next is not None:
            next.prev = prev
        node.next = None
        self.tail.next = node
        node.prev = self.tail
        self.tail = node

        if self.head is node:
            self.head = next
        return node