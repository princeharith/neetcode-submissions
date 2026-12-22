# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        prev = ListNode(None)
        prev.next = head
        slow, fast = head, head
        
        while fast and fast.next:
            slow = slow.next
            prev = prev.next
            fast = fast.next.next
        
        prev.next = None

        #1 -> 2 -> 3
        new_l2 = None
        while slow:
            temp = slow.next
            slow.next = new_l2

            new_l2 = slow
            slow = temp
        
        l1 = head
        l2 = new_l2

        while l1 and l2:
            nxt1, nxt2 = l1.next, l2.next
            l1.next = l2
            l2.next = nxt1 or nxt2
            l1, l2 = nxt1, nxt2
        


        

        
                 
        


        
        
        
        