class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        island_count = 0

        def dfs(i,j):
            if grid[i][j] == "0":
                return

            grid[i][j] = "0"

            # right
            if len(grid) > i + 1:
                dfs(i+1, j)

            # left
            if j > 0:
                dfs(i, j - 1)

            # down
            if len(grid[i]) > j + 1:
                dfs(i, j+1)

            # up
            if i > 0:
                dfs(i - 1, j)

        
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    print(i,j)
                    island_count += 1
                    dfs(i,j)

        return island_count
    
        