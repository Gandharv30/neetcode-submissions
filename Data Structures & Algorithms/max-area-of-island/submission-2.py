class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        m = len(grid)
        n = len(grid[0])
        maxArea = 0

        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >=n or grid[i][j] != 1:
                return 0
            else:
                grid[i][j] = 0

                return 1 + dfs(i,j-1) + dfs(i,j+1) + dfs(i-1,j)+ dfs(i+1,j)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    maxArea = max(maxArea,dfs(i,j))
        return maxArea

