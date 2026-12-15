
# LeetCode 112: Path Sum
#
# Question:
# Given the root of a binary tree and an integer targetSum,
# return True if the tree has a root-to-leaf path such that
# the sum of all node values along the path equals targetSum.
#
# A leaf node is a node with no left or right child.

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root, targetSum):

        # Step 1: Check if tree is empty
        if not root:
            return False

        # Step 2: Subtract current node value
        targetSum -= root.val

        # Step 3: Check if current node is a leaf node
        if not root.left and not root.right:
            return targetSum == 0

        # Step 4: Recursively check left and right subtrees
        return (self.hasPathSum(root.left, targetSum) or
                self.hasPathSum(root.right, targetSum))

# ---------------- MAIN PROGRAM ----------------

# Create binary tree:
#
#          5
#         / \
#        4   8
#       /   / \
#      11  13  4
#     /  \
#    7    2

root = TreeNode(5)
root.left = TreeNode(4)
root.right = TreeNode(8)

root.left.left = TreeNode(11)
root.left.left.left = TreeNode(7)
root.left.left.right = TreeNode(2)

root.right.left = TreeNode(13)
root.right.right = TreeNode(4)

# Target sum
targetSum = 20

# Create Solution object
obj = Solution()

# Call function and print result
result = obj.hasPathSum(root, targetSum)

print("Output:", result)

# Expected Output: True
#
# Explanation:
# Path: 5 -> 4 -> 11
# Sum = 5 + 4 + 11 = 20