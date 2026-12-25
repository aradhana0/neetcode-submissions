class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        boundary = set()

        for r in range(rows):
            if board[r][cols-1] == "O":
                boundary.add((r, cols-1))
            if board[r][0] == "O":
                boundary.add((r, 0))

        for c in range(cols):
            if board[rows-1][c] == "O":
                boundary.add((rows-1, c))
            if board[0][c] == "O":
                boundary.add((0, c))


        def dfs(r, c):
            if visited[r][c] == 1:
                return 

            visited[r][c] = 1
            distance = [(-1,0), (1,0), (0,-1), (0,1)]

            for x, y in distance:
                nr = r + x
                nc = c + y

                if 0 <= nr <= rows-1 and 0 <= nc <= cols - 1 and visited[nr][nc] == 0 and board[nr][nc] == "O":
                    dfs(nr, nc)

        
        for r,c in boundary:
            dfs(r, c) 

        # print(boundary, visited)
      
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O' and visited[r][c] != 1:
                    board[r][c] = "X"

