class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        total_time = 0
        min_heap = [(0, k)]
        shortest = dict()
        adj = [[] for _ in range(n+1)]

        for u,v,t in times:
            adj[u].append((v, t))
        
        while min_heap:
            w, node = heapq.heappop(min_heap)
    
            if node in shortest:
                continue

            shortest[node] = w

            for node2, t in adj[node]:
                if node2 not in shortest:
                    total_time = w + t
                    heapq.heappush(min_heap, (total_time, node2))
                    # print(adj,min_heap)
        print(shortest, adj)
        return max(shortest.values()) if len(shortest) == n else -1