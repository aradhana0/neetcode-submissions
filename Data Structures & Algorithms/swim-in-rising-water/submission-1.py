class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = [[0  for _ in range(cols)] for _ in range(rows)] 
        min_heap = []
        heapq.heappush(min_heap, (grid[0][0],0,0))
        visited[0][0] = 1
        max_height = 0
        t = grid[0][0]

        while min_heap:
            h, r, c = heapq.heappop(min_heap)
            print(r, c, grid[r][c], t)
            t = max(t, h)
            # distance = [(1,0),(0,1)]

            distance = [(-1,0), (1,0), (0,-1),(0,1)]

            # while min_heap:
            #     heapq.heappop(min_heap)

            if r == rows-1 and c == cols - 1:
                return t

            for x, y in distance:
                nr = r + x
                nc = c + y

                if min(nr, nc) < 0 or nr >= rows or nc >= cols or visited[nr][nc] == 1:
                    continue

                heapq.heappush(min_heap, (max(grid[r][c], grid[nr][nc]), nr, nc))
                visited[nr][nc] = 1

        return t

