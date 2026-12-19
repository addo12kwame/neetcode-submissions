class Solution:
    def rob(self, nums: List[int]) -> int:
        l = len(nums)
        def dfs(i, mem = {}):
            if i >= l:
                return 0
            if i in mem:
                return mem[i]
            rob = nums[i] + dfs(i + 2)
            skip = dfs(i + 1)
            mem[i] =  max(rob,skip)
            return mem[i]
        f = dfs(0)
        return f