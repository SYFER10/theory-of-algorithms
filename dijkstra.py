def dijkstra(graph, start):
    n = len(graph)
    inf = float('inf')
    dist = [inf] * n
    prev = [None] * n
    visited = [False] * n
    dist[start] = 0

    for _ in range(n):
        # Ընտրում ենք ամենամոտ չայցելված գագաթը։
        node = None
        best = inf
        for v in range(n):
            if not visited[v] and dist[v] < best:
                best = dist[v]
                node = v
        if node is None:
            break

        visited[node] = True
        for v, weight in graph[node]:
            new_dist = dist[node] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = node
    return dist, prev


def get_path(prev, start, end):
    route = []
    node = end
    while node is not None:
        route.append(node)
        if node == start:
            route.reverse()
            return route
        node = prev[node]
    return []


if __name__ == '__main__':
    # Դեյկստրայի ալգորիթմի համար կողերի կշիռները պետք է լինեն ոչ բացասական։
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(2, 6), (3, 2)],
        2: [(1, 2), (3, 5)],
        3: [],
    }
    dist, prev = dijkstra(graph, 0)
    print("Հեռավորությունները 0 գագաթից՝", dist)
    print("Կարճագույն ճանապարհը 0-ից 3՝", get_path(prev, 0, 3))
