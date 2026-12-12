class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        ROWS, COLS = len(matrix), len(matrix[0])
        cache = {} 
        directions = [[1,0], [-1,0], [0,1], [0,-1]]

        def dfs(r,c, prev) -> int:
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS or matrix[r][c] <= prev):
                return 0
            if (r,c) in cache:
                return cache[(r,c)]

            res = 1
            for dir in directions:
                res = max(res, 1 + dfs(r + dir[0], c + dir[1], matrix[r][c]))
            cache[(r,c)] = res
            return res

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,-1)
        return max(cache.values())
