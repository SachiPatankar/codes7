#include <iostream>
#include <vector>
using namespace std;

int knapsack(int W, vector<int>& wt, vector<int>& val, int n) {
    vector<vector<int>> dp(n + 1, vector<int>(W + 1, 0));

    for (int i = 1; i <= n; i++) {
        for (int w = 1; w <= W; w++) {
            if (wt[i - 1] <= w) {
                dp[i][w] = max(val[i - 1] + dp[i - 1][w - wt[i - 1]],
                               dp[i - 1][w]);
            } else {
                dp[i][w] = dp[i - 1][w];
            }
        }
    }

    return dp[n][W];
}

int main() {
    int n = 4; // number of items
    int W = 7; // capacity of knapsack
    vector<int> wt = {1, 3, 4, 5};
    vector<int> val = {1, 4, 5, 7};

    cout << "Maximum value in Knapsack = " << knapsack(W, wt, val, n) << endl;
    return 0;
}


#include <iostream>
#include <vector>
using namespace std;

int knapsackUtil(int idx, int W, vector<int>& wt, vector<int>& val, vector<vector<int>>& dp) {
    // Base Case
    if (idx == 0) {
        if (wt[0] <= W)
            return val[0];
        else
            return 0;
    }

    if (dp[idx][W] != -1)
        return dp[idx][W];

    // Exclude current item
    int notTake = knapsackUtil(idx - 1, W, wt, val, dp);

    // Include current item (if possible)
    int take = 0;
    if (wt[idx] <= W)
        take = val[idx] + knapsackUtil(idx - 1, W - wt[idx], wt, val, dp);

    return dp[idx][W] = max(take, notTake);
}

int knapsack(int W, vector<int>& wt, vector<int>& val, int n) {
    vector<vector<int>> dp(n, vector<int>(W + 1, -1));
    return knapsackUtil(n - 1, W, wt, val, dp);
}

int main() {
    int n = 4; // number of items
    int W = 7; // capacity of knapsack
    vector<int> wt = {1, 3, 4, 5};
    vector<int> val = {1, 4, 5, 7};

    cout << "Maximum value in Knapsack = " << knapsack(W, wt, val, n) << endl;
    return 0;
}
