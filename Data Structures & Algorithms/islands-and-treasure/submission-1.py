"""

You are given a m x n 2D grid initialized with these three possible values:
    - -1 - A water cell that can not be traversed.
    - 0 - A treasure chest.
    - INF - A land cell that can be traversed. 
      We use the integer 2^31 - 1 = 2147483647 to represent INF.

Fill each land cell with the distance to its nearest treasure chest.
If a land cell cannot reach a treasure chest then the value should remain INF.

Assume the grid can only be traversed up, down, left, or right.

Modify the grid in-place.

---------------------------------------------------

Inputs:
    - grid: m rows, n cols
        - -1: water
            - cannot traverse
        - 0: treasure chest
        - INF: land cell
            - denoted as 2^31 - 1
            - can traverse

Notes:
    - water can NOT be traverse
    - land CAN be traversd
    - land cell -> treasure chest(s)
        - water should NOT impede path from land cell to treasure chest
    - can ONLY traverse on land
        - can only traverse in up, down, left, or right directions

Goal:
    - fill each land cell with distance to nearest treasure chest
    - keep INF if impossible to reach a treasure chest

Output:
    - modifying the grid in-place


---------------------------------------------------


Example 1:

Input: [
        [2147483647,-1,0,2147483647],
        [2147483647,2147483647,2147483647,-1],
        [2147483647,-1,2147483647,-1],
        [0,-1,2147483647,2147483647]
        ]

        [
        [INF,  -1,   0, INF],
        [INF, INF, INF,  -1],
        [INF,  -1, INF,  -1],
        [  0,  -1, INF, INF]
        ]

Output: [
        [3, -1,  0,  1],
        [2,  2,  1, -1],
        [1, -1,  2, -1],
        [0, -1,  3,  4]
        ]


Example 2:

Input: [
        [0,-1],
        [2147483647,2147483647]
        ]

        [
        [  0,  -1],
        [INF, INF]
        ]

Output: [
        [ 0, -1],
        [ 1,  2]
        ]


Example 3:
Input:[
    [  0,  -1,  0],
    [ -1, INF, -1],
    [  0,  -1,  0]
]


"""

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        q = deque()

        def addCell(r, c):
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS or
                (r, c) in visited or grid[r][c] == -1):
                return
            visited.add((r, c))
            q.append([r, c])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r, c])
                    visited.add((r, c))
        
        dist = 0

        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                addCell(r + 1, c)
                addCell(r - 1, c)
                addCell(r, c + 1)
                addCell(r, c - 1)

            dist += 1


    