
from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Step 1: Assign a unique group to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs and indegree arrays
        group_graph = defaultdict(list)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Step 3: Build both graphs
        for item in range(n):
            for prev in beforeItems[item]:

                if group[prev] == group[item]:
                    item_graph[prev].append(item)
                    item_indegree[item] += 1

                else:
                    group_graph[group[prev]].append(group[item])
                    group_indegree[group[item]] += 1

        # Step 4: Topological sort function
        def topo_sort(graph, indegree, total):

            queue = deque()

            for i in range(total):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == total:
                return result

            return []

        # Step 5: Sort groups
        sorted_groups = topo_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Step 6: Sort items
        sorted_items = topo_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Step 7: Group sorted items together
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Step 8: Build final answer using sorted group order
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
