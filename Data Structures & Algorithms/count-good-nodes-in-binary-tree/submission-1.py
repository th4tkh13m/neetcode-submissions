# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # In each dfs, we store the max find so far
        # Doing top down dfs
        count = 0

        def dfs(node, max_elem):
            nonlocal count
            if not node:
                return
            
            # check whether max prev elem < current
            if max_elem <= node.val:
                count += 1
                max_elem = node.val
            
            # start dfs on children
            if node.left:
                dfs(node.left, max_elem)
            if node.right:
                dfs(node.right, max_elem)
        dfs(root, float("-inf"))
        return count
