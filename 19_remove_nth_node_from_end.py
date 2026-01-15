# only tricky part is when the node to be removed is the 1st one. 
# keep 2 ptrs that are n steps away from each other and iterate until
# the second reaches the end. Before iterating, check if the 2nd is 
# already past the end (if so, removing 1st node).


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        before = head
        end = head
        for _ in range(n):
            end = end.next
        
        if end == None: # removing the first node
            return head.next
        
        while end.next is not None:
            before = before.next
            end = end.next
        
        if n == 1:
            before.next = None
        else:
            before.next = before.next.next

        return head
