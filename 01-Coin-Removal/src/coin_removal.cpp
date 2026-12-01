#include <iostream>
#include <vector>
using namespace std;

// → Greedy Algorithm:
//     • Look at the available choices.
//     • Select the best choice according to a specific rule.
//     • Perform the operation.
//     • Update the current state.
//     • Repeat until reaching the goal.

// → Coin removal:
// • Remove a coin that is currently H.
// • Flip its remaining original neighbors.

// ALOGRITHM: removeCoins(Coins[0....n-1], n)
// Input : Number of coins n and their initial states
// Output: Whether all coins can be removed and the removal flips

// Vector Operations:
//  • insert(begin(), value): 
//      → Time Complexity = O(n) --------> Shifts existing elements one position to the right.

//  • erase(begin()): 
//      → Time Complexity = O(n) ----------------> Shifts remaining elements one position to the left.

struct Result 
{
    bool possible = false;
    vector<int> flips;
};


Result removeCoins(int n, char coins[]) 
{
    Result result;
    vector<int> Headers;

    // T(n) = n → O(n)
    for (int i = 0; i < n; i++) 
    {
        if (coins[i] == 'H') Headers.push_back(i);
    }

    while (!Headers.empty()) 
    {
        // Select the leftmost H
        int leftmost_index = Headers[0];

        // Remove selected coin
        result.flips.push_back(leftmost_index);
        Headers.erase(Headers.begin());

        coins[leftmost_index] = '0';

        // Flip Right Neighbor
        if (leftmost_index + 1 < n) 
        {
            if (coins[leftmost_index + 1] == 'T') 
            {
                coins[leftmost_index + 1] = 'H';
                Headers.insert(Headers.begin(), leftmost_index + 1);
            }
            else if (coins[leftmost_index + 1] == 'H') 
            {
                coins[leftmost_index + 1] = 'T';
                Headers.erase(Headers.begin());
            }
        }

        // Flip Left Neighbor
        if (leftmost_index - 1 >= 0) 
        {
            if (coins[leftmost_index - 1] == 'T') 
            {
                coins[leftmost_index - 1] = 'H';
                Headers.insert(Headers.begin(), leftmost_index - 1);
            }
        }
    }

    // Check the result
    result.possible = (result.flips.size() == n);
    if (!result.possible) result.flips.clear();
    return result;
}


int main() {

    int n;
    cout << "Enter the number of coins: ";
    cin >> n;

    char* coins = new char[n];

    cout << "Enter the coins (H/T): ";
    for (int i = 0; i < n; i++) { cin >> coins[i]; }

    Result result = removeCoins(n, coins);

    cout << "\nResult: ";
    
    if (result.possible) 
    {
        cout << "Possible\n";
        cout << "Removal sequence: ";
        for (int index : result.flips) { cout << index << " "; }
        cout << '\n';
    }

    else { cout << "Impossible\n"; }
    delete[] coins;

    return 0;
}
