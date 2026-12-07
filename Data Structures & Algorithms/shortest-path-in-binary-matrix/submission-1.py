class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])

        DIR = [
            (1,0), (-1,0),
            (0,1), (0,-1),
            (1,1), (1,-1),
            (-1,1), (-1,-1)
        ]

        if grid[0][0] == 1 or grid[ROW-1][COL-1] == 1:
            return -1

        def bfs(r, c, visited):
            q = deque([(r, c)])
            visited.add((r, c))

            leng = 1

            while q:
                # Number of cells at the current BFS level
                level_size = len(q)

                for _ in range(level_size):
                    x, y = q.popleft()

                    if x == ROW - 1 and y == COL - 1:
                        return leng

                    for dr, dc in DIR:
                        fr, fc = x + dr, y + dc

                        if (
                            min(fr, fc) < 0
                            or fr >= ROW
                            or fc >= COL
                            or grid[fr][fc] == 1
                            or (fr, fc) in visited
                        ):
                            continue

                        q.append((fr, fc))
                        visited.add((fr, fc))

                leng += 1

            return -1

        return bfs(0, 0, set())