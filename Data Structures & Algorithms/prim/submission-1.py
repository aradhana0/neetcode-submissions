class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        sum = 0
        min_heap = [(0,0,-1)]
        visited = [0] * n

        for v1, v2, wt in edges:
            adj[v1].append((v2, wt))
            adj[v2].append((v1, wt))

        print(adj, visited)

        while min_heap:
            wt, v1, v2 = heapq.heappop(min_heap)

            if visited[v1] == 0:
                sum += wt
                for v, wt2 in adj[v1]:
                    heapq.heappush(min_heap, (wt2, v, v1))
                visited[v1] = 1

        return -1 if 0 in visited else sum