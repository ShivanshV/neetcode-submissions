class ListNode:
        def __init__(self, key, val, next=None, prev=None):
            self.key = key
            self.val = val
            self.next = next
            self.prev = prev
class LRUCache:
    

    def __init__(self, capacity: int):
        self.pairs = {}
        self.head = ListNode(0,0,None,None)
        self.tail = ListNode(0,0,None,None)
        self.head.next = self.tail
        self.tail.prev = self.head

        self.capacity = capacity
    

    def add(self, node):
        temp = self.head.next
        self.head.next = node
        node.next = temp

        temp.prev = node
        node.prev = self.head
    

    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next

        

    def get(self, key: int) -> int:
        if key in self.pairs:
            node = self.pairs[key]
            self.remove(node)
            self.add(node)
            return node.val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.pairs:
            self.remove(self.pairs[key])
        else:
            if len(self.pairs) == self.capacity:
                node = self.tail.prev
                self.remove(node)
                del self.pairs[node.key]
        self.pairs[key] = ListNode(key,value)
        self.add(self.pairs[key])
            
        
