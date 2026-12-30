class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = defaultdict(list)
        visited = set()
        max_heap = []

        for i, (u, v) in enumerate(edges):
            adj[u].append((v, succProb[i]))
            adj[v].append((u, succProb[i]))

        heapq.heappush(max_heap, (-1, start_node))


        while max_heap:
            pbt, node = heapq.heappop(max_heap)

            if node == end_node:
                return pbt * -1

            if (node) in visited:
                continue 

            visited.add(node)


            for neighbour, wt in adj[node]:
                if (neighbour) not in visited:
                    heapq.heappush(max_heap, ((wt * pbt), neighbour))
                    # visited.add((neighbour))

        return 0