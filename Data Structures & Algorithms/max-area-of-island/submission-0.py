class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:    
        ROW, COL = len(grid), len(grid[0])
        dir = [(1,0),(-1,0), (0,1), (0,-1)]
        def bfs(r,c, visited = set()):
            q = deque([(r,c)])
            visited.add((r,c))
            num = 1
            while q:
                r1,c1 = q.popleft()
                for dr,dc in dir:
                    # print(q)
                    fr, fc = dr+r1, dc+c1
                    if min(fr,fc) < 0 or fr >= ROW or fc >= COL or grid[fr][fc] == 0 or (fr,fc) in visited:
                        num += 0
                        continue
                    q.append((fr,fc))
                    visited.add((fr,fc))
                    num += 1

            return num
        maxy = 0
        for x in range(ROW):
            for y in range(COL):
                if grid[x][y] == 1:
                    maxy = max(maxy, bfs(x,y))

        return maxy

                

        