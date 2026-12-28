class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.rank = [1] * (n+1)

    def find_parent(self, u):
        if u == self.parent[u]:
            return u

        self.parent[u] = self.find_parent(self.parent[u])
        return self.parent[u]

    def union_by_rank(self, u, v):
        ulp_u = self.find_parent(u)
        ulp_v = self.find_parent(v)

        if ulp_u == ulp_v:
            return True

        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v

        elif self.rank[ulp_u] > self.rank[ulp_v]:
            self.parent[ulp_v] = ulp_u

        else:
            self.parent[ulp_u] = ulp_v
            self.rank[ulp_v] += 1

        



class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        output = []
        n = len(edges)
        ds = DisjointSet(n)

        for u, v in edges:
            if ds.union_by_rank(u,v):
                output.append([u,v])

        return output[-1]















