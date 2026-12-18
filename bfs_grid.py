from collections import deque


def bfs_grid(grid):
    rows = len(grid)
    cols = len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)

    queue = deque([start])
    previous = {start: None}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        r, c = queue.popleft()
        if grid[r][c] == "E":
            # Ելքից հետ ենք գնում մինչև սկզբնական վանդակը։
            path = []
            cell = (r, c)
            while cell is not None:
                path.append(cell)
                cell = previous[cell]
            path.reverse()
            return len(path) - 1, path

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != "#" and (nr, nc) not in previous:
                    previous[(nr, nc)] = (r, c)
                    queue.append((nr, nc))

    return -1, []


if __name__ == "__main__":
    grid = [
        "S..#...",
        ".#...#.",
        ".#.....",
        "..##...",
        "#.#E.#.",
    ]
    distance, path = bfs_grid(grid)
    print("Քայլերի քանակը՝", distance)
    print("Ճանապարհը՝", path)
