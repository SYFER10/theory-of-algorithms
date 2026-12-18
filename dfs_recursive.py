def dfs_recursive(graph, node, visited, order):
    if node in visited:
        return
    visited.add(node)
    order.append(node)
    for neighbor, weight in graph[node]:
        dfs_recursive(graph, neighbor, visited, order)


if __name__ == "__main__":
    from dfs_iterative import dfs_iterative

    # Դասի գրաֆում յուրաքանչյուր զույգ պարունակում է հարևանի համարը և կողի կշիռը։
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(2, 6)],
        2: [(0, 4), (1, 1), (3, 2)],
        3: [],
    }
    order = []
    dfs_recursive(graph, 0, set(), order)
    print("Ռեկուրսիվ շրջանցում՝", order)
    print("Իտերատիվ շրջանցում՝", dfs_iterative(graph, 0))

    chain = {}
    for node in range(4999):
        chain[node] = [(node + 1, 1)]
    chain[4999] = []

    order = []
    try:
        dfs_recursive(chain, 0, set(), order)
        print("Շղթայի ռեկուրսիվ շրջանցումն ավարտվեց։ Այցելած գագաթներ՝", len(order))
    except RecursionError:
        print("Շղթայի ռեկուրսիվ շրջանցումը հասավ կանչերի խորության սահմանին։ Այցելած գագաթներ՝", len(order))

    order = dfs_iterative(chain, 0)
    print("Շղթայի իտերատիվ շրջանցումն ավարտվեց։ Այցելած գագաթներ՝", len(order))
    print("Երևանի ճանապարհային ցանցի համար կընտրեի հարևանության ցուցակը, "
          "քանի որ ամեն խաչմերուկ անմիջապես կապված է ընդամենը մի քանի այլ խաչմերուկների հետ։")
