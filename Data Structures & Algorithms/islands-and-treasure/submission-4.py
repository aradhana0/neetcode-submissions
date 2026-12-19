class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        queue = deque()
        level = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r,c))
                    visited.add((r,c))
    
        def isValid(r, c):
            if min(r,c) < 0 or r >= rows or c >= cols or grid[r][c] == -1 or grid[r][c] == 0 or (r,c) in visited:
                return False

            return True

        while queue:
            for _ in range(len(queue)):
                (r,c) = queue.popleft()
                # if grid[r][c] == 0:
                #     visited = set()
                #     level = 0
                visited.add((r,c))
                
                boundary = [(-1,0),(1,0),(0,-1),(0,1)]
                
                for (x, y) in boundary:
                    nr = r + x
                    nc = c + y
                    if isValid(nr, nc):
                        grid[nr][nc] = level + 1
                        visited.add((nr, nc))
                        queue.append((nr, nc))
                        
        
            level += 1