# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        temp = head
        while temp:
            length+=1
            temp=temp.next
        print(length)

        temp = head
        index = 0
        while temp:
            
            if n + 1 == length+1:
                head = head.next
                break
            elif length - index == n + 1:
                temp.next = temp.next.next
                break
            index+=1
            temp = temp.next
        

        
        
        return head
