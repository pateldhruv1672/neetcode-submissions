"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        ans =[]
        if node is None:
            return None
        q = deque([node])
        mp = {node:Node(node.val)}
        

        while q:
            tmp = q.pop()
            for n in tmp.neighbors:
                if n not in mp:
                    mp[n] = Node(n.val)
                    q.append(n)
                mp[tmp].neighbors.append(mp[n])
        
        return mp[node]
                
            
        
        