// Task 3 - Security Switches  (Decrease and Conquer)
// This file has the solution only. main.cpp and test.cpp use it.
//
// Assumptions:
//   1. Switches are numbered 1..n from left to right (switch n is the rightmost).
//   2. All switches start ON. A state is a string like "110" (1 = ON, 0 = OFF).
//   3. turnOffSwitches(n, moves) returns the minimum number of moves and
//      fills "moves" with the switches toggled, in order.
//   4. n is from 0 to 25 (the number of moves doubles with each extra switch).

#include <string>
#include <vector>
using namespace std;

void turnOn(int i, int n, vector<int>& moves);

// Switches i..n are all ON. Turn them all OFF.
void turnOff(int i, int n, vector<int>& moves) {
    if (i > n) return;              // no switches
    if (i == n) {                   // last switch can always be toggled
        moves.push_back(n);
        return;
    }
    turnOff(i + 2, n, moves);       // 1. turn off i+2..n    -> 1 1 0 0 ... 0
    moves.push_back(i);             // 2. toggle switch i    -> 0 1 0 0 ... 0
    turnOn(i + 2, n, moves);        // 3. turn on i+2..n     -> 0 1 1 1 ... 1
    turnOff(i + 1, n, moves);       // 4. turn off i+1..n    -> 0 0 0 0 ... 0
}

// Switches i..n are all OFF. Turn them all ON (same moves as turnOff, backwards).
void turnOn(int i, int n, vector<int>& moves) {
    if (i > n) return;
    if (i == n) {
        moves.push_back(n);
        return;
    }
    turnOn(i + 1, n, moves);        // 1. turn on i+1..n     -> 0 1 1 ... 1
    turnOff(i + 2, n, moves);       // 2. turn off i+2..n    -> 0 1 0 ... 0
    moves.push_back(i);             // 3. toggle switch i    -> 1 1 0 ... 0
    turnOn(i + 2, n, moves);        // 4. turn on i+2..n     -> 1 1 1 ... 1
}

// The task's function: returns minMoves and fills moves (the toggles).
int turnOffSwitches(int n, vector<int>& moves) {
    moves.clear();
    turnOff(1, n, moves);
    return moves.size();
}

// Can switch i be toggled?  (state[0] is switch 1, state[1] is switch 2, ...)
bool canToggle(const string& state, int i) {
    int n = state.size();
    if (i < 1 || i > n) return false;
    if (i == n) return true;                // last switch: always allowed
    if (state[i] != '1') return false;      // switch i+1 must be ON
    for (int j = i + 1; j < n; j++)         // switches i+2..n must be OFF
        if (state[j] != '0') return false;
    return true;
}

// Starts with all ON, does the moves, and checks every move is allowed
// and all switches end OFF.
bool isCorrect(int n, const vector<int>& moves) {
    string state(n, '1');
    for (int k = 0; k < (int)moves.size(); k++) {
        int s = moves[k];
        if (!canToggle(state, s)) return false;
        state[s - 1] = (state[s - 1] == '1') ? '0' : '1';
    }
    return state == string(n, '0');
}
