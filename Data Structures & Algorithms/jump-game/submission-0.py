class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0
        n = len(nums)

        for i in range(len(nums)):
            
            if farthest < i:
                return False

            
            farthest = max(farthest, i + nums[i])
            
        return True