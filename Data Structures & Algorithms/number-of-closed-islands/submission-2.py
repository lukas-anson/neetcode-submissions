from collections import deque
class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1,0], [-1,0], [0,1], [0,-1]]

        def bfs(start_row, start_col) -> bool:
            q = deque([(start_row, start_col)])
            grid[start_row][start_col] = 1
            is_closed = True
    
            while q:
                r, c = q.popleft()

                for r_dir, c_dir in directions:
                    row = r_dir + r
                    col = c_dir + c
    
                    if (row < 0 or row >= ROWS or col < 0 or col >= COLS):
                        is_closed = False
                        continue
                    if grid[row][col] == 1:
                        continue
                            
                    else:
                        q.append((row,col))
                        grid[row][col] = 1
            return is_closed
        
        answer = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    if bfs(r,c):
                        answer += 1
    
        return answer

