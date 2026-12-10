class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        

        # run dfs and make sure there are no circular repeats the seen tracker will be seen per node and we want to set the
        # already seen node to empty so we don't have to do extra work


        adj_list = {i: [] for i in range(n)}

        for node, edge in edges:
            adj_list[node].append(edge)
            adj_list[edge].append(node)

        print(adj_list)

        seen = set()

        def dfs(node, prev) -> bool:
            if node in seen:
                return False
            
            seen.add(node)

            for edge in adj_list[node]:
                if edge == prev:
                    continue
                if not dfs(edge, node):
                    return False
            return True
                
        return dfs(0, -1) and len(seen) == n
