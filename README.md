## Depth-First Search (DFS)
is a fundamental graph traversal algorithm that explores as far down a single branch as possible before backtracking to explore other paths.


1. Core Mechanism (LIFO)

* DFS relies on a Last-In, First-Out (LIFO) structure to remember where to return when it hits a dead end:
* Recursive implementation: Uses the program's Call Stack implicitly.
• Iterative implementation: Uses an explicit Stack data structure (e.g., a Python list with .append() and .pop()).
* Visited tracking: Maintains a visited set or boolean array so the algorithm doesn't get trapped in infinite loops on graphs with cycles.


3. Edge Classification (In Directed Graphs)

* When DFS traverses a graph, it categorizes every edge \((u, v)\) into one of four types:
* Tree Edge: An edge used to discover a brand-new, unvisited vertex \(v\).
* Back Edge: An edge pointing from \(u\) to an ancestor \(v\) currently in the recursion stack. Finding a back edge proves the graph contains a cycle.
* Forward Edge: A non-tree edge pointing from \(u\) to a descendant \(v\) that was already visited.
* Cross Edge: Any other edge connecting two vertices that do not have an ancestor-descendant relationship.

4. Key Applications

* Maze Generation (Randomized DFS): Picking random unvisited neighbors carves out long, winding passages until hitting a dead end, then backtracks to carve branches.
* Cycle Detection: Checking if a path loops back to a node currently on the active recursion stack.
* Topological Sorting: Ordering tasks with dependencies in a Directed Acyclic Graph (DAG) by recording vertices as they finish backtracking.
* Connected Components: Finding isolated clusters or islands of nodes in an undirected graph.
* Pathfinding (Existence, not Shortest): Verifying whether a path exists between two nodes (though BFS is required to guarantee the shortest path in unweighted graphs).

_Randomized DFS is better for mazes primarily because it creates long, winding corridors that are much more fun and challenging to solve, while also being significantly simpler to code._

While Prim’s and Kruskal’s algorithms generate valid spanning trees, they have specific drawbacks for maze design and implementation:

**DFS vs. Prim & Kruskal**

* Randomized DFS (High "River" Factor): Because it pushes as deep as possible before backtracking, it creates long, twisting main passages with few intersections. To a human solver, the maze feels genuinely confusing and requires deep exploration.
* DFS moves strictly from one cell to an adjacent neighbor, making wall-carving and bitmask updates completely local and intuitive.
* Prim & Kruskal (High Branching Factor): Both algorithms expand outward from many points simultaneously. This produces very "bushy" mazes packed with short, 1-to-2-cell dead ends. Because there are no long corridors, the correct path from ENTRY to EXIT tends to cut relatively straight across the grid, making it easy to spot visually.
* Kruskal's jumps randomly all over the grid picking edges from a shuffled global list, which makes visualizing the step-by-step generation look chaotic rather than like a path being carved.

* Implementation & Memory Simplicity

| Feature | Randomized DFS | Randomized Prim's | Randomized Kruskal's |
| :--- | :--- | :--- | :--- |
| **Extra Data Structures** | None (just a simple `list` stack) | Frontier list / set of boundary cells | **Disjoint Set Union (DSU)** + shuffled edge list |
| **Memory Overhead** | Minimal ($O(V)$ stack) | Moderate (stores active frontier walls) | Highest (stores all $2V$ edges + parent/rank arrays) |
| **Code Complexity** | ~20–25 lines | ~35–45 lines | ~50–60 lines |