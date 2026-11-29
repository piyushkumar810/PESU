
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        # Create an empty dictionary
        # Key = sorted word
        # Value = list of anagrams
        anagram_map = {}

        # Traverse every string in the input list
        for word in strs:

            # Sort the characters of the word
            # Example: "eat" becomes "aet"
            key = ''.join(sorted(word))

            # If key does not exist, create an empty list
            if key not in anagram_map:
                anagram_map[key] = []

            # Add original word to its matching group
            anagram_map[key].append(word)

        # Return all grouped anagrams
        return list(anagram_map.values())


# -------------------------------
# Main function for testing
# -------------------------------

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

obj = Solution()

result = obj.groupAnagrams(strs)

print(result)
