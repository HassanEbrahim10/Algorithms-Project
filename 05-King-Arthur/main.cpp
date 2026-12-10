#include "King_Arthur.h"
#include <iostream>
int main() {
    const int n = 15;
    bool friends[n][n];
    isFriend(friends);

    const int startingKnight = 7;
    vector<int> seating = seatKnights(n, friends, startingKnight);
    cout<<"Staring knight: "<<startingKnight<<endl;
    for (int knight : seating) {
        cout << knight << ' ';
    }
    cout << endl;
    const int startingKnight_2 = 1;
     vector<int> seating_2 = seatKnights(n, friends, startingKnight_2);
     cout<<"Staring knight: "<<startingKnight_2<<endl;
     for (int knight : seating_2) {
        cout << knight << ' ';
    
}
}
