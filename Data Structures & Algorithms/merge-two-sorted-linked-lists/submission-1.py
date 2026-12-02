# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        
        
        out = ListNode()
        curr = out
        print('while out')
        while list1 and list2:
            print(f'in while l1, {list1.val}, l2, {list2.val}')
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
                print('list1')
            else:
                curr.next = list2
                list2 = list2.next
                print('list2')
            curr = curr.next

        curr.next = list1 or list2 

        return out.next

