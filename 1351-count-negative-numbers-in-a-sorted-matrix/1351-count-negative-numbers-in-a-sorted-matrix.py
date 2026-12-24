class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        count=0
        col=len(grid[0])
        for i in range(len(grid)):
            for j in range(col):
                if grid[i][j] < 0:
                    count+=1
        return count            