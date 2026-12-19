class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        mem = {}
        def helper(r,c):
            if r == m or c == n:
                return 0
            if r == m - 1 or c == n - 1:
                return 1
            if (r,c) in mem:
                return mem[(r,c)]
            mem[(r,c)] =  helper( r + 1, c) + helper(r, c + 1)
            return mem[(r,c)]

        x = helper(0,0)
        print(x)
        return x
        