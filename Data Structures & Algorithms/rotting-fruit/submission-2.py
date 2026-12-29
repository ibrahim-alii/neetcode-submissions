class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        time = 0
        fresh = 0
        q = collections.deque()

        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col or grid[r][c] == 0:
                return

            q.append([r, c])

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    q.append([r, c])
                elif grid[r][c] == 1:
                    fresh += 1

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while fresh > 0 and q:
            length = len(q)
            for i in range(length):
                r, c = q.popleft()

                for dr, dc in directions:
                    dr, dc = r + dr, c + dc
                    if (dr in range(row)
                        and dc in range(col)
                        and grid[dr][dc] == 1
                    ):
                        grid[dr][dc] = 2
                        q.append((dr, dc))
                        fresh -= 1
            time += 1
        return time if fresh == 0 else -1