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
        #we need to copy all the values first, using a hashmap
        #then, we can assing its random to another
        old_to_copy = {}
        curr = head
        while curr:
            old_to_copy[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            if curr.next:
                 old_to_copy[curr].next = old_to_copy[curr.next]
            if curr.random:
                old_to_copy[curr].random = old_to_copy[curr.random]
            curr = curr.next
        if not head:
            return None
        return old_to_copy[head]
        