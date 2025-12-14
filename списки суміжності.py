import random
import time

class DSU:
    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.rank = [0] * (n + 1)

    def find_set(self, v):
        if self.parent[v] != v:
            self.parent[v] = self.find_set(self.parent[v])
        return self.parent[v]

    def union(self, u, v):
        root_u = self.find_set(u)
        root_v = self.find_set(v)
        if root_u != root_v:
            if self.rank[root_u] < self.rank[root_v]:
                self.parent[root_u] = root_v
            elif self.rank[root_u] > self.rank[root_v]:
                self.parent[root_v] = root_u
            else:
                self.parent[root_v] = root_u
                self.rank[root_u] += 1
            return True
        return False

def generate_graph_adj_list(n, density, min_weight=1, max_weight=100):
    adj = {i: [] for i in range(1, n + 1)}
    count = 0
    for u in range(1, n + 1):
        for v in range(u + 1, n + 1):
            if random.random() < density:
                w = random.randint(min_weight, max_weight)
                adj[u].append((v, w))
                adj[v].append((u, w))
                count += 1
    return adj, count

def kruskal_adj_list(n, adj_list):

    edges = []
    for u in range(1, n + 1):
        for v, w in adj_list[u]:
            if u < v:
                edges.append((w, u, v))

    sorted_edges = sorted(edges, key=lambda x: x[0])
    dsu = DSU(n)
    mst = []
    mst_weight = 0
    for w, u, v in sorted_edges:
        if dsu.find_set(u) != dsu.find_set(v):
            dsu.union(u, v)
            mst.append((w, u, v))
            mst_weight += w
    return mst, mst_weight

DENSITIES = [0.6, 0.7, 0.8, 0.9, 1]
SIZES = [110, 120, 130, 140, 150, 160, 170, 180, 190, 200]

print(f"--- ЕКСПЕРИМЕНТ: СПИСОК СУМІЖНОСТІ ---")
print(f"{'Щільність':<10} | {'V (Вершин)':<12} | {'E (Ребер)':<10} | {'Час (сек)':<15}")
print("-" * 60)

results = []

for density in DENSITIES:
    print(f"--- Серія тестів для щільності {int(density * 100)}% ---")

    for V in SIZES:
        adj_list, E = generate_graph_adj_list(V, density)


        start_time = time.perf_counter()
        kruskal_adj_list(V, adj_list)
        end_time = time.perf_counter()
        duration = end_time - start_time

        print(f"{density:<10} | {V:<12} | {E:<10} | {duration:.6f}")

        results.append({
            "density": density,
            "V": V,
            "E": E,
            "time": duration
        })
    print("-" * 60)
