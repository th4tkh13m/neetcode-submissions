class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Base case: reached the end of a branch, or found either target node
        if not root or root == p or root == q:
            return root

        # Search left and right subtrees
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # If p and q were found in different subtrees, current root is their LCA
        if left and right:
            return root

        # Otherwise, propagate whichever target (or already-found LCA) came back up
        return left if left else right