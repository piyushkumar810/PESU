
# LeetCode 101 - Symmetric Tree

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSymmetric(root):

    def check(left, right):

        # Both nodes are empty
        if left is None and right is None:
            return True

        # Only one node is empty
        if left is None or right is None:
            return False

        # Check values and mirror subtrees
        return (
            left.val == right.val
            and check(left.left, right.right)
            and check(left.right, right.left)
        )

    if root is None:
        return True

    return check(root.left, root.right)


# Create binary tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(2)

root.left.left = TreeNode(3)
root.left.right = TreeNode(4)

root.right.left = TreeNode(4)
root.right.right = TreeNode(3)


# Check symmetry
print(isSymmetric(root))