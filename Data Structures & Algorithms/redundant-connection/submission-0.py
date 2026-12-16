class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        # union find, rebuild the list, when you have a situation where the nodes share the same parent then add that node to a list, at the end, pop the right most most recent

        parent = list(range(len(edges) + 1))
        length = [1] * (len(edges) + 1)
        answer_list = []

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(a,b):
            root_a, root_b = find(a), find(b)

            if root_a == root_b:
                answer_list.append([a,b])
                return False
            
            if length[root_a] < length[root_b]:
                root_a, root_b = root_b, root_a
            
            parent[root_b] = root_a
            length[root_a] += length[root_b]
            return True
        
        for a,b in edges:
            union(a,b)
        return answer_list[-1]
                
