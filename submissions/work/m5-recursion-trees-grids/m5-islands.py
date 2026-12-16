from collections import deque


def num_islands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                queue = deque([(r, c)])
                grid[r][c] = "0"

                while queue:
                    x, y = queue.popleft()

                    for nx, ny in [(x-1,y), (x+1,y), (x,y-1), (x,y+1)]:
                        if 0 <= nx < rows and 0 <= ny < cols:
                            if grid[nx][ny] == "1":
                                grid[nx][ny] = "0"
                                queue.append((nx, ny))
    # for every cell: if it is "1", count it and sink the whole island to "0"
    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
print(num_islands(grid))
