class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 1. check no cycle
        # 2. check full coverage

        visited = set()
        edge_map = defaultdict(list)
        for edge in edges:
            edge_map[edge[0]].append(edge[1])
            edge_map[edge[1]].append(edge[0])

        no_cycles = [True]
        def dfs(node: int, parent=None):
            if node in visited:
                no_cycles[0] = False
                return

            visited.add(node)

            for nei in edge_map[node]:
                if nei is not parent:
                    dfs(nei, parent=node)


        dfs(node=0)



        return True if len(visited) == n and no_cycles[0] else False