# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head: return False
        curr, lead = head, head

        while lead and lead.next:
            curr = curr.next
            lead = lead.next.next
            if curr == lead: return True

        return False
        