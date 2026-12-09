# Point Coloring - Task 4 - Iterative Improvement

Color `n` distinct points on the plane **black** or **white** so that on every horizontal line and every vertical line that contains points, the number of black points and the number of white points are **equal or differ by exactly one**.

The solver uses the **Iterative Improvement** technique and always produces a valid coloring. A desktop GUI is included for experimenting with it.

---

## Contents

1. [Problem](#problem)
2. [Project structure](#project-structure)
3. [Getting started](#getting-started)
4. [API](#api)
5. [Algorithm](#algorithm)
6. [Complexity analysis](#complexity-analysis)
7. [Architectural analysis](#architectural-analysis)

---

## Problem

**Input:** `n` and a list of `n` distinct points `(x, y)`.
**Output:** a list of `n` characters, `'B'` or `'W'`, where entry `i` is the color of point `i`.
**Constraint:** for every distinct `x` (vertical line) and every distinct `y` (horizontal line), `| #black - #white | <= 1`.

Example:

```
points = [(0,0), (1,0), (3,0), (5,0), (0,1), (2,1), (3,1), (6,1)]
result = ['B', 'W', 'W', 'B', 'W', 'W', 'B', 'B']
```

Row `y=0` has 2 black / 2 white, row `y=1` has 2 black / 2 white, and each column has one black and one white point or a single point.

---

## Project structure

```
.
├── main.py                 # Entry point: opens the GUI
├── point_coloring.py       # Solver (pure logic, no GUI dependency) + self tests
├── point_coloring_gui.py   # tkinter GUI (presentation layer)
└── README.md
```

---

## Getting started

**Requirements:** Python 3.8+. The solver uses only the standard library. The GUI uses `tkinter`, which ships with most Python installers (on some Linux distributions install it with the package `python3-tk`).

```bash
python main.py                 # open the GUI
python point_coloring.py       # run the solver's self tests (3000 random cases)
```

### Using the GUI

| Action | Result |
| --- | --- |
| Click a grid intersection | Add or remove a point |
| **Random** | Fill the grid with random points |
| **Solve** | Run `colorPoints` and draw the result |
| **Clear colors / Clear all** | Reset colors or remove everything |

Filled circles are black points, outlined circles are white points. After solving, each row and column shows a badge with *black minus white*: green when the line is balanced (`|diff| <= 1`), red otherwise.

---

## API

```python
from point_coloring import colorPoints

colors = colorPoints(n, points)   # n: int, points: list of (x, y)  ->  list of 'B' / 'W'
```

- Points are expected to be distinct. Coordinates only need to be hashable and comparable by equality (integers are typical).
- The input list is not modified.
- `n == 0` returns an empty list.

---

## Algorithm

### Graph model

Every distinct `x` value is a vertex, and every distinct `y` value is a vertex. Each point `(x, y)` is an **edge** joining its x-vertex and its y-vertex. The graph is bipartite, and coloring a point means coloring an edge.

Give black the value `+1` and white the value `-1`. For a vertex `v`:

```
d(v) = (#black edges at v) - (#white edges at v)
```

A coloring is valid exactly when `|d(v)| <= 1` for every vertex.

### Iterative improvement

| Element | Definition in this solver |
| --- | --- |
| Initial solution | All points black (feasible as an input to the search, but very unbalanced) |
| Measure of quality | Potential `PHI = sum over v of |d(v)|` (a non-negative integer, lower is better) |
| Improvement step | Flip the colors of an **alternating trail** that starts at an unbalanced vertex |
| Termination | No vertex has `|d(v)| >= 2`, so `PHI` cannot be reduced further and the coloring is valid |

**One improvement step:**

1. Pick a vertex `u` with `|d(u)| >= 2`. Let `s` be its majority color.
2. Leave `u` along an unused edge of color `s`, flip that edge, and move to its other endpoint `v`.
3. At each new vertex, take an unused edge whose color is the **opposite** of the edge just used (colors alternate along the trail), flip it, and move on.
4. After every flip, recompute the change in `PHI` over the touched vertices. As soon as it is **negative**, stop.

Why alternating works: flipping one black and one white edge at the same vertex changes nothing there (`+1 -1` becomes `-1 +1`). So only the **two ends** of the trail change, and every inner vertex keeps its balance.

```
 u (d=+3)           inner vertices: unchanged            v
  o ---black--->  o ---white--->  o ---black---> ... ---> o
  flip: black->white, white->black, black->white ...
  u loses 2 on its black side, v changes by +/-2, PHI drops by >= 2
```

---

## Complexity analysis

Let `n` be the number of points, `V <= 2n` the number of distinct `x` and `y` values, and `L <= n` the number of edges in one trail.

### Time

| Phase | Cost | Notes |
| --- | --- | --- |
| Build graph (`adj`, `ends`) | `O(n)` | One pass over the points |
| Initial `d(v)` values | `O(n)` | Sum of all vertex degrees is `2n` |
| Number of improvement steps | `O(n)` | `PHI` starts at `2n` and drops by at least 2 each step |
| One step, as implemented | `O(L * D + L^2)` | `D` = max degree. Each hop scans an adjacency list (`O(D)`), and `phi_change` re-sums over touched vertices (`O(L)`) |
| Outer passes over vertices | `O(V)` per pass, about 2 passes | A confirming pass finds nothing more to do |

**Bounds**

- **Best / typical case:** trails are short, so the running time is close to **linear, `O(n)`** in practice.
- **Worst case, as implemented:** `O(n)` steps times `O(n^2)` per step gives an upper bound of **`O(n^3)`**. This is a loose bound that comes from re-summing `PHI` and rescanning adjacency lists at every hop.
- **With the optimizations listed below** (incremental `PHI` and a per-vertex scan pointer) each hop becomes `O(1)` amortized, a step costs `O(L)`, and the total drops to **`O(n^2)`**.

Random inputs behave almost linearly. Completely dense grids are the slow case, because every line starts with a large imbalance and trails get long. This matches the analysis above: the typical case is near-linear and the dense worst case is much worse than quadratic until the optimizations are applied.

### Space

| Structure | Size |
| --- | --- |
| `adj` (vertex to edge ids) | `O(n)` (2n entries in total) |
| `ends` (edge to its two vertices) | `O(n)` |
| `color` | `O(n)` |
| `d` (balance per vertex) | `O(V) = O(n)` |
| `used`, `touched` (per trail) | `O(L) = O(n)` |
| Output list | `O(n)` |

**Total space: `O(n)`**, with no recursion and no extra copies of the input beyond a tuple conversion.

---

## Architectural analysis

### Layered view

```
   ┌────────────────────────────────────────────────┐
   │ main.py              entry point               │
   └───────────────┬────────────────────────────────┘
                   │ creates
   ┌───────────────▼────────────────────────────────┐
   │ point_coloring_gui.py     presentation layer   │
   │   App (tkinter)                                │
   │   - grid geometry, hit testing, drawing        │
   │   - owns UI state: points, colors, hover       │
   └───────────────┬────────────────────────────────┘
                   │ calls  colorPoints(n, points)
   ┌───────────────▼────────────────────────────────┐
   │ point_coloring.py         domain / algorithm   │
   │   colorPoints  -> graph model + local search   │
   │   (pure function, standard library only)       │
   └────────────────────────────────────────────────┘
```

Dependencies point **one way only**: `main` to GUI to solver. The solver knows nothing about the GUI, so it can be imported, tested and reused on its own.

### Components

| Component | Responsibility | Depends on |
| --- | --- | --- |
| `main.py` | Starts the application | GUI |
| `App` in `point_coloring_gui.py` | Input handling (clicks, sliders), geometry, rendering, status display | solver, tkinter |
| `colorPoints` | Builds the graph and runs iterative improvement | standard library |
| Inner helpers `other`, `flip`, `phi_change` | Small, local operations on the shared solver state | closure over `ends`, `color`, `d` |
| `_valid` and the `__main__` block | Independent checker and randomized tests | solver |

### Data flow

1. The user places or generates points in the GUI. The points are stored as a set of grid cells.
2. **Solve** sorts the points (so results are deterministic) and calls `colorPoints`.
3. The solver converts points to a graph, improves the coloring and returns `'B'/'W'` per point.
4. The GUI zips the result back onto the points, redraws the circles and recomputes the row and column badges **independently** from the colors. The badges therefore act as a visual check on the solver, not a copy of its internal state.

---

