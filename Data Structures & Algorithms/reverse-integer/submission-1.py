class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = x * sign
        s = str(x)
        s = s[::-1]
        
        x = int(s) * sign

        return x if x.bit_length() < 32 else 0