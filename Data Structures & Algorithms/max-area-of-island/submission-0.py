"""
You are given a matrix grid where grid[i] is either a 0 (representing water) or 1 (representing land).
    - grid[i] is 0 OR 1
    - 0 = water, 1 = land

An island is defined as a group of 1's connected horizontally or vertically. 
    - island: group of 1s connected horizontally or vertically
    - horizontally: grid[i]'s immediate left or right neighbor
    - vertically: grid[i]'s immediate top or bottom neighbor 

You may assume all four edges of the grid are surrounded by water.
    - 0s surround the entire grid

The area of an island is defined as the number of cells within the island.
    - area: number of cells in the island 
        - in other words: how many 1s make it up

Return the maximum area of an island in grid. 
    - return max area of an island

If no island exists, return 0.
    - if islands = 0, return 0


Inputs: 
    - grid: 2D matrix of 0s and 1s
    - grid[r][c]: either 0 or 1


Actions:
    - start at 0, 0
    - if grid[0][0] == 1, perform bfs
        - check four direcitons: [1, 0], [-1, 0], [0, -1], [0, 1] for any 1s
        - continue bfs until we no longer see 1s in any 4 directions
        - have a counter that counts how many 1s have been seen so far
            - store this in a variable that updates if its current count is less than the counter
            - init to 0
    - after going through all grid cells, we return the counter (gonna call it res)
    

Outputs:
    - return max area of an island
    - if no islands, return 0

"""


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        directions = [[1, 0], [-1, 0], [0, -1], [0, 1]]
        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = 0
            area = 1

            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc
                    if (nr < 0 or nr >= ROWS or
                        nc < 0 or nc >= COLS or
                        grid[nr][nc] == 0
                    ):
                        continue

                    q.append((nr, nc))
                    grid[nr][nc] = 0
                    area += 1
                    
            return area


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, bfs(r, c))
        
        return maxArea







        