class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # 1. Build an O(1) lookup map for inorder indices
        inorder_idx_map = {val: idx for idx, val in enumerate(inorder)}

        # 2. Helper using index pointers instead of slicing arrays
        def helper(pre_left: int, pre_right: int, in_left: int, in_right: int) -> Optional[TreeNode]:
            # Base case: empty subarray range
            if pre_left > pre_right or in_left > in_right:
                return None

            # Root is always the first element in the current preorder window
            root_val = preorder[pre_left]
            root_loc = inorder_idx_map[root_val]

            # Number of nodes in the left subtree
            left_size = root_loc - in_left

            # Recurse using index boundaries (inclusive)
            left_tree = helper(
                pre_left + 1,
                pre_left + left_size,
                in_left,
                root_loc - 1
            )
            right_tree = helper(
                pre_left + left_size + 1,
                pre_right,
                root_loc + 1,
                in_right
            )

            return TreeNode(val=root_val, left=left_tree, right=right_tree)

        return helper(0, len(preorder) - 1, 0, len(inorder) - 1)