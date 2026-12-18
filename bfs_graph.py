from collections import deque


def bfs(graph, start):
    queue = deque([start])
    distances = {start: 0}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return order, distances


if __name__ == "__main__":
    graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
    order, distances = bfs(graph, 0)
    print("Այցելությունների կարգը՝", order)
    print("Հեռավորությունները 0 գագաթից՝", distances)
