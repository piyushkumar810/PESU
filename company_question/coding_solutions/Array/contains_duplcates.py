
# LeetCode 219: Contains Duplicate II
# Difficulty: Easy
# Topic: Sliding Window + Hash Set

# Question:
# Given an integer array nums and an integer k,
# return True if there are two distinct indices i and j such that:
#
# 1. nums[i] == nums[j]
# 2. abs(i - j) <= k
#
# Otherwise, return False.
#
# Example:
# Input: nums = [1, 2, 3, 1], k = 3
# Output: True
#
# Explanation:
# nums[0] = 1 and nums[3] = 1
# Their index difference is abs(0 - 3) = 3.
# Since 3 <= k, return True.


class Solution:
    def containsNearbyDuplicate(self, nums, k):

        seen = set()

        for i in range(len(nums)):

            # Remove element outside the sliding window
            if i > k:
                seen.remove(nums[i - k - 1])

            # Check if current element already exists
            if nums[i] in seen:
                return True

            # Add current element to the set
            seen.add(nums[i])

        return False


# Time Complexity: O(n)
# Space Complexity: O(min(n, k))
# Calling the class
obj = Solution()

nums = [1, 2, 3, 1]
k = 3

result = obj.containsNearbyDuplicate(nums, k)

print(result)

# Output: True