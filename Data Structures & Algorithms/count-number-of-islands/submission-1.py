"""
Inputs:
    - grid: 2D matrix
        - rows x cols => r x c => r = m, c = n 

Notes:
    - each element grid[m][n] is a STRING not an int
        - we are checking for "1" and "0"
    - island if 1, water if 0
    - assume the entire grid is surrounded by 0s (surrounded by water)
    - islands are contiguous (considered part of the same island) if to the right/left or up/down it's a 1

Actions:
    - start at 0,0
    - look at 0,1, 1,0, 0,-1, -1,0 (last two are invalid)
        - if either of those 4 coords are not in bounds, we don't consider
        - if either of those 4 coords are not 1s, we don't care
    
    - do bfs on the next element if we haven't already done bfs on it

    - keep repeating above steps until we reach the end and get what we need (k: num of islands) 

Outputs:
    - k: number of islands

"""

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        islands = 0

        def bfs(r, c):
            q = deque()
            grid[r][c] = "0"
            q.append((r, c))

            while q:
                row, col = q.popleft()
                
                for dr, dc in dirs:
                    nr, nc = dr + row, dc + col
                    
                    if (nr < 0  or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] == '0'):
                        continue
                    
                    q.append((nr, nc))
                    grid[nr][nc] = "0"

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    bfs(r, c)
                    islands += 1
        
        return islands



