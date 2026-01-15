# pretty sure priority queue is correct, but python standard library only has a priority queue 
# with extra locking for thread safety which makes it slow
# might be easier to use c++ std::priority_queue -- easier to do comparators in c++
# heapq is also part of python standard library, probably faster than PriorityQueue

from queue import PriorityQueue
from dataclasses import dataclass, field
from typing import Any

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

@dataclass(order=True)
class ComparableNode:
    priority: int
    node: Any=field(compare=False)

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if len(lists) == 0:
            return None

        queue = PriorityQueue()

        for node in lists:
            if node is None:
                continue
            compNode = ComparableNode(priority=node.val, node=node)
            queue.put(compNode)
        
        if queue.empty():
            return None

        
        head = queue.get().node
        if head.next is not None:
            compNode = ComparableNode(priority=head.next.val, node=head.next)
            queue.put(compNode)

        curr = head
        while not queue.empty():
            next_ = queue.get().node
            if next_.next is not None:
                compNode = ComparableNode(priority=next_.next.val, node=next_.next)
                queue.put(compNode)
            
            curr.next = next_
            curr = next_


        return head
