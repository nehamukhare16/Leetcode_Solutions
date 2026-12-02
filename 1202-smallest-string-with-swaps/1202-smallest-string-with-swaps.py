
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        # Find with Path Compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union by Rank
        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if rank[root_x] < rank[root_y]:
                parent[root_x] = root_y
            elif rank[root_x] > rank[root_y]:
                parent[root_y] = root_x
            else:
                parent[root_y] = root_x
                rank[root_x] += 1

        # Step 1: Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices by their connected component
        from collections import defaultdict

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        # Step 3: Sort characters in each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)

            for i, char in zip(sorted(indices), chars):
                result[i] = char

        return "".join(result)
