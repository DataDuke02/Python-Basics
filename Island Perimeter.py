class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    perimeter += 4

                    # Check bottom neighbor
                    if i + 1 < rows and grid[i + 1][j] == 1:
                        perimeter -= 2

                    # Check right neighbor
                    if j + 1 < cols and grid[i][j + 1] == 1:
                        perimeter -= 2

        return perimeter
