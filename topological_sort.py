from collections import deque


def topological_sort(graph):
    indegree = {}
    for node in graph:
        indegree[node] = 0

    for node in graph:
        for neighbor in graph[node]:
            indegree[neighbor] += 1

    queue = deque()
    for node in graph:
        if indegree[node] == 0:
            queue.append(node)

    order = []
    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) < len(graph):
        return None
    return order


if __name__ == "__main__":
    graph = {
        0: [2, 3],
        1: [3, 4],
        2: [5],
        3: [5],
        4: [5],
        5: []
    }
    print("Տոպոլոգիական կարգը՝", topological_sort(graph))
