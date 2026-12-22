class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
            rows = len(board)
            cols = len(board[0])
            visited = [[0  for _ in range(cols)] for _ in range(rows)]

            def dfs(r, c, i, visited):
                if min(r,c) < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
                    return 

                if i == len(word) - 1 and board[r][c] == word[i]:
                    return True

            
                visited[r][c] = 1
                distance = [(-1,0), (1,0), (0,-1), (0,1)]

                for a, b in distance:
                    nr = r + a
                    nc = c + b

                    if nr >= rows or nc >= cols or visited[nr][nc] == 1:
                        continue

                    visited[nr][nc] = 1
                    if dfs(nr, nc, i+1, visited):
                        return True
                        
                    visited[nr][nc] = 0
                return False


            for r in range(rows):
                for c in range(cols):
                    if board[r][c] == word[0]:
                        visited = [[0  for _ in range(cols)] for _ in range(rows)]
                        if dfs(r, c, 0, visited):
                            return True

            return False

                