class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        glo = nums[0]
        cur = nums[0]

        for i in range(1,len(nums)):
            cur = max(nums[i], nums[i] + cur)
            glo = max(glo, cur)

        return glo