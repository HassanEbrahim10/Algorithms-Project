# Colored Tromino Tiling

A Python implementation of the **Colored Tromino Tiling** problem using
a **Divide and Conquer** algorithm, with an interactive graphical user
interface (GUI).

The application tiles a square board of size (2\^n `\times 2`{=tex}\^n)
containing one missing cell. It covers every other cell with
non-overlapping L-shaped trominoes and assigns one of three colors so
that edge-adjacent trominoes have different colors.

## Problem Description

Given a (2\^n `\times 2`{=tex}\^n) board ((n \> 1)) with one missing
square:

-   Cover every remaining square.
-   Use L-shaped trominoes, each covering exactly three squares.
-   Do not allow trominoes to overlap.
-   Use only three colors: **Blue, Green, and Yellow**.
-   Ensure that two trominoes sharing an edge do not have the same
    color.
-   Return the positions and colors of the placed trominoes.

The expected number of trominoes for a board of size (N
`\times `{=tex}N) is:

\[ `\frac{N^2 - 1}{3}`{=tex} \]

## Algorithm: Divide and Conquer

The solution uses a recursive Divide and Conquer strategy:

1.  **Divide:** Split the current board into four equal quadrants.
2.  **Identify:** Find the quadrant containing the original missing
    cell.
3.  **Place a central tromino:** Place one L-shaped tromino over one
    central cell in each of the other three quadrants. This creates one
    unavailable cell in every quadrant.
4.  **Recurse:** Solve all four quadrants independently, treating the
    central tromino's occupied cell as the missing cell in the
    corresponding smaller quadrant.
5.  **Base case:** When a quadrant is (2 `\times 2`{=tex}), its one
    missing cell leaves exactly three cells, which form one L-shaped
    tromino.

## Three-Color Strategy

The implementation assigns colors according to the type and location of
each tromino:

  Tromino type                                                      Color rule
  ----------------------------------------------------------------- ------------
  Central trominoes                                                 Blue
  Base-case trominoes in even-indexed (2 `\times 2`{=tex}) blocks   Green
  Base-case trominoes in odd-indexed (2 `\times 2`{=tex}) blocks    Yellow

For a base-case block, the color is determined by:

``` python
(blockRow + blockCol) % 2
```

-   If the result is `0`, the tromino is **Green**.
-   If the result is `1`, the tromino is **Yellow**.

This alternates the colors of neighboring (2 `\times 2`{=tex}) base-case
blocks. Central trominoes are Blue, while base-case trominoes are Green
or Yellow.

## Graphical User Interface

The project includes an interactive GUI built with **CustomTkinter** and
Python's Tkinter Canvas.

### GUI Features

-   Select the exponent `n` to choose the board size.
-   Enter the missing cell's row and column, or click a cell on the
    board to select it.
-   Generate and display the complete tiling.
-   Animate the tromino placements one by one.
-   Pause or resume the animation.
-   Advance one tromino at a time.
-   Reset the board.
-   Adjust the animation speed.
-   Show or hide tromino IDs.

### How to Run the GUI

#### 1. Install Python

Install Python 3 if it is not already installed. Check that Python is
available from your terminal:

``` bash
python --version
```

On some systems, the command may be `python3` instead of `python`.

#### 2. Download or clone the repository

Clone the repository and move into its directory:

``` bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
```

Alternatively, download the repository as a ZIP file and extract it.

#### 3. Install the GUI dependency

Install CustomTkinter:

``` bash
python -m pip install customtkinter
```

The GUI also uses Tkinter, which is included with many Python
installations. On some Linux distributions, Tkinter may need to be
installed separately (for example, the `python3-tk` package on
Debian/Ubuntu).

#### 4. Run the application

From the project directory, run:

``` bash
python gui.py
```

If your system uses `python3`, run:

``` bash
python3 gui.py
```

**Important:** Run the command from the project directory so Python can
locate `tiling.py` and `tromino.py`, which are imported by the GUI.

### Using the GUI

1.  Choose `n` from the dropdown. The GUI offers values from 2 to 6,
    corresponding to board sizes from (4 `\times 4`{=tex}) to (64
    `\times 64`{=tex}).
2.  Set the missing cell's row and column. Coordinates are
    **zero-based**.
3.  Alternatively, click any cell on the board to select it as the
    missing cell.
4.  Click **Generate solution** to display the completed tiling.
5.  Click **Animate recursion** to watch the tromino placements appear
    in sequence.
6.  Use **Pause / resume**, **Next tromino**, and the animation-speed
    slider to control the animation.
7.  Use **Show tile IDs** to display or hide the ID of each placed
    tromino.
8.  Click **Reset board** to return to the initial board state.

## Project Structure

``` text
Colored-Tromino-Tiling/
│
├── gui.py             # CustomTkinter graphical user interface
├── tiling.py          # Board initialization and recursive tiling algorithm
├── tromino.py         # Tromino data model (ID, positions, and color)
├── visualization.py   # Matplotlib board visualization
└── main.py            # Command-line entry point (if included in the repository)
```

### Main Modules

-   **`gui.py`** --- Builds the GUI, handles user input, draws the
    board, and controls the placement animation.
-   **`tiling.py`** --- Implements the recursive Divide and Conquer
    algorithm and the color assignment.
-   **`tromino.py`** --- Defines the `Tromino` class, which stores each
    tile's ID, three cell positions, and color.
-   **`visualization.py`** --- Provides a Matplotlib visualization used
    by the command-line version.
-   **`main.py`** --- Provides an optional command-line way to enter
    board parameters and display the result, if this file is present in
    the repository.

## Complexity Analysis

Let (N = 2\^n) be the board's side length.

The recursive algorithm divides each problem into four subproblems of
half the side length and performs constant additional work to place the
central tromino:

\[ T(N) = 4T(N/2) + `\Theta`{=tex}(1) \]

Therefore:

-   **Time complexity:** (`\Theta`{=tex}(N\^2) = `\Theta`{=tex}(4\^n))
-   **Auxiliary/output space:** (`\Theta`{=tex}(N\^2)), including the
    board and the stored trominoes.

## Example Test Cases

    `n`               Board size   Missing cell (row, column)   Expected trominoes
  ----- ------------------------ ---------------------------- --------------------
      2     (4 `\times 4`{=tex})                     `(0, 0)`                    5
      3     (8 `\times 8`{=tex})                     `(2, 5)`                   21
      4   (16 `\times 16`{=tex})                     `(7, 9)`                   85

## Technologies Used

-   Python 3
-   CustomTkinter
-   Tkinter Canvas
-   Matplotlib (for the optional command-line visualization)

## Notes

-   Row and column coordinates are zero-based.
-   The missing cell must be inside the board.
-   The GUI currently offers `n` values from 2 through 6.
-   The GUI launch command is `python gui.py`.

------------------------------------------------------------------------
