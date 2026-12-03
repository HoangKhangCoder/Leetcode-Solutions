from collections import deque
from typing import List
import numpy as np
from scipy.sparse import csr_matrix

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign virtual singleton group IDs to ungrouped items
        total_groups = m
        g_map = list(group)
        for i, g in enumerate(g_map):
            if g == -1:
                g_map[i] = total_groups
                total_groups += 1

        # 2. Construct item and group adjacency lists + in-degree vectors
        item_adj: List[List[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n

        group_adj: List[List[int]] = [[] for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for v, preds in enumerate(beforeItems):
            gv = g_map[v]
            item_indeg[v] = len(preds)
            for u in preds:
                item_adj[u].append(v)
                gu = g_map[u]
                if gu != gv:
                    group_adj[gu].append(gv)
                    group_indeg[gv] += 1

        def topo_sort(adj: List[List[int]], indeg: List[int]) -> List[int]:
            q = deque(i for i, d in enumerate(indeg) if d == 0)
            order: List[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(indeg) else []

        item_order = topo_sort(item_adj, item_indeg)
        if not item_order:
            return []

        group_order = topo_sort(group_adj, group_indeg)
        if not group_order:
            return []

        # 3. Scatter items into group buckets in topological order
        buckets: List[List[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            buckets[g_map[item]].append(item)

        ans: List[int] = []
        for g in group_order:
            ans.extend(buckets[g])
        return ans