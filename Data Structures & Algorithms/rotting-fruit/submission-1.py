class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        FRESH = 1 
        ROTTEN = 2
        fruit = 0
        q = deque()
        time = 0
        directions = [
            (0,1),
            (0,-1),
            (-1,0),
            (1,0)
        ]


        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == FRESH:
                    fruit+=1
                elif grid[i][j] == ROTTEN:
                    q.append((i,j))

        while q and fruit > 0:
            length = len(q)
            for _ in range(length):
                r,c = q.popleft()

                for dr,dc in directions:
                    row,col = dr+r,dc+c

                    if (0 <= row < ROWS) and (0 <= col < COLS) and( grid[row][col]) == 1:
                        grid[row][col] = 2
                        q.append((row,col))
                        fruit -=1
            time+=1
        return time if fruit == 0 else -1




        

        return time

