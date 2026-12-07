class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        head = None

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    head = (i, j)
                    break
            if head:
                break

        if head is None:
            return 0

        visited = set()

        def dfs(x, y):
            # Out of bounds contributes 1 edge
            if (
                x < 0
                or y < 0
                or x >= len(grid)
                or y >= len(grid[0])
            ):
                return 1

            # Water contributes 1 edge
            if grid[x][y] == 0:
                return 1

            # Already visited land contributes nothing
            if (x, y) in visited:
                return 0

            visited.add((x, y))

            return (
                dfs(x - 1, y)
                + dfs(x + 1, y)
                + dfs(x, y - 1)
                + dfs(x, y + 1)
            )

        return dfs(*head)