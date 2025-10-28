#include <bits/stdc++.h>
using namespace std;


void printBoard(const vector<int>& solution, int n) {
    cout << "Board Configuration:" << endl;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (solution[i] == j) {
                cout << "Q ";
            } else {
                cout << ". ";
            }
        }
        cout << endl;
    }
    cout << endl;
}

bool isSafe(const vector<int>& solution, int row, int col) {
    for (int i = 0; i < row; i++) {
        if (solution[i] == col || 
            solution[i] - i == col - row || 
            solution[i] + i == col + row) {
            return false;
        }
    }
    return true;
}

bool solveNQueensBacktracking(vector<int>& solution, int row, int n, long long& count) {
    if (row == n) {
        return true;
    }
    
    for (int col = 0; col < n; col++) {
        count++;
        if (isSafe(solution, row, col)) {
            solution[row] = col;
            if (solveNQueensBacktracking(solution, row + 1, n, count)) {
                return true;
            }
            solution[row] = -1;
        }
    }
    return false;
}

// Branch and Bound approach
// bool solveNQueensBranchAndBound(vector<int>& solution, int row, int n, long long& count) {
//     if (row == n) {
//         return true;
//     }

//     priority_queue<pair<int, int>> pq;

//     for (int col = 0; col < n; col++) {
//         if (isSafe(solution, row, col)) {
//             solution[row] = col;
//             int blockedColumns = 0;
            
//             if (row < n - 1) {
//                 for (int nextCol = 0; nextCol < n; nextCol++) {
//                     if (!isSafe(solution, row + 1, nextCol)) {
//                         blockedColumns++;
//                     }
//                 }
//             }
            
//             pq.push({blockedColumns, col});
//             solution[row] = -1;
//         }
//     }

  
//     while (!pq.empty()) {
//         int blockedColumns = pq.top().first;
//         int col = pq.top().second;
//         pq.pop();

//         count++; 
//         solution[row] = col;
//         if (solveNQueensBranchAndBound(solution, row + 1, n, count)) {
//             return true;
//         }
//         solution[row] = -1;
//     }

//     return false;
// }

// Find all solutions using backtracking
void findAllSolutions(vector<int>& solution, int row, int n, vector<vector<int>>& allSolutions) {
    if (row == n) {
        allSolutions.push_back(solution);
        return;
    }
    
    for (int col = 0; col < n; col++) {
        if (isSafe(solution, row, col)) {
            solution[row] = col;
            findAllSolutions(solution, row + 1, n, allSolutions);
            solution[row] = -1;
        }
    }
}

int main() {
    int n;
    cout << "Enter the number of queens (n): ";
    cin >> n;
    
    if (n <= 0) {
        cout << "Invalid input. Please enter a positive integer." << endl;
        return 1;
    }
    
    // Initialize solutions with -1
    vector<int> solutionBacktracking(n, -1);
    // vector<int> solutionBranchAndBound(n, -1);
    
    // Counters for comparison
    // long long backtrackingAttempts = 0;
    // long long branchAndBoundAttempts = 0;
    
    // // Solve using backtracking
    // auto startBacktracking = high_resolution_clock::now();
    // bool backtrackingSuccess = solveNQueensBacktracking(solutionBacktracking, 0, n, backtrackingAttempts);
    // auto endBacktracking = high_resolution_clock::now();
    // auto backtrackingTime = duration_cast<microseconds>(endBacktracking - startBacktracking);
    
    // // Solve using branch and bound
    // auto startBranchAndBound = high_resolution_clock::now();
    // bool branchAndBoundSuccess = solveNQueensBranchAndBound(solutionBranchAndBound, 0, n, branchAndBoundAttempts);
    // auto endBranchAndBound = high_resolution_clock::now();
    // auto branchAndBoundTime = duration_cast<microseconds>(endBranchAndBound - startBranchAndBound);
    
    // Print results
    cout << "==============================================" << endl;
    cout << "N-Queens Problem (n = " << n << ")" << endl;
    cout << "==============================================" << endl;
    
    // cout << "Backtracking approach:" << endl;
    // cout << "Time taken: " << backtrackingTime.count() << " microseconds" << endl;
    // cout << "Attempts: " << backtrackingAttempts << endl;
    if (backtrackingSuccess) {
        printBoard(solutionBacktracking, n);
    } else {
        cout << "No solution found using backtracking." << endl;
    }
    
    // cout << "Branch and Bound approach:" << endl;
    // cout << "Time taken: " << branchAndBoundTime.count() << " microseconds" << endl;
    // cout << "Attempts: " << branchAndBoundAttempts << endl;
    // if (branchAndBoundSuccess) {
    //     printBoard(solutionBranchAndBound, n);
    // } else {
    //     cout << "No solution found using branch and bound." << endl;
    // }
    
    // Find all solutions for small n
    if (n <= 10) {
        vector<vector<int>> allSolutions;
        vector<int> temp(n, -1);
        findAllSolutions(temp, 0, n, allSolutions);
        
        cout << "Total number of solutions: " << allSolutions.size() << endl;
        
        // Print all solutions if n is small
        if (n <= 8 && !allSolutions.empty()) {
            char choice;
            cout << "Do you want to see all solutions? (y/n): ";
            cin >> choice;
            
            if (choice == 'y' || choice == 'Y') {
                cout << "All Solutions:" << endl;
                for (size_t i = 0; i < allSolutions.size(); i++) {
                    cout << "Solution " << (i + 1) << ":" << endl;
                    printBoard(allSolutions[i], n);
                }
            }
        }
    }
    
    return 0;
}