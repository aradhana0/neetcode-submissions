class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        min_heap = [(0, k)]
        shortest = {}
        adj = [[] for _ in range(n + 1)]  # O(V)

        for u, v, t in times:             # O(E)
            adj[u].append((v, t))

        while min_heap:                  # O(E) iterations
            w, node = heapq.heappop(min_heap)  # O(log E)

            if node in shortest:         # O(1) average
                continue

            shortest[node] = w           # O(1) average

            for node2, t in adj[node]:   # O(E) across all iterations
                if node2 not in shortest:
                    heapq.heappush(
                        min_heap, (w + t, node2)
                    )                    # O(log E)

        total = list(shortest.values())
        return total[-1] if len(shortest) == n else -1