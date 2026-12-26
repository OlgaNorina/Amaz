## How to run
### Virtual enviroment
~~~
python3 -m venv venv
~~~
~~~
source venv/bin/activate
~~~
~~~
make install
~~~

### Maze generation
~~~
make run
~~~
~~~
make lint
~~~
~~~
make lint-strict
~~~
~~~
make debug
~~~
* "n" - next,
* "s" - step,
* "c" - continue,
* "b" - break,
* "q" - quit
~~~
make clean
~~~

### Tests
~~~
pytest -v
~~~
---

### Cell Wall Bitmask Combinations

All 16 possible wall combinations for a single cell match the numbers from **0 to 15** (or **0 to F** in hexadecimal, which is commonly used when saving the maze to a file).

Each direction is assigned a power of two ($2^0, 2^1, 2^2, 2^3$), which looks like `0001`, `0010`, `0100`, and `1000` in binary.


In binary, the bits are read from right to left: **North (1) | East (2) | South (4) | West (8)**.

| Dec | Hex | Binary (`W S E N`) | Closed Walls | Open Passages |
| :---: | :---: | :---: | :--- | :--- |
| **0** | `0` | `0000` | None (4-way intersection) | North, East, South, West |
| **1** | `1` | `0001` | North (`1`) | East, South, West |
| **2** | `2` | `0010` | East (`2`) | North, South, West |
| **3** | `3` | `0011` | North + East (`1 + 2`) | South, West (Corner `┐`) |
| **4** | `4` | `0100` | South (`4`) | North, East, West |
| **5** | `5` | `0101` | North + South (`1 + 4`) | East, West (Corridor `═`) |
| **6** | `6` | `0110` | East + South (`2 + 4`) | North, West (Corner `┘`) |
| **7** | `7` | `0111` | North + East + South (`1 + 2 + 4`) | West (Dead end `┤`) |
| **8** | `8` | `1000` | West (`8`) | North, East, South |
| **9** | `9` | `1001` | North + West (`1 + 8`) | East, South (Corner `┌`) |
| **10** | `A` | `1010` | East + West (`2 + 8`) | North, South (Corridor `║`) |
| **11** | `B` | `1011` | North + East + West (`1 + 2 + 8`) | South (Dead end `┬`) |
| **12** | `C` | `1100` | South + West (`4 + 8`) | North, East (Corner `└`) |
| **13** | `D` | `1101` | North + South + West (`1 + 4 + 8`) | East (Dead end `├`) |
| **14** | `E` | `1110` | East + South + West (`2 + 4 + 8`) | North (Dead end `┴`) |
| **15** | `F` | `1111` | All walls (`1 + 2 + 4 + 8`) | None (`42` pattern block) |


## Depth-First Search (DFS)
is a fundamental graph traversal algorithm that explores as far down a single branch as possible before backtracking to explore other paths.

<details>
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

</details>

### How the DFS Maze Generation Algorithm Works

#### 1. Grid Setup
1. **Grid Setup**
* **Wall Grid:** Create a 2D array `grid` of size `width × height`, filled with `15` (`1111` in binary — all walls closed).
* **Visited Tracker:** Create an empty `visited` set (`set[tuple[int, int]]`) to store the `(x, y)` coordinates of explored cells.
* **Lock the "42" Pattern:** Store the center coordinates forming the digits `"4"` and `"2"` in a `pattern_cells` set in advance. The algorithm skips these coordinates and never breaks their walls (`15`).


#### 2. Moving Forward (Carving Passages)
Start at `(start_x, start_y)`, mark it as visited, and repeat the following steps:
* Copy the `DIRECTIONS` list and shuffle it randomly (`random.shuffle`).
* Check all 4 neighboring cells `(nx, ny) = (x + dx, y + dy)` one by one.
* If a neighbor is **inside the grid** and **unvisited** (`not visited[ny][nx]`):
  * Remove the wall in the current cell (`grid[y][x] &= ~wall`).
  * Remove the opposite wall in the neighbor cell (`grid[ny][nx] &= ~opp_wall`).
  * Move to this neighbor and repeat the process.

#### 3. Backtracking (Handling Dead Ends)
* If all neighbors of the current cell are already visited (or blocked by grid borders / the "42" pattern), the algorithm hits a dead end.
* Step back to the previous cell (using the call stack or an explicit `stack` list).
* Check if that previous cell has any remaining unvisited neighbors. If it does, start carving a new path in a different direction.

#### 4. Completion
* Repeat until the algorithm backtracks all the way to the starting cell and confirms no unvisited neighbors remain.
* At this point, all available cells are connected into a single maze network with no isolated areas.
