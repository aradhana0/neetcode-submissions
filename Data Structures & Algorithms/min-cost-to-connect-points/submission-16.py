class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = defaultdict(list) # O(n)
        n = len(points)
        visited = [0 for _ in range(n)] # O(n)
        min_cost = 0
        count = 0

        for i, (x1, y1) in enumerate(points): # O(n^2)
            for j in range(i + 1, n):
                x2, y2 = points[j]
                cost = abs(x2-x1) + abs(y2-y1)
                adj[i].append((j, cost)) 
                adj[j].append((i, cost)) 
                
        min_heap = [(0, 0)]

        while min_heap: # O(n log n)
            cost, node = heapq.heappop(min_heap) # O(log n)

            if visited[node] == 1:
                continue
                
            visited[node] = 1

            min_cost += cost

            count += 1
            if count == n:
                break


            for neighbour, costN in adj[node]: # O(n)
                if visited[neighbour] == 1:
                    continue

                heapq.heappush(min_heap, (costN, neighbour)) # O(log n)


        return min_cost

        