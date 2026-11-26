graph = {
    'A': [('B', 4), ('C', 2), ('D', 7)],
    'B': [('A', 4), ('E', 3)],
    'C': [('A', 2), ('F', 4)],
    'D': [('A', 7), ('E', 5), ('F', 3), ('G', 2)],
    'E': [('B', 3), ('D', 5), ('G', 3), ('H', 6)],
    'F': [('C', 4), ('D', 3)],
    'G': [('D', 2), ('E', 3), ('H', 2)],
    'H': [('E', 6), ('G', 2)]
}
 
coords = {
    'A': (0, 0),
    'B': (0, 4),
    'C': (2, 0),
    'D': (6, 3),
    'E': (3, 6),
    'F': (5, -1),
    'G': (8, 3),
    'H': (10, 3)
} 
 
def dfs(start, target):
    stack = [[start]]
    visited = set()
 
    while stack:
        path = stack.pop()
        node = path[-1]
 
        if node == target:
            return path
 
        if node not in visited:
            visited.add(node)
 
            for neighbor, distance in sorted(graph[node], reverse=True):
                stack.append(path + [neighbor])
 
 
print("DFS:", " -> ".join(dfs("A", "H"))) 