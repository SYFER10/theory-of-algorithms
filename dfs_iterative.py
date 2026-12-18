def dfs_iterative(graph, start):
    stack = [start]
    visited = set()
    order = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)

        # Հարևաններն ավելացնում ենք հակառակ հերթով, որ առաջինին առաջինն այցելենք։
        for neighbor, weight in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)

    return order


if __name__ == "__main__":
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(2, 6)],
        2: [(0, 4), (1, 1), (3, 2)],
        3: [],
    }
    print("Իտերատիվ շրջանցում՝", dfs_iterative(graph, 0))
