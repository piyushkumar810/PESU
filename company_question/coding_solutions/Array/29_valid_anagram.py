
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        return sorted(s) == sorted(t)

s = "anagram"
t = "nagaram"

obj = Solution()
print(obj.isAnagram(s, t))
