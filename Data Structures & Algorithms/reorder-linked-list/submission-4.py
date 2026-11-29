# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
 
        slow = head
        fast = head.next
        while fast and fast.next:

            slow = slow.next
            fast= fast.next.next
        
        second = slow.next
        slow.next = None
        slow = second

        
        prev= None
        #slow = mid
        while slow:
            temp = slow.next
            slow.next = prev
            prev = slow
            slow = temp
        
      
        #prev = reversed head
        curr = head
        second = prev

        reverse = True
        while second:
            temp1 = curr.next
            temp2 = second.next

            curr.next = second
            second.next = temp1

            curr = temp1
            second = temp2
        
        
        


        #10 8 6
        #2 4

        




        #0 1 2 3 4 5 6
        #6 5 4 3 2 1 0