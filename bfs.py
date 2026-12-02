from collections import deque

def bfs_traversal(graph, start, target=None):
    """Return BFS order, parent map, and distance map."""
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    distance = {start: 0}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        if target is not None and node == target:
            break

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = node
                distance[neighbour] = distance[node] + 1
                queue.append(neighbour)

    return order, parent, distance


def reconstruct_path(parent, target):
    """Reconstruct a path from the BFS parent map."""
    if target not in parent:
        return []

    path = []
    current = target
    while current is not None:
        path.append(current)
        current = parent[current]

    return list(reversed(path))
