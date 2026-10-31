# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        arr = []
        q = deque()
        q.append(root)
        while len(q) > 0:
            size = len(q)
            rightmost = None
            for i in range(size):
                temp = q.popleft()
                if temp.left is not None:
                    q.append(temp.left)
                if temp.right is not None:
                    q.append(temp.right)
                rightmost = temp
            arr.append(rightmost.val)
        return arr