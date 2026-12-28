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
            return True

        if self.rank[ulp_u] < self.rank[ulp_v]:
            self.parent[ulp_u] = ulp_v

        elif self.rank[ulp_u] > self.rank[ulp_v]:
            self.parent[ulp_v] = ulp_u

        else:
            self.parent[ulp_u] = ulp_v
            self.rank[ulp_v] += 1

        


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emailMap = {}
        accountsToMerge = {}
        ds = DisjointSet(len(accounts))

        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in emailMap:
                    ds.union_by_rank(i, emailMap[email])
                else:
                    emailMap[email] = i

        emailGroup = defaultdict(list)

        for e, i in emailMap.items():
            leader = ds.find_parent(i)
            emailGroup[leader].append(e)

        res = []

        # print(emailGroup)
        for i, email in emailGroup.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroup[i]))


        return res



















