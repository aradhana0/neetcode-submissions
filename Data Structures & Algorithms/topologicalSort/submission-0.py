class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        sorted_nodes = []
        visited = [0] * n
        adj = {}

        def dfs(node):
            if visited[node] == 2:
                return True
            if visited[node] == 1:
                return False

            visited[node] = 1
            print(node, adj)
            if node in adj:
                for neighbour in adj[node]:
                    if not dfs(neighbour):
                        return False
            visited[node] = 2
            sorted_nodes.append(node)

            return True

        for u,v in edges:
            if u in adj:
                adj[u].append(v)
            else: 
                adj[u] = [v]
        # print(adj)



        for node in range(n):
            if not visited[node]:
                if not dfs(node):
                    return []

        return sorted_nodes[::-1]