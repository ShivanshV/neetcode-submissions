# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        queue = deque(lists)
        if len(queue) == 0:
            return None


        while len(queue) > 1:
            dummy = res = ListNode()
            head1 = queue.popleft()
            head2 = queue.popleft()

            while head1 and head2:
                if head1.val <= head2.val:
                    dummy.next = head1
                    head1 = head1.next
                else:
                    dummy.next = head2
                    head2 = head2.next
                dummy = dummy.next
            if head1:
                dummy.next = head1
            elif head2:
                dummy.next = head2
            
            queue.append(res.next)
                
            
        

        return queue.popleft()