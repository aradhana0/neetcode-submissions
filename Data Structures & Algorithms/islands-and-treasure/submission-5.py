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
            level += 1
            for _ in range(len(queue)):
                (r,c) = queue.popleft()
                visited.add((r,c))
                
                distance = [(-1,0),(1,0),(0,-1),(0,1)]
                
                for (x, y) in distance:
                    nr = r + x
                    nc = c + y
                    if isValid(nr, nc):
                        grid[nr][nc] = level
                        visited.add((nr, nc))
                        queue.append((nr, nc))
                        