from bellman_ford import bellman_ford, print_distances


INF = float('inf')


def floyd_warshall(matrix):
    n = len(matrix)
    dist = [row[:] for row in matrix]
    nxt = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = min(0, dist[i][i])
        for j in range(n):
            if dist[i][j] != INF:
                nxt[i][j] = j

    # Փորձում ենք i-ից j հասնել k միջանկյալ գագաթով։
    for k in range(n):
        for i in range(n):
            for j in range(n):
                new_dist = dist[i][k] + dist[k][j]
                if new_dist < dist[i][j]:
                    dist[i][j] = new_dist
                    nxt[i][j] = nxt[i][k]

    # Եթե i-ից կարելի է հասնել բացասական ցիկլին, իսկ այնտեղից՝ j-ին,
    # ապա i-ից j ճանապարհի կշիռը կարելի է անվերջ փոքրացնել։
    for k in range(n):
        if dist[k][k] < 0:
            for i in range(n):
                for j in range(n):
                    if dist[i][k] != INF and dist[k][j] != INF:
                        dist[i][j] = -INF
                        nxt[i][j] = None
    return dist, nxt


def path(nxt, dp, start, end):
    if dp[start][end] == INF:
        return []
    if dp[start][end] == -INF:
        return None

    route = [start]
    node = start
    while node != end:
        node = nxt[node][end]
        route.append(node)
    return route


if __name__ == '__main__':
    # 3 → 4 → 3 ցիկլի կշիռը -1 է։
    matrix = [
        [0,   4,   1,   INF, INF],
        [INF, 0,   INF, INF, INF],
        [INF, 1,   0,   3,   INF],
        [INF, INF, INF, 0,   -2],
        [INF, INF, INF, 1,   0],
    ]
    dist, nxt = floyd_warshall(matrix)
    print("Հեռավորությունների մատրիցը՝")
    for row in dist:
        print_distances(row)

    print("Կարճագույն ճանապարհը 0-ից 1՝", path(nxt, dist, 0, 1))
    if path(nxt, dist, 4, 0) == []:
        print("4-ից 0 ճանապարհ չկա։")
    if path(nxt, dist, 0, 4) is None:
        print("0-ից 4 կարճագույն ճանապարհ չկա․ բացասական ցիկլով ամեն անցում փոքրացնում է արժեքը։")

    n = len(matrix)
    edges = []
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != INF:
                edges.append((i, j, matrix[i][j]))

    for start in range(n):
        other_dist = bellman_ford(n, edges, start, show_passes=False)
        same = dist[start] == other_dist
        print(f"{start} գագաթից արդյունքները համընկնո՞ւմ են։", "Այո" if same else "Ոչ")
