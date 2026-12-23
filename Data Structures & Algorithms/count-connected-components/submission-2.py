class DSU:
    def __init__(self, n):
        self.parents = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])

        return self.parents[x]

    def union(self, a , b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a

        self.parents[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        
        return True


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges: return n
        dsu = DSU(n)
        ans = 1

        parent = []
        visited = set()

        for u, v in edges:
            if dsu.union(u,v):
                n -= 1
            

        return n