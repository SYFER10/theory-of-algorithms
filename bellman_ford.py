def bellman_ford(n, edges, start, show_passes=True):
    inf = float('inf')
    dist = [inf] * n
    dist[start] = 0
    passes = 0

    for _ in range(n - 1):
        changed = False
        passes += 1
        for u, v, weight in edges:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                changed = True
        if not changed:
            break
    if show_passes:
        print("Կատարված անցումների քանակը՝", passes)

    # Եթե հեռավորությունը դեռ նվազում է, ճանապարհի վրա կա բացասական ցիկլ։
    # Հաջորդ անցումները տարածում են -inf-ը ցիկլից հասանելի գագաթներին։
    for _ in range(n):
        changed = False
        for u, v, weight in edges:
            if dist[u] + weight < dist[v]:
                dist[v] = -inf
                changed = True
        if not changed:
            break
    return dist


def print_distances(dist):
    for value in dist:
        if value == float('inf'):
            print("∞", end=" ")
        elif value == float('-inf'):
            print("−∞", end=" ")
        else:
            print(value, end=" ")
    print()


if __name__ == '__main__':
    from dijkstra import dijkstra

    # Դասախոսության գրաֆը։ 2 → 3 → 2 ցիկլի կշիռն է 10 - 15 = -5։
    edges = [
        (0, 1, 5), (1, 5, 30), (1, 6, 60), (1, 2, 20),
        (2, 3, 10), (3, 2, -15), (2, 4, 75), (5, 6, 5),
        (6, 7, -50), (7, 8, -10), (5, 8, 50), (5, 4, 25),
        (4, 9, 100),
    ]
    print("Դասախոսության գրաֆը․ մեկնարկը 0 գագաթից է։")
    dist = bellman_ford(10, edges, 0)
    print_distances(dist)

    # Երկրորդ գրաֆում բոլոր կշիռները ոչ բացասական են։
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(2, 6), (3, 2)],
        2: [(1, 2), (3, 5)],
        3: [],
        4: [],
    }
    edges = []
    for u in graph:
        for v, weight in graph[u]:
            edges.append((u, v, weight))

    print("Երկրորդ գրաֆը․ բոլոր կշիռները ոչ բացասական են։")
    dist = bellman_ford(len(graph), edges, 0)
    dijkstra_dist, prev = dijkstra(graph, 0)
    print("Բելման–Ֆորդի հեռավորությունները՝")
    print_distances(dist)
    print("Դեյկստրայի հեռավորությունները՝")
    print_distances(dijkstra_dist)
    print("Արդյունքները համընկնո՞ւմ են։", "Այո" if dist == dijkstra_dist else "Ոչ")
