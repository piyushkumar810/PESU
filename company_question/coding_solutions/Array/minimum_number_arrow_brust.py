
"""
LeetCode 452: Minimum Number of Arrows to Burst Balloons

Example:
Input:  [[10,16],[2,8],[1,6],[7,12]]
Output: 2

Approach:
1. Sort balloons by ending position.
2. Shoot the first arrow at the ending position.
3. If the next balloon starts after the arrow,
   shoot another arrow.
"""

class Solution:
    def findMinArrowShots(self, points):

        # Sort balloons by their ending position
        points.sort(key=lambda x: x[1])

        # First arrow at the end of first balloon
        arrows = 1
        arrow_position = points[0][1]

        # Check remaining balloons
        for start, end in points:

            # If balloon starts after arrow position
            if start > arrow_position:

                # Need another arrow
                arrows += 1

                # Shoot arrow at this balloon's end
                arrow_position = end

        return arrows


# Calling the class
points = [[10, 16], [2, 8], [1, 6], [7, 12]]

obj = Solution()
print(obj.findMinArrowShots(points))  # Output: 2
