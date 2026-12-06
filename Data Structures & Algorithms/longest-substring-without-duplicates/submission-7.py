class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        max_length = 0
        l = r = 0

        while l <= r and r < len(s):
            if s[r] not in seen:
                seen.add(s[r]) 
                max_length = max(max_length, r - l + 1)
                r += 1
            else:
                while s[r] in seen:
                    seen.remove(s[l])
                    l += 1

        return max_length