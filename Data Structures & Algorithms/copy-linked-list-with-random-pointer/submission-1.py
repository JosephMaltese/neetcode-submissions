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
        if head is None:
            return head
        nodeMap = {}
        current = head

        while current is not None:
            currentCopy = Node(current.val)
            nodeMap[current] = currentCopy
            current = current.next
        
        current = head
        newHead = nodeMap[head]
        while current is not None:
            newCurrent = nodeMap[current]
            if current.next is not None:
                newCurrent.next = nodeMap[current.next]
            if current.random is not None:
                newCurrent.random = nodeMap[current.random]
            
            current = current.next
        return newHead
        

        