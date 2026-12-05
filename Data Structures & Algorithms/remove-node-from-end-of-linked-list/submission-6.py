# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
    
        dummy = ListNode(0, head)
        l = dummy
        r = dummy

        # Advance r so there is a gap of n nodes between l and r
        for _ in range(n + 1):
            r = r.next

        # Move both pointers until r reaches the end
        while r:
            l = l.next
            r = r.next

        # Skip the target node
        l.next = l.next.next
        
        return dummy.next


        
        # l = head
        # r = head
        # for i in range(n+1):
        #     print('i ',i)
        #     if r is not None:
        #         print(r.val)
        #         r = r.next
        #         # print(r.val)
        #     # else:
        #     #     return None
        # # print(f'r: {r.val} l: {l.val} out')
        # while r:
        #     # print('='*20)
        #     print(f'r: {r.val} l: {l.val} in')
        #     l=l.next
        #     r=r.next
        # if l == head:
        #     return head.next
        # elif l and l.next.next:
        #     l.next = l.next.next
        # else:
        #     l.next = None
        # return head

        
        