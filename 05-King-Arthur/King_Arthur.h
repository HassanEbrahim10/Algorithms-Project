#pragma once
#include <vector>
using namespace std;

template <int N>
auto& isFriend(bool (&friends)[N][N]) {//2D array of booleans indicating friendship between knights.
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < N; ++j) {
            int distance = i > j ? i - j : j - i;
            // In this example, knights with consecutive numbers are enemies.
            friends[i][j] = distance > 1;
        }
    }
    return friends;
}

struct FailedAttempt {
    int lastKnight;
    vector<bool> isSeated;
};

template <int N>
bool finishSeating(const bool (&friends)[N][N], int n, vector<int>& seating, vector<bool>& isSeated, vector<FailedAttempt>& failedAttempts) {// Returns true if a seating arrangement can be completed, false otherwise.
    int lastKnight = seating.back();
    if (int(seating.size()) == n) {
        return friends[lastKnight][seating.front()];
    }
    for (const FailedAttempt& attempt : failedAttempts) {
        if (attempt.lastKnight == lastKnight && attempt.isSeated == isSeated) {
            return false;
        }
    }
    for (int nextKnight = 0; nextKnight < n; ++nextKnight) {
        if (isSeated[nextKnight] || !friends[lastKnight][nextKnight]) {
            continue;
        }

        seating.push_back(nextKnight);
        isSeated[nextKnight] = true;
        if (finishSeating(friends, n, seating, isSeated, failedAttempts)) {
            return true;
        }
        seating.pop_back();
        isSeated[nextKnight] = false;
    }

    failedAttempts.push_back({lastKnight, isSeated});
    return false;
}

template <int N>
vector<int> seatKnights(int n, const bool (&friends)[N][N], int startingKnight = 0) {// Returns a seating arrangement of knights around a round table, or an empty vector if impossible.
    if (n < 3 || n > N || startingKnight < 0 || startingKnight >= n) {
        return {};
    }
    // Any knight can sit first at a round table.
    vector<int> seating{startingKnight};
    vector<bool> isSeated(n, false);
    isSeated[startingKnight] = true;
    vector<FailedAttempt> failedAttempts;

    if (finishSeating(friends, n, seating, isSeated, failedAttempts)) {
        return seating;
    }
    return {};
}
