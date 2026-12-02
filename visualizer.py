import tkinter as tk
from graph_data import POSITIONS

BG = "#F4F7FB"
EDGE = "#AAB7C8"
NODE = "#DCE6F1"
VISITED = "#8CC9A5"
CURRENT = "#FFC857"
PATH = "#F28C45"
START = "#6C9BE8"
DESTINATION = "#B99AE8"

def draw_graph(canvas, graph, visited=None, current=None, path=None,
               start=None, destination=None):
    """Draw campus vertices and edges on a Tkinter Canvas."""
    visited = set(visited or [])
    path = list(path or [])
    path_edges = set()
    for i in range(len(path) - 1):
        path_edges.add(frozenset((path[i], path[i + 1])))

    canvas.delete("all")
    canvas.configure(bg=BG)

    # Draw edges first so that nodes appear on top.
    for node, neighbours in graph.items():
        x1, y1 = POSITIONS[node]
        for neighbour in neighbours:
            if POSITIONS[node] < POSITIONS[neighbour]:
                x2, y2 = POSITIONS[neighbour]
                edge_key = frozenset((node, neighbour))
                color = PATH if edge_key in path_edges else EDGE
                width = 5 if edge_key in path_edges else 2
                canvas.create_line(x1, y1, x2, y2, fill=color, width=width)

    # Draw vertices.
    for node, (x, y) in POSITIONS.items():
        if node == current:
            color = CURRENT
        elif node in path:
            color = PATH
        elif node == start:
            color = START
        elif node == destination:
            color = DESTINATION
        elif node in visited:
            color = VISITED
        else:
            color = NODE

        radius = 27
        canvas.create_oval(
            x-radius, y-radius, x+radius, y+radius,
            fill=color, outline="#34445A", width=2
        )
        # Split long names into readable lines.
        label = node.replace(" ", "\n") if len(node) > 11 else node
        canvas.create_text(
            x, y+43, text=label, fill="#263449",
            font=("Arial", 9, "bold"), justify="center"
        )

    canvas.create_text(
        15, 15, anchor="nw",
        text="Campus graph: circles = locations, lines = connecting paths",
        fill="#526176", font=("Arial", 10)
    )
