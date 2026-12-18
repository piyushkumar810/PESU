# LeetCode 120 - Triangle
# Problem:
# Given a triangle array, return the minimum path sum from top to bottom.
# You can move only to adjacent numbers in the next row.

from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:

        # Copy the last row into DP array
        dp = triangle[-1][:]

        # Traverse from second-last row to first row
        for i in range(len(triangle) - 2, -1, -1):

            # Traverse each element in current row
            for j in range(len(triangle[i])):

                # Find minimum of down and diagonal elements
                dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])

        # Return minimum path sum
        return dp[0]


# Main function to test the code
if __name__ == "__main__":

    triangle = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]

    obj = Solution()

    result = obj.minimumTotal(triangle)

    print("Minimum Path Sum:", result)


# Output:
# Minimum Path Sum: 11