# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # using bfs
        from collections import deque

        queue = deque([])
        result = []
        visit = set()

        queue.append(root)
        visit.add(root)

        while queue:
            current_level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                if node:
                    current_level.append(node.val)
                    if node.left:
                        visit.add(node.left)
                        queue.append(node.left)
                    if node.right:
                        visit.add(node.right)
                        queue.append(node.right)
            if current_level:
                result.append(current_level)
        return result