def dfs_traversal(graph, start, target=None):
    """Return DFS order using an explicit stack."""
    stack = [start]
    visited = set()
    parent = {start: None}
    order = []

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        order.append(node)

        if target is not None and node == target:
            break

        # Reverse insertion preserves the displayed adjacency order.
        for neighbour in reversed(graph[node]):
            if neighbour not in visited:
                if neighbour not in parent:
                    parent[neighbour] = node
                stack.append(neighbour)

    return order, parent
