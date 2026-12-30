class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = defaultdict(list)
        n = len(points)
        visited = [0 for _ in range(n)]
        min_cost = 0

        for i, (x1, y1) in enumerate(points):
            for j in range(i + 1, n):
                x2, y2 = points[j]
                if i == j:
                    continue
                cost = abs(x2-x1) + abs(y2-y1)
                adj[i].append((j, cost)) 
                adj[j].append((i, cost)) 
                
        min_heap = []
        heapq.heappush(min_heap, (0, 0, -1))

        while min_heap:
            cost, node, parent = heapq.heappop(min_heap)

            if visited[node] == 1:
                continue

            min_cost += cost

            for neighbour, costN in adj[node]:
                if visited[node] == 1:
                    continue

                heapq.heappush(min_heap, (costN, neighbour, node))

            visited[node] = 1

        return min_cost