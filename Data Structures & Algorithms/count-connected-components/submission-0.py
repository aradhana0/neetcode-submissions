class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * (n)

    def find_parent(self, u):
        if u == self.parent[u]:
            return u

        self.parent[u] = self.find_parent(self.parent[u])
        return self.parent[u]

    def union_by_rank(self, u, v):
        ulp_u = self.find_parent(u)
        ulp_v = self.find_parent(v)

        if ulp_u == ulp_v:
            return

        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v

        elif self.rank[ulp_u] > self.rank[ulp_v]:
            self.parent[ulp_v] = ulp_u

        else:
            self.parent[ulp_u] = ulp_v
            self.rank[ulp_v] += 1

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        ds = DisjointSet(n)
        connectedLeaders = set()

        for u,v in edges:
            ds.union_by_rank(u, v)

        for v in range(n):
            ulp_v = ds.find_parent(v)
            if ulp_v not in connectedLeaders:
                connectedLeaders.add(ulp_v)

        return len(connectedLeaders)