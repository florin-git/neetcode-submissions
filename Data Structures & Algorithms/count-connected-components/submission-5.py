class UnionFind:
    def __init__(self, num_nodes):
        self.parents = list(range(num_nodes))
        self.size = [1 for _ in range(num_nodes)]
        self.components = num_nodes

    def find(self, node):
        cur = node

        while cur != self.parents[cur]:
            self.parents[cur] = self.parents[self.parents[cur]]
            cur = self.parents[cur]

        return cur

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return True
        
        if self.size[pu] < self.size[pv]:
            pu, pv = pv, pu

        self.parents[pv] = pu
        self.size[pu] += self.size[pv]

        self.components -= 1

        return False


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:


        uf = UnionFind(n)

        for a, b in edges:
            uf.union(a, b)

        return uf.components


        