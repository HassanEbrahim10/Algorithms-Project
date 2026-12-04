# Task 3 - Security Switches (Decrease and Conquer)

A row of `n` switches starts all ON. The rightmost switch can always be toggled. Any other switch can be toggled only if the switch right after it is ON and every switch after that is OFF. The program turns all switches OFF in the minimum number of moves and prints the order of the switches toggled.

## Files

| File | What it has |
|---|---|
| `switches.cpp` | the solution: `turnOff`, `turnOn` (Decrease and Conquer), `turnOffSwitches`, the rule check `canToggle`, and `isCorrect` |
| `main.cpp` | the program: runs 4 test cases (n = 1, 3, 4, 6), or solves the n stored in a text file, and prints the moves and the state after each move |

There are no `.h` files. `main.cpp` writes the declarations of the functions it uses at the top and is compiled together with `switches.cpp`.

## Build and run

```
g++ -std=c++11 -Wall -o main.exe main.cpp switches.cpp
.\main.exe                 # run the 4 test cases
.\main.exe input.txt       # solve the n written in a text file
```

## Test cases (built into main.cpp)

| Test case | n | Expected minimum moves | Toggles |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 3 | 5 | 3, 1, 3, 2, 3 |
| 3 | 4 | 10 | 3, 4, 1, 4, 3, 4, 2, 4, 3, 4 |
| 4 | 6 | 42 | 5, 6, 3, 6, 5, 6, 4, 6, 5, 6, 1, 6, ... , 5, 6, 4, 6, 5, 6 |

Every run also replays the moves from "all ON" and checks that each move follows the rule and that all switches end OFF.

## Assumptions

1. Switches are numbered 1..n from left to right (switch n is the rightmost).
2. All switches start ON. A state is written like `110` (1 = ON, 0 = OFF).
3. `turnOffSwitches(n, moves)` returns the minimum number of moves and fills `moves` with the switches toggled, in order. This is the task's `(minMoves, toggles)`.
4. n is a whole number from 0 to 25. The number of moves doubles with each extra switch, and n = 25 already needs 22,369,621 moves.

## Idea (Decrease and Conquer)

```
turnOff(i):  turnOff(i+2), toggle i, turnOn(i+2), turnOff(i+1)
turnOn(i):   turnOn(i+1), turnOff(i+2), toggle i, turnOn(i+2)
```
Base cases: if `i > n` do nothing; if `i == n` toggle switch n. The answer is `turnOff(1)`. Each call works on 1 or 2 fewer switches.

## Complexity

- Moves: `M(n) = M(n-1) + 2M(n-2) + 1 = floor(2^(n+1)/3)`.
- Time: `Theta(2^n)`. No algorithm can be faster, because the answer itself has that many moves.
- Space: `O(n)` for the recursion, plus the list of moves.
