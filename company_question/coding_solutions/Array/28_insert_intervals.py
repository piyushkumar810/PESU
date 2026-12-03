
class Solution:
    def insert(self, intervals, newInterval):

        result = []
        i = 0
        n = len(intervals)

        # Step 1: Add intervals before newInterval
        while i < n and intervals[i][1] < newInterval[0]:

            result.append(intervals[i])
            i += 1

        # Step 2: Merge overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:

            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])

            i += 1

        # Add merged interval
        result.append(newInterval)

        # Step 3: Add remaining intervals
        while i < n:

            result.append(intervals[i])
            i += 1

        return result


# -------------------------------

intervals = [[1, 2], [3, 5], [6, 7], [8, 10]]
newInterval = [4, 8]

obj = Solution()

answer = obj.insert(intervals, newInterval)

print("Original Intervals:", intervals)
print("New Interval:", newInterval)
print("Final Result:", answer)