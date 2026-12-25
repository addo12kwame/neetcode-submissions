class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        cur = 0
        best = nums[0]
        curMin = 0
        bestMin = nums[0]
        tot=0

        for i in range(len(nums)):
            cur = max(nums[i], cur + nums[i])
            best = max(best, cur)
            curMin = min(nums[i], curMin + nums[i])
            bestMin = min(bestMin, curMin)
            tot += nums[i]
        print(tot)
        return max(best, tot - bestMin) if best > 0 else best
        