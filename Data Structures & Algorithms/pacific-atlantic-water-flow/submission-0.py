class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pacific_set = set()
        atlantic_set = set()

        def dfs(r, c, set_name, prev_height):

            directions = [[0,1], [0,-1], [1,0], [-1,0]]

            if (r < 0 or r >= len(heights) or c < 0 or c >= len(heights[0]) or heights[r][c] < prev_height):
                return
            
            set_name.add((r,c))

            for r_dir, c_dir in directions:
                row = r + r_dir
                col = c + c_dir

                if (row, col) not in set_name:
                    dfs(row, col, set_name, heights[r][c])

        # print("Pacific left")
        for i in range(len(heights)):
            index = heights[i][0]
            row = i
            col = 0
            dfs(row, col, pacific_set, heights[row][col])

        # print("Atlantic right")
        for i in range(len(heights)):
            index = heights[i][len(heights[0]) - 1]
            row = i
            col = len(heights[0]) - 1
            dfs(row, col, atlantic_set, heights[row][col])

        # print("Pacific top")
        for j in range(len(heights[0])):
            index = heights[0][j]
            row = 0
            col = j
            dfs(row, col, pacific_set, heights[row][col])

        # print("Atlantic bottom")
        for j in range(len(heights[0])):
            index = heights[len(heights) - 1][j]
            row = len(heights) - 1
            col = j
            dfs(row, col, atlantic_set, heights[row][col])

        return [[r,c] for r,c in pacific_set & atlantic_set]


