# LeetCode 69 - Sqrt(x)
# Problem:
# Return the square root of x rounded down to nearest integer.
# Do not use sqrt() or pow().

class Solution:
    def mySqrt(self, x: int) -> int:

        # Handle 0 and 1
        if x < 2:
            return x

        # Binary Search range
        left = 1
        right = x

        while left <= right:

            # Find middle element
            mid = left + (right - left) // 2

            # Check square
            square = mid * mid

            if square == x:
                return mid

            elif square < x:
                left = mid + 1

            else:
                right = mid - 1

        # Return floor square root
        return right


# Main function to test
if __name__ == "__main__":

    x = 8

    obj = Solution()

    result = obj.mySqrt(x)

    print("Square Root:", result)


# Output:
# Square Root: 2