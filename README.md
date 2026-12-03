## Visualization

[Click here to view the Campus Navigation BFS vs DFS Dashboard](file:///C:/Users/k.TEJASREESAI/OneDrive/Desktop/campus-navigation-bfs-dfs/campus-navigation-bfs-dfs/index.html)

# 🏫 Campus Navigation System – BFS vs DFS

## 1. Project Overview

The **Campus Navigation System** is a Python-based desktop application that helps users understand and visualize navigation between different locations on a college campus.

The project uses a **Graph Data Structure** to represent campus buildings and paths. It implements two important graph traversal algorithms:

- **Breadth-First Search (BFS)**
- **Depth-First Search (DFS)**

The application is developed using Python's Tkinter library and provides a graphical interface to visualize the algorithms, identify routes, and compare their performance.

## 2. Problem Statement

A college campus contains multiple buildings, laboratories, classrooms, libraries, and other facilities connected by different paths.

Finding a route between two locations can be difficult when the campus has many interconnected places.

The objective is to develop a Campus Navigation System that represents campus locations using a graph and applies BFS and DFS algorithms to explore routes between locations.

The system also compares both algorithms based on traversal order, execution time, and shortest-path availability.

## 3. Objectives

- Represent campus locations using a graph.
- Implement BFS and DFS traversal algorithms.
- Visualize the traversal process through a graphical interface.
- Identify the shortest path between two campus locations.
- Display visited nodes and traversal order.
- Measure and compare algorithm execution times.
- Understand the differences between BFS and DFS.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Tkinter | Graphical User Interface |
| Graph Data Structure | Represent campus locations |
| BFS | Shortest-path searching in an unweighted graph |
| DFS | Depth-first graph traversal |
| Time Module | Measure execution time |

## 5. Algorithms Used

### A. Breadth-First Search (BFS)

Breadth-First Search is a graph traversal algorithm that explores nodes level by level.

It uses a **Queue (FIFO – First In, First Out)** data structure.

**Working:**
1. Start from the selected source location.
2. Mark the source as visited.
3. Insert it into the queue.
4. Remove a node from the queue.
5. Visit its unvisited neighbouring nodes.
6. Continue until the destination is found or all reachable nodes are visited.

**Advantages:**
- Finds the shortest path in an unweighted graph.
- Explores nodes level by level.
- Useful for campus route navigation.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

### B. Depth-First Search (DFS)

Depth-First Search is a graph traversal algorithm that explores one path as deeply as possible before backtracking.

It uses a **Stack (LIFO – Last In, First Out)** data structure or recursion.

**Working:**
1. Start from the selected source location.
2. Mark the source as visited.
3. Visit an unvisited neighbouring node.
4. Continue exploring deeper into the graph.
5. Backtrack when no unvisited neighbours remain.
6. Continue until the destination is found or all reachable nodes are visited.

**Advantages:**
- Explores deeply connected paths.
- Useful for exploring all reachable locations.
- Requires a stack or recursion.

**Limitation:**
DFS does not guarantee the shortest path.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

## 6. BFS vs DFS Comparison

| Feature | BFS | DFS |
|---|---|---|
| Full Form | Breadth-First Search | Depth-First Search |
| Data Structure | Queue | Stack |
| Working Method | Level by level | Depth first |
| Traversal | Visits nearby nodes first | Explores deeper nodes |
| Shortest Path | Guaranteed in unweighted graphs | Not guaranteed |
| Time Complexity | O(V + E) | O(V + E) |
| Space Complexity | O(V) | O(V) |
| Applications | Shortest route finding | Graph exploration |

**Conclusion:** BFS is more suitable for finding the minimum number of edges between two campus locations in an unweighted graph.

## 7. Project Features

- Interactive desktop application using Tkinter.
- Graphical representation of campus locations.
- BFS traversal visualization.
- DFS traversal visualization.
- Selection of source and destination locations.
- Animation of visited nodes.
- Shortest-path identification using BFS.
- Execution-time measurement.
- BFS and DFS comparison table.
- Reset option to restart the visualization.
- Adjustable visualization speed.

## 8. Campus Graph Representation

The campus is represented as an undirected graph.

**Vertices (V):**
- Main Gate
- Library
- Admin Block
- Canteen
- Block A
- Block B
- Auditorium
- Computer Lab
- Science Lab

**Edges (E):**

Edges represent the paths connecting different campus locations.

Each vertex represents a campus location, and each edge represents a direct connection between two locations.

## 9. Project Folder Structure

```text
Campus_Navigation/
│
├── main.py
├── graph_data.py
├── bfs.py
├── dfs.py
├── comparison.py
├── visualizer.py
└── timer.py
```

### File Description

| File | Description |
|---|---|
| main.py | Main Tkinter application |
| graph_data.py | Stores campus graph and node positions |
| bfs.py | Implements BFS traversal and path reconstruction |
| dfs.py | Implements DFS traversal |
| comparison.py | Compares BFS and DFS performance |
| visualizer.py | Draws and visualizes the campus graph |
| timer.py | Measures algorithm execution time |
