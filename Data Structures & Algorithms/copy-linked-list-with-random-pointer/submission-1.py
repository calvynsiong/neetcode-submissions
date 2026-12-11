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
        nodeMap = {None: None}

        curr = head
        # First pass, iterate through linked list and add node values to map
        while curr:
            copy = Node(curr.val)
            nodeMap[curr] = copy
            curr = curr.next

        # reset curr to head position and iterate through og
        curr = head
        while curr:
            copy = nodeMap[curr]
            # Points to new node in map
            copy.next = nodeMap[curr.next]
            copy.random = nodeMap[curr.random]
            curr = curr.next



        return nodeMap[head]
        
        # reset curr to head position
        