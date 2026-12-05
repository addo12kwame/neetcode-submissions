class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS  = len(grid), len(grid[0])
        dir = [(1,0), (-1,0), (0,1), (0,-1)]
        g = grid
        def bfs(rw,cl,g):
            q = deque([(rw,cl)])
            g[rw][cl] = "0"
            while q:
                x,y = q.popleft()
                for dr, dc in dir:
                    fr, fc = x+dr, y+dc
                    if min(fr,fc) < 0 or fr >= ROWS or fc >= COLS or g[fr][fc] == "0":
                        continue
 
                    g[fr][fc] = "0"
                    q.append((fr,fc))

        island = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    island += 1
                    bfs(r,c,g)
        return island         




                