class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row, col = len(board), len(board[0])
        safe = set()
        directions = [[-1, 0], [0, -1], [1, 0], [0, 1]]

        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col:
                return

            if board[r][c] == "X" or (r, c) in safe:
                return

            safe.add((r, c))

            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)
                
        for r in range(row):
            dfs(r, 0)
            dfs(r, col - 1)
        
        for c in range(col):
            dfs(0, c)
            dfs(row - 1, c)

        for r in range(row):
            for c in range(col):
                if board[r][c] == "O" and (r, c) not in safe:
                    board[r][c] = "X"
                

                




