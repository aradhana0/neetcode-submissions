class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_dist = [float("inf")] * n
        min_dist[0] = 0
        min_cost = 0

        for _ in range(n):
            node = -1

            # Find the cheapest unvisited vertex
            for i in range(n):
                if not visited[i]:
                    if node == -1 or min_dist[i] < min_dist[node]:
                        node = i

            visited[node] = True
            min_cost += min_dist[node]

            x1, y1 = points[node]

            # Update the cheapest connection to the MST
            for i in range(n):
                if not visited[i]:
                    x2, y2 = points[i]
                    cost = abs(x1 - x2) + abs(y1 - y2)

                    min_dist[i] = min(min_dist[i], cost)

        return min_cost