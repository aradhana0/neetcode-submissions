class Solution:
    def canJump(self, nums: List[int]) -> bool:
        position = 0

        for i in range(len(nums)):
            if i > position:
                return False
            position = max(position, i + nums[i])


        return True