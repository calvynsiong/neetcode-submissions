class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        islands = 0

        def dfs(grid, row, col):
            # Out of bounds
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]) or grid[row][col]=="0": return

            grid[row][col] = "0"
            dfs(grid, row+1,col)
            dfs(grid, row-1,col)
            dfs(grid, row,col+1)
            dfs(grid, row,col-1)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]=="1":
                    dfs(grid, row, col)
                    islands +=1


        return islands
            