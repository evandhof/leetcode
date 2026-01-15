# could do this in place with no additional memory by reversing the 2nd 
# half of the list then merging the two lists (first half and 2nd half)
# locate the middle using fast + slow pointer -- slow pointer increments
# by 1 each step, fast pointer increments by 2. When fast pointer reaches
# end slow pointer is at middle. Or just iterate the whole thing to find its length,
# it's the same complexity 



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

        nodes = [head]

        curr = head 
        while curr.next is not None:
            curr = curr.next
            nodes.append(curr)

        if len(nodes) < 3:
            return

        curr = head
        next_ = nodes[1]
        left = 0
        right = len(nodes) - 1

        while left < right:
            nodes[left].next = nodes[right]
            nodes[right].next = nodes[left + 1]
            left += 1
            right -= 1

        nodes[floor(len(nodes) / 2)].next = None



