from bfs import bfs_traversal, reconstruct_path
from dfs import dfs_traversal
from timer import measure_execution

def compare_algorithms(graph, start, destination):
    """Run BFS and DFS and return their traversal and timing results."""
    (bfs_result, bfs_time) = measure_execution(
        bfs_traversal, graph, start, destination
    )
    (dfs_result, dfs_time) = measure_execution(
        dfs_traversal, graph, start, destination
    )

    bfs_order, parent, distance = bfs_result
    dfs_order, _ = dfs_result
    shortest_path = reconstruct_path(parent, destination)

    return {
        "bfs_order": bfs_order,
        "dfs_order": dfs_order,
        "bfs_time": bfs_time,
        "dfs_time": dfs_time,
        "path": shortest_path,
        "edges": max(0, len(shortest_path) - 1),
        "distance": distance.get(destination),
    }
