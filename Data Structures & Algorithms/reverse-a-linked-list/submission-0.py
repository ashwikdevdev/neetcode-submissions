# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head:
            return None

        curr = head
        prev = None

        while curr:
            nxt = curr.next #temp pointer since in next relocations we lose the curr pointer while we map curr to curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev

            
            
            
        
        