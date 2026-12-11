
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root):
        # Base case
        if root is None:
            return None

        # Swap left and right child
        root.left, root.right = root.right, root.left

        # Recursively invert left subtree
        self.invertTree(root.left)

        # Recursively invert right subtree
        self.invertTree(root.right)

        return root


# Create binary tree
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)

root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

root.right.left = TreeNode(6)
root.right.right = TreeNode(9)


# Print tree using level order traversal
def printTree(root):
    if root is None:
        return

    queue = [root]

    while queue:
        node = queue.pop(0)
        print(node.val, end=" ")

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)


solution = Solution()
root = solution.invertTree(root)

print("Inverted Binary Tree:")
printTree(root)