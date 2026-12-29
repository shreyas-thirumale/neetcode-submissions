class LRUCache:

    def __init__(self, capacity: int):
        self.size = capacity
        self.seen = {}
        self.head = None
        self.tail = None
        

    def get(self, key: int) -> int:
        if key not in self.seen:
            return -1
        else:
            node = self.seen[key]
            self.remove(node)
            self.add(node)
            return node.value


    def remove(self, node):
        if node == self.head:
            self.head = node.next
            node.next = None
            node.prev = None
        if node == self.tail:
            self.tail = node.prev
            node.next = None
            node.prev = None
        else:
            before = node.prev
            after = node.next
            if before is not None:
                before.next = after
            if after is not None:
                after.prev = before
            node.prev = None
            node.next = None
    
    def add(self, node):
        if self.head is None:
            self.head = node
        if self.tail is None:
           self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = self.tail.next


    def put(self, key: int, value: int) -> None:
        if key in self.seen:
            node = self.seen[key]
            node.value = value
            self.remove(node)
            self.add(node)
            return
        if len(self.seen) < self.size:
            toadd = Node(key, value)
            self.add(toadd)
            self.seen[key] = toadd
        else:
            toremove = self.head
            self.seen.pop(toremove.key)
            self.remove(toremove)
            toadd = Node(key, value)
            self.add(toadd)
            self.seen[key] = toadd

class Node:
    def __init__(self, key, val):
        self.key = key
        self.value = val
        self.next = None
        self.prev = None
