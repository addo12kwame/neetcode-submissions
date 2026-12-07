class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        dir = [(1,0), (-1,0), (0,1), (0,-1)]
        q = deque()
        fresh = 0
        minutes = 0
        for i in range(ROW):
            for j in range(COL):
                if grid[i][j] == 2:
                    q.append((i,j))
                if grid[i][j] == 1:
                    fresh += 1
        print(fresh, len(q))
        while q and fresh > 0:
            for _ in range(len(q)):
                x, y = q.popleft()

                for dr, dc in dir:
                    fr,fc = dr + x, dc + y

                    if min(fr,fc) < 0 or fr >= ROW or fc >= COL or grid[fr][fc] == 2 or grid[fr][fc] == 0:
                        continue

                    grid[fr][fc] = 2    
                    q.append((fr,fc))
            
                    fresh -= 1
            minutes += 1
            print(fresh, len(q), minutes)
        return minutes if fresh == 0 else -1







        
        