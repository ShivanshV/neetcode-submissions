"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        pairs = {}
        if not head:
            return None

        temp = head
        while temp:
            pairs[temp] = Node(temp.val)
            temp = temp.next
        
       # print(pairs)

        temp = head
        while temp:
           # print(temp.val)
            copyNext = pairs.get(temp.next)
            copyRandom = pairs.get(temp.random)
            copy = pairs[temp]
            copy.next = copyNext
            copy.random = copyRandom
            temp = temp.next
        
            

        return pairs[head]