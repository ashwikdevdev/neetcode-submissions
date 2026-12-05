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
        # if not head:
        #     return None

        # copyaddress = {}
        # headadress ={}
        # i=0
        # dummy = Node(0)
        # tail = dummy
        # curr = head

        # curr = head
        # while curr:
        #     headadress[curr]=i
        #     curr = curr.next
        #     i +=1
            
        # print (headadress)
        # i=0

        # listord = []
        # curr = head

        # while curr:
        #     if curr.random == None:
        #         listord.append('Null')
        #     else:
        #         listord.append(headadress[curr.random])
        #     curr = curr.next
        # print(listord)

        # curr =head
        # # 2. Walk the original list and create a new node for each value
        # while curr:
        #     new_node = Node(curr.val)
        #     tail.next = new_node  # Attach new node to the copy

        #     copyaddress[i] = [new_node,new_node.val]
        #     i += 1


        #     tail = tail.next      # Move the tail forward
        #     curr = curr.next      # Move to the next original node

        # print(copyaddress)
        # curr = dummy.next
        # listord = listord[::-1]
        # while curr:
        #     target_idx = listord.pop()  # Gets and removes the last item in one step
        #     if target_idx == 'Null':
        #         curr.random = None
        #     else:
        #         curr.random = copyaddress[target_idx]
        #     curr = curr.next 
    
        # return dummy.next

        if not head:
            return None

        copyaddress = {}
        headadress = {}
        i = 0
        dummy = Node(0)
        tail = dummy

        curr = head
        while curr:
            headadress[curr] = i
            curr = curr.next
            i += 1

        listord = []
        curr = head
        while curr:
            if curr.random == None:
                listord.append('Null')
            else:
                listord.append(headadress[curr.random])
            curr = curr.next

        i = 0
        curr = head
        while curr:
            new_node = Node(curr.val)
            tail.next = new_node
            copyaddress[i] = new_node
            i += 1
            tail = tail.next
            curr = curr.next

        curr = dummy.next
        listord = listord[::-1]
        while curr:
            val = listord.pop()
            if val == 'Null':
                curr.random = None
            else:
                curr.random = copyaddress[val]
            curr = curr.next

        return dummy.next
