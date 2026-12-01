// Task 3 - Security Switches: the program.
//
// Build:  g++ -std=c++11 -Wall -o main.exe main.cpp switches.cpp
// Run:    .\main.exe                      (runs the 4 test cases)
//         .\main.exe inputs\test3.txt     (read n from a file)

#include <fstream>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// functions written in switches.cpp
int turnOffSwitches(int n, vector<int>& moves);
bool canToggle(const string& state, int i);
bool isCorrect(int n, const vector<int>& moves);

// Solves one n and prints the answer. Returns the minimum number of moves.
int Tester(int n) {
    vector<int> moves;
    int minMoves = turnOffSwitches(n, moves);

    cout << "n = " << n << "\n";
    cout << "Minimum moves = " << minMoves << "\n";

    if (minMoves <= 50) {
        cout << "Toggles = [";
        for (int k = 0; k < minMoves; k++) {
            cout << moves[k];
            if (k < minMoves - 1) cout << ", ";
        }
        cout << "]\n\n";

        // show the state after every move
        cout << "Move  Switch  State\n";
        string state(n, '1');
        cout << left << setw(6) << "start" << setw(8) << "-" << state << "\n";
        for (int k = 0; k < minMoves; k++) {
            int s = moves[k];
            state[s - 1] = (state[s - 1] == '1') ? '0' : '1';
            cout << left << setw(6) << k + 1 << setw(8) << s << state << "\n";
        }
    } else {
        cout << "(too many moves to print)\n";
    }

    if (isCorrect(n, moves))
        cout << "\nChecked: every move is allowed and all switches are OFF\n";
    else
        cout << "\nERROR: wrong answer\n";
    return minMoves;
}

int main(int argc, char* argv[]) {
    // ---- read n from a file:  .\main.exe inputs\test3.txt ----
    if (argc == 2) {
        int n;
        ifstream file(argv[1]);
        if (!(file >> n)) {
            cout << "Error: cannot read n from " << argv[1] << "\n";
            return 1;
        }
        if (n < 0 || n > 25) {
            cout << "Error: n must be from 0 to 25\n";
            return 1;
        }
        cout << "Input file: " << argv[1] << "\n";
        Tester(n);
        return 0;
    }

    // ---- no file given: run the 4 test cases ----
    int testN[4]    = {1, 3, 4, 6};     // inputs
    int expected[4] = {1, 5, 10, 42};   // correct minimum moves
    int passed = 0;

    for (int t = 0; t < 4; t++) {
        cout << "==================== Test case " << t + 1 << " ====================\n";
        int result = Tester(testN[t]);
        cout << "Expected minimum moves = " << expected[t] << "  ->  ";
        if (result == expected[t]) {
            cout << "PASS\n\n";
            passed++;
        } else {
            cout << "FAIL\n\n";
        }
    }

    cout << passed << " of 4 test cases passed\n";
    return 0;
}

