class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row, col = len(obstacleGrid), len(obstacleGrid[0])
        mem = {}
        def helper(r,c):
            if r == row or c == col:
                return 0
            if obstacleGrid[r][c] == 1:
                return 0 
            if r == row - 1 and c == col - 1:
                return 1
            if (r,c) in mem:
                return mem[(r,c)]
            mem[(r,c)] = helper(r + 1, c) + helper(r, c + 1)
            return mem[(r,c)]
        return helper(0,0)