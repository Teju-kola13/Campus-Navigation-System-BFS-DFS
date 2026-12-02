# Campus locations are vertices; connecting paths are undirected edges.
GRAPH = {
    "Main Gate": ["Library", "Admin Block", "Canteen"],
    "Library": ["Main Gate", "Block A", "Auditorium"],
    "Admin Block": ["Main Gate", "Block A", "Block B"],
    "Canteen": ["Main Gate", "Block B"],
    "Block A": ["Library", "Admin Block", "Computer Lab"],
    "Block B": ["Admin Block", "Canteen", "Science Lab"],
    "Auditorium": ["Library", "Science Lab"],
    "Computer Lab": ["Block A", "Science Lab"],
    "Science Lab": ["Block B", "Auditorium", "Computer Lab"],
}

# Fixed coordinates are used to draw the campus graph on a Tkinter Canvas.
POSITIONS = {
    "Main Gate": (90, 245),
    "Library": (245, 105),
    "Admin Block": (245, 245),
    "Canteen": (245, 385),
    "Block A": (430, 155),
    "Block B": (430, 335),
    "Auditorium": (600, 75),
    "Computer Lab": (625, 205),
    "Science Lab": (610, 365),
}

START_NODE = "Main Gate"
