class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # TC: O(N)
        # SC: O(1)
        unique_chars = set()

        l = 0
        max_substring = 0
        # "kwkpmnwi"

        
        for r in range(len(s)):
            while s[r] in unique_chars:
                unique_chars.remove(s[l])
                l += 1
            unique_chars.add(s[r])
            max_substring = max(max_substring, len(unique_chars))
        return max_substring