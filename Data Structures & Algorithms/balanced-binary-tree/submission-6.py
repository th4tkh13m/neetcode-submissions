# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # get depth of left and right
        # check if abs(left-right) < 2
        def get_depth(node):
            # In this, we will also check for balance
            # If not balance, we immediately return
            if not node:
                return 0, True
            
            left_depth, left_balance = get_depth(node.left)
            right_depth, right_balance = get_depth(node.right)
            # print(left_depth, left_balance)
            # print(right_depth, right_balance)
            if left_balance and right_balance:
                if abs(left_depth - right_depth) >= 2:
                    return 0, False
                depth = 1 + max(left_depth, right_depth)
                return depth, True
            return 0, False
        _, result = get_depth(root)
        return result

