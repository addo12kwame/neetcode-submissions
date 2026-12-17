class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)

        for i in range(1,len(dp)):
            print
            dp[i] = max(dp[i-1], nums[i-1] + dp[i-2])
        print(dp)
        return max(dp[-1], dp[-2])

        