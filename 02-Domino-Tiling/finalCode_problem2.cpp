#include <iostream>
using namespace std;
#include <vector>
#include <cmath>
struct Square {
    int row;
    int col;
};
struct Domino
{
    Square s1 ;
    Square s2 ;
};
bool tileDominoes(int n , Square missing1 , Square missing2);
bool solve(vector<vector<int>>& arr, vector<Domino>& dominos);

int main(){
cout<< endl << endl ;
//=================================== input section ===========================
    Square missing1 = {0, 0};
    Square missing2 = {3, 3};
    int n = 4;
    if (!tileDominoes(n, missing1, missing2)){
        cout << "No tiling exists!\n";
    }

cout<< endl << endl ;
    return 0;
}

bool tileDominoes(int n, Square missing1, Square missing2) {

    if ((n <= 0) || (n>8) ||(n<2) || ((n%2) != 0)){
        cout<<"Invalid n" << endl;
        return false;}
        

    if (missing1.row < 0 || missing1.row >= n ||
        missing1.col < 0 || missing1.col >= n ||
        missing2.row < 0 || missing2.row >= n ||
        missing2.col < 0 || missing2.col >= n){
            cout<<"False missing Squares Position" << endl;
            return false;
        }
        

    if (missing1.row == missing2.row &&
        missing1.col == missing2.col){
            cout<<"False missing Squares Position {Both are in the same place}" << endl;
            return false;
        }
        

    vector<vector<int>> arr(n, vector<int>(n, 1));


    // Remove the two missing squares
    arr[missing1.row][missing1.col] = 0;
    arr[missing2.row][missing2.col] = 0;
    vector<Domino> dominos;

    if (!solve(arr, dominos))
        return false;

    // Display the tiling
    cout << "Domino tiling found!\n";

    for (Domino d : dominos) {
        cout << "(" << d.s1.row << "," << d.s1.col << ")"
             << " - "
             << "(" << d.s2.row << "," << d.s2.col << ")\n";
    }

    return true;
}
bool solve(vector<vector<int>>& arr,
           vector<Domino>& dominos) {

    int n = arr.size();

    // Find the first available square
    int r = -1, c = -1;

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (arr[i][j] == 1) {
                r = i;
                c = j;
                break;
            }
        }

        if (r != -1) // once you find the first available square, break the loop
            break;
    }

    // No available squares then tiling is complete
    if (r == -1)
        return true;

//================= now r and c holds position of available square =======================
//================= Try right and down neighbours :
    int dr[] = {0, 1};
    int dc[] = {1, 0};

    for (int k = 0; k < 2; k++) {

        int nr = r + dr[k];
        int nc = c + dc[k];

        if (nr < n && nc < n && arr[nr][nc] == 1) {

            // Place domino
            arr[r][c] = 0;
            arr[nr][nc] = 0;

            dominos.push_back({
                {r, c},
                {nr, nc}
            });

            // Try to tile the remaining board
            if (solve(arr, dominos))
                return true;

            // Backtrack: undo the placement
            dominos.pop_back();

            arr[r][c] = 1;
            arr[nr][nc] = 1;
        }
    }

    return false;
}
