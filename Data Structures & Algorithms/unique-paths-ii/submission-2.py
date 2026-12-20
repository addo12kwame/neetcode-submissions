class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row, col = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0] * col for _ in range(row)]

        if obstacleGrid[row-1][col-1] == 1:
            return 0
        
        dp[row-1][col-1] = 1

        for r in range(row - 1, -1, -1):
            for c in range(col - 1, -1, -1):
                if obstacleGrid[r][c] == 1:
                    continue
                
                if r < row-1:
                    dp[r][c] += dp[r + 1][c]

                if c < col-1:
                    dp[r][c] += dp[r][c + 1]
        print(dp)
        return dp[0][0]      

        
