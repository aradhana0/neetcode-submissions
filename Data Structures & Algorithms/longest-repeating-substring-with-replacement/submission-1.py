class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        unique = set(s)
        longest = 0


        for x in unique:
            l = 0
            allowed = k
            for r in range(len(s)):
                if s[r] != x:
                    allowed -= 1
                
                while allowed < 0:
                    if s[l] != x:
                        allowed += 1
                    l += 1

                longest = max(longest, r - l + 1)
           
        return longest 