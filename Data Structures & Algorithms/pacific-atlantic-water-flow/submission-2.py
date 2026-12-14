class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pacific_set = set()
        atlantic_set = set()

        directions = [[1,0], [-1,0], [0,1], [0,-1]]

        def dfs(row, col, set_name, prev_height) -> None:
            if (row < 0 or row >= len(heights) or col < 0 or col >= len(heights[0]) or heights[row][col] < prev_height):
                return

            set_name.add((row,col))

            for dir_r, dir_c in directions:
                r = row + dir_r
                c = col + dir_c

                if (r,c) not in set_name:
                    dfs(r,c, set_name, heights[row][col])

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


