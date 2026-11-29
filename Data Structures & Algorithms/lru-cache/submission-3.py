class ListNode:
        def __init__(self,key, val, prev=None, after=None):
            self.key = key
            self.val = val
            self.prev = prev
            self.after = after

class LRUCache:
    

    def __init__(self, capacity: int):
        self.cache = {} #get
        self.head = None
        self.tail = None
        self.capacity = capacity

    def insert(self, node):
        node.prev = None
        node.after = self.head

        if self.head is None:
            self.head = self.tail = node
        else:
            self.head.prev = node
            self.head = node

    
    def remove(self, node):
        if node.prev:
            node.prev.after = node.after
        else:
            self.head = node.after

        if node.after:
            node.after.prev = node.prev
        else:
            self.tail = node.prev
        


    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.val

        return -1
            #bring to front update head adjust pointers at the location
        

    def put(self, key: int, value: int) -> None:
        if self.cache.get(key):
            self.remove(self.cache.get(key))
            self.cache[key] = ListNode(key, value)
            self.insert(self.cache[key])
        else:
            if len(self.cache) == self.capacity:
                lru = self.tail
                self.remove(lru)
                del self.cache[lru.key]
                
                
            self.cache[key] = ListNode(key, value)
            self.insert(self.cache[key])

            



        
