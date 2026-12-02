import tkinter as tk
from tkinter import ttk, messagebox

from graph_data import GRAPH, POSITIONS, START_NODE
from bfs import bfs_traversal, reconstruct_path
from dfs import dfs_traversal
from comparison import compare_algorithms
from visualizer import draw_graph, BG

APP_BG = "#F4F7FB"
NAVY = "#183153"
GREEN = "#25865A"
BLUE = "#3478C8"
ORANGE = "#E58A36"


class CampusNavigationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Campus Navigation System | BFS vs DFS")
        self.root.geometry("1180x790")
        self.root.minsize(1000, 700)
        self.root.configure(bg=APP_BG)

        self.destination = tk.StringVar(value="Computer Lab")
        self.speed = tk.IntVar(value=650)
        self.status = tk.StringVar(value="Select an approach and press Run.")
        self.animation_job = None
        self.animation_data = []
        self.animation_index = 0
        self.active_page = None

        self._style()
        self._build_header()
        self._build_tabs()
        self._build_footer()
        self.show_initial_graphs()

    def _style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TNotebook", background=APP_BG, borderwidth=0)
        style.configure(
            "TNotebook.Tab", padding=(18, 10),
            font=("Arial", 10, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#FFFFFF")],
            foreground=[("selected", NAVY)]
        )
        style.configure("TCombobox", padding=5)

    def _build_header(self):
        header = tk.Frame(self.root, bg=NAVY, padx=24, pady=18)
        header.pack(fill="x")

        title = tk.Label(
            header, text="CAMPUS NAVIGATION SYSTEM",
            bg=NAVY, fg="white", font=("Arial", 20, "bold")
        )
        title.pack(anchor="w")
        tk.Label(
            header,
            text="BFS vs DFS  |  Graph Traversal  |  Shortest Path Finder",
            bg=NAVY, fg="#D7E4F4", font=("Arial", 10)
        ).pack(anchor="w", pady=(5, 0))

    def _build_tabs(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=18, pady=14)

        self.bfs_tab = tk.Frame(self.notebook, bg=APP_BG)
        self.dfs_tab = tk.Frame(self.notebook, bg=APP_BG)
        self.compare_tab = tk.Frame(self.notebook, bg=APP_BG)

        self.notebook.add(self.bfs_tab, text="  Approach 1: BFS  ")
        self.notebook.add(self.dfs_tab, text="  Approach 2: DFS  ")
        self.notebook.add(self.compare_tab, text="  Approach 3: Comparison  ")

        self._build_algorithm_page(self.bfs_tab, "BFS", GREEN)
        self._build_algorithm_page(self.dfs_tab, "DFS", BLUE)
        self._build_comparison_page()

    def _build_algorithm_page(self, parent, algorithm, accent):
        outer = tk.Frame(parent, bg=APP_BG, padx=12, pady=12)
        outer.pack(fill="both", expand=True)

        heading = "Breadth First Search (BFS)" if algorithm == "BFS" else "Depth First Search (DFS)"
        tk.Label(
            outer, text=heading, bg=APP_BG, fg=NAVY,
            font=("Arial", 16, "bold")
        ).pack(anchor="w")
        description = (
            "Explores the campus graph level by level using a Queue (FIFO)."
            if algorithm == "BFS" else
            "Explores one branch deeply before backtracking, using a Stack (LIFO)."
        )
        tk.Label(
            outer, text=description, bg=APP_BG, fg="#536277",
            font=("Arial", 10)
        ).pack(anchor="w", pady=(3, 10))

        controls = tk.Frame(outer, bg="white", padx=12, pady=10)
        controls.pack(fill="x", pady=(0, 10))

        tk.Label(controls, text="Start: Main Gate", bg="white",
                 fg=NAVY, font=("Arial", 10, "bold")).pack(side="left", padx=6)

        tk.Label(controls, text="Destination:", bg="white").pack(side="left", padx=(18, 5))
        destination_box = ttk.Combobox(
            controls, textvariable=self.destination,
            values=list(GRAPH.keys()), state="readonly", width=18
        )
        destination_box.pack(side="left", padx=5)

        run_button = tk.Button(
            controls, text=f"▶  Run {algorithm}",
            bg=accent, fg="white", activebackground=accent,
            activeforeground="white", relief="flat",
            font=("Arial", 10, "bold"), padx=14, pady=7,
            command=lambda a=algorithm: self.start_animation(a)
        )
        run_button.pack(side="left", padx=(12, 5))

        reset_button = tk.Button(
            controls, text="↻ Reset", bg="#E7EDF5", fg=NAVY,
            relief="flat", padx=12, pady=7,
            command=lambda a=algorithm: self.reset_page(a)
        )
        reset_button.pack(side="left", padx=5)

        tk.Label(controls, text="Speed (ms):", bg="white").pack(side="left", padx=(18, 4))
        tk.Scale(
            controls, from_=150, to=1500, orient="horizontal",
            variable=self.speed, showvalue=True, length=125,
            bg="white", highlightthickness=0
        ).pack(side="left")

        body = tk.Frame(outer, bg=APP_BG)
        body.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            body, width=760, height=470, bg=BG,
            highlightthickness=1, highlightbackground="#D8E0EA"
        )
        canvas.pack(side="left", fill="both", expand=True)

        side = tk.Frame(body, bg="white", width=245, padx=14, pady=14)
        side.pack(side="right", fill="y", padx=(12, 0))
        side.pack_propagate(False)

        tk.Label(side, text="LIVE RESULTS", bg="white", fg=NAVY,
                 font=("Arial", 12, "bold")).pack(anchor="w")
        order_var = tk.StringVar(value="Not started")
        time_var = tk.StringVar(value="—")
        path_var = tk.StringVar(value="—")
        distance_var = tk.StringVar(value="—")
        status_var = tk.StringVar(value="Ready")

        self.page_data[algorithm] = {
            "canvas": canvas, "order": order_var, "time": time_var,
            "path": path_var, "distance": distance_var, "status": status_var
        }

        self._result_label(side, "Traversal order", order_var)
        self._result_label(side, "Execution time", time_var)
        self._result_label(side, "Shortest path (BFS)", path_var)
        self._result_label(side, "Number of edges", distance_var)
        self._result_label(side, "Status", status_var)

        tk.Label(
            side, text="Legend", bg="white", fg=NAVY,
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(16, 7))
        self._legend(side, GREEN, "Visited location")
        self._legend(side, "#FFC857", "Current location")
        self._legend(side, ORANGE, "Shortest path")
        self._legend(side, BLUE, "Start location")

    def _result_label(self, parent, title, variable):
        tk.Label(
            parent, text=title, bg="white", fg="#68778B",
            font=("Arial", 9, "bold")
        ).pack(anchor="w", pady=(12, 2))
        tk.Label(
            parent, textvariable=variable, bg="white", fg=NAVY,
            font=("Arial", 9), wraplength=210, justify="left"
        ).pack(anchor="w")

    def _legend(self, parent, color, text):
        row = tk.Frame(parent, bg="white")
        row.pack(anchor="w", pady=3)
        tk.Label(row, text="  ", bg=color, relief="solid",
                 borderwidth=1).pack(side="left", padx=(0, 7))
        tk.Label(row, text=text, bg="white", fg="#536277",
                 font=("Arial", 9)).pack(side="left")

    def _build_comparison_page(self):
        outer = tk.Frame(self.compare_tab, bg=APP_BG, padx=16, pady=14)
        outer.pack(fill="both", expand=True)

        tk.Label(
            outer, text="BFS vs DFS Performance Analysis",
            bg=APP_BG, fg=NAVY, font=("Arial", 17, "bold")
        ).pack(anchor="w")
        tk.Label(
            outer,
            text="Run both algorithms on the same graph and compare their results.",
            bg=APP_BG, fg="#536277", font=("Arial", 10)
        ).pack(anchor="w", pady=(3, 12))

        controls = tk.Frame(outer, bg="white", padx=12, pady=10)
        controls.pack(fill="x")
        tk.Label(controls, text="Start: Main Gate", bg="white",
                 font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Label(controls, text="Destination:", bg="white").pack(side="left", padx=(18, 5))
        ttk.Combobox(
            controls, textvariable=self.destination,
            values=list(GRAPH.keys()), state="readonly", width=18
        ).pack(side="left")
        tk.Button(
            controls, text="▶ Compare Algorithms",
            bg=ORANGE, fg="white", relief="flat",
            font=("Arial", 10, "bold"), padx=14, pady=7,
            command=self.run_comparison
        ).pack(side="left", padx=15)

        cards = tk.Frame(outer, bg=APP_BG)
        cards.pack(fill="x", pady=14)
        self.bfs_metric = self._metric_card(cards, "BFS EXECUTION TIME", GREEN)
        self.dfs_metric = self._metric_card(cards, "DFS EXECUTION TIME", BLUE)
        self.edge_metric = self._metric_card(cards, "SHORTEST PATH EDGES", ORANGE)

        results = tk.Frame(outer, bg="white", padx=14, pady=12)
        results.pack(fill="both", expand=True)
        tk.Label(results, text="Comparison Results", bg="white", fg=NAVY,
                 font=("Arial", 12, "bold")).pack(anchor="w")

        # Side-by-side comparison table
        table_frame = tk.Frame(results, bg="white")
        table_frame.pack(fill="both", expand=True, pady=(10, 0))

        columns = ("criterion", "bfs", "dfs")
        self.comparison_table = ttk.Treeview(
            table_frame, columns=columns, show="headings", height=9
        )
        self.comparison_table.heading("criterion", text="Comparison Criteria")
        self.comparison_table.heading("bfs", text="Breadth First Search (BFS)")
        self.comparison_table.heading("dfs", text="Depth First Search (DFS)")
        self.comparison_table.column("criterion", width=175, anchor="w")
        self.comparison_table.column("bfs", width=390, anchor="w")
        self.comparison_table.column("dfs", width=390, anchor="w")

        table_scroll = ttk.Scrollbar(
            table_frame, orient="vertical",
            command=self.comparison_table.yview
        )
        self.comparison_table.configure(yscrollcommand=table_scroll.set)
        self.comparison_table.pack(side="left", fill="both", expand=True)
        table_scroll.pack(side="right", fill="y")

        initial_rows = [
            ("Traversal strategy", "Level by level", "Depth first"),
            ("Data structure", "Queue (FIFO)", "Stack (LIFO)"),
            ("Traversal order", "Run comparison to calculate", "Run comparison to calculate"),
            ("Execution time", "Not measured yet", "Not measured yet"),
            ("Shortest path", "Guaranteed for unweighted graph", "Not guaranteed"),
            ("Time complexity", "O(V + E)", "O(V + E)"),
            ("Space complexity", "O(V)", "O(V)"),
        ]
        for row in initial_rows:
            self.comparison_table.insert("", "end", values=row)

        self.recommendation_label = tk.Label(
            results,
            text="Recommendation: BFS finds the minimum number of edges in an unweighted graph.",
            bg="#EAF5EE", fg="#1F7048", anchor="w",
            font=("Arial", 10, "bold"), padx=10, pady=9
        )
        self.recommendation_label.pack(fill="x", pady=(10, 0))

    def _metric_card(self, parent, title, color):
        card = tk.Frame(parent, bg="white", padx=15, pady=12,
                        highlightthickness=1, highlightbackground="#DDE4ED")
        card.pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Label(card, text=title, bg="white", fg="#68778B",
                 font=("Arial", 8, "bold")).pack(anchor="w")
        value = tk.StringVar(value="—")
        tk.Label(card, textvariable=value, bg="white", fg=color,
                 font=("Arial", 17, "bold")).pack(anchor="w", pady=(5, 0))
        return value

    def _build_footer(self):
        footer = tk.Frame(self.root, bg="#E7EDF5", padx=18, pady=8)
        footer.pack(fill="x")
        tk.Label(
            footer, textvariable=self.status, bg="#E7EDF5",
            fg="#40516A", font=("Arial", 9)
        ).pack(side="left")
        tk.Label(
            footer, text="BFS: O(V + E)   |   DFS: O(V + E)",
            bg="#E7EDF5", fg="#40516A", font=("Arial", 9, "bold")
        ).pack(side="right")

    def show_initial_graphs(self):
        for algorithm in ("BFS", "DFS"):
            data = self.page_data[algorithm]
            draw_graph(data["canvas"], GRAPH, start=START_NODE,
                       destination=self.destination.get())

    @property
    def page_data(self):
        if not hasattr(self, "_page_data"):
            self._page_data = {}
        return self._page_data

    def start_animation(self, algorithm):
        self.cancel_animation()
        target = self.destination.get()
        if target == START_NODE:
            messagebox.showinfo("Campus Navigation", "Start and destination are the same.")
            return

        if algorithm == "BFS":
            (order, parent, distance), elapsed = self._timed_bfs(target)
            path = reconstruct_path(parent, target)
        else:
            (order, parent), elapsed = self._timed_dfs(target)
            # DFS path is not guaranteed to be shortest. Show the BFS shortest route separately.
            _, bfs_parent, _ = bfs_traversal(GRAPH, START_NODE, target)
            path = reconstruct_path(bfs_parent, target)

        data = self.page_data[algorithm]
        data["time"].set(f"{elapsed:.8f} seconds")
        data["path"].set(" → ".join(path) if path else "No route found")
        data["distance"].set(str(len(path) - 1) if path else "—")
        data["status"].set("Animating...")
        data["order"].set("Waiting...")
        self.animation_data = order
        self.animation_index = 0
        self.active_page = algorithm
        self._animate_next(algorithm, order, path, target)

    def _timed_bfs(self, target):
        from timer import measure_execution
        return measure_execution(bfs_traversal, GRAPH, START_NODE, target)

    def _timed_dfs(self, target):
        from timer import measure_execution
        return measure_execution(dfs_traversal, GRAPH, START_NODE, target)

    def _animate_next(self, algorithm, order, path, target):
        if self.animation_index >= len(order):
            data = self.page_data[algorithm]
            data["status"].set("Completed")
            data["order"].set(" → ".join(order))
            draw_graph(data["canvas"], GRAPH, visited=order, path=path,
                       start=START_NODE, destination=target)
            self.status.set(f"{algorithm} traversal completed.")
            self.animation_job = None
            return

        node = order[self.animation_index]
        visited = order[:self.animation_index + 1]
        data = self.page_data[algorithm]
        data["order"].set(" → ".join(visited))
        draw_graph(data["canvas"], GRAPH, visited=visited, current=node,
                   start=START_NODE, destination=target)
        self.status.set(f"{algorithm} visiting: {node}")
        self.animation_index += 1
        self.animation_job = self.root.after(
            self.speed.get(),
            lambda: self._animate_next(algorithm, order, path, target)
        )

    def cancel_animation(self):
        if self.animation_job is not None:
            self.root.after_cancel(self.animation_job)
            self.animation_job = None

    def reset_page(self, algorithm):
        self.cancel_animation()
        data = self.page_data[algorithm]
        data["order"].set("Not started")
        data["time"].set("—")
        data["path"].set("—")
        data["distance"].set("—")
        data["status"].set("Ready")
        draw_graph(data["canvas"], GRAPH, start=START_NODE,
                   destination=self.destination.get())
        self.status.set(f"{algorithm} visualization reset.")

    def run_comparison(self):
        self.cancel_animation()
        target = self.destination.get()
        if target == START_NODE:
            messagebox.showinfo("Campus Navigation", "Choose a destination other than Main Gate.")
            return

        result = compare_algorithms(GRAPH, START_NODE, target)
        self.bfs_metric.set(f'{result["bfs_time"]:.8f} s')
        self.dfs_metric.set(f'{result["dfs_time"]:.8f} s')
        self.edge_metric.set(str(result["edges"]))

        # Refresh the table with measured traversal orders and execution times.
        updated_rows = [
            ("Traversal strategy", "Level by level", "Depth first"),
            ("Data structure", "Queue (FIFO)", "Stack (LIFO)"),
            ("Traversal order", " → ".join(result["bfs_order"]),
             " → ".join(result["dfs_order"])),
            ("Execution time", f'{result["bfs_time"]:.8f} seconds',
             f'{result["dfs_time"]:.8f} seconds'),
            ("Shortest path", " → ".join(result["path"]), "Not guaranteed"),
            ("Time complexity", "O(V + E)", "O(V + E)"),
            ("Space complexity", "O(V)", "O(V)"),
        ]

        for item in self.comparison_table.get_children():
            self.comparison_table.delete(item)

        for row in updated_rows:
            self.comparison_table.insert("", "end", values=row)

        self.recommendation_label.configure(
            text=(
                f"Destination: {target}   |   "
                f"Shortest route: {' → '.join(result['path'])}   |   "
                f"Minimum edges: {result['edges']}   |   "
                "Recommended algorithm: BFS"
            )
        )
        self.status.set("BFS and DFS comparison completed.")


if __name__ == "__main__":
    root = tk.Tk()
    app = CampusNavigationApp(root)
    root.mainloop()
