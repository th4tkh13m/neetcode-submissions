# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        min_val = min(p.val, q.val)
        max_val = max(p.val, q.val)

        node = root
        while node and node.val < min_val or node.val > max_val:
            if node.val < min_val:
                node = node.right
            if node.val > max_val:
                node = node.left
        return node