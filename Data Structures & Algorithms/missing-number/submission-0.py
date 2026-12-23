class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        ans = 0
        j = 0

        while j < len(nums):
            ans ^= nums[j]
            j +=1

        for i in range(len(nums) + 1):
            
            ans = ans ^ i 
            j += 1

        return ans