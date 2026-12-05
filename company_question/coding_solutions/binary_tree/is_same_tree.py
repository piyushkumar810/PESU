
from typing import Optional


# Binary Tree Node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left: Optional["TreeNode"] = left
        self.right: Optional["TreeNode"] = right


class Solution:
    def isSameTree(
        self, p: Optional[TreeNode], q: Optional[TreeNode]
    ) -> bool:

        # Case 1: Both nodes are empty
        if p is None and q is None:
            return True

        # Case 2: One node is empty
        if p is None or q is None:
            return False

        # Case 3: Compare values and child nodes
        return (
            p.val == q.val
            and self.isSameTree(p.left, q.left)
            and self.isSameTree(p.right, q.right)
        )


# Create Tree P
p = TreeNode(1)
p.left = TreeNode(2)
p.right = TreeNode(3)

# Create Tree Q
q = TreeNode(1)
q.left = TreeNode(2)
q.right = TreeNode(3)

# Check whether trees are same
solution = Solution()
result = solution.isSameTree(p, q)

print("Are both trees same?", result)