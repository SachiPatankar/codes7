#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // ----------------- NORMAL QUICKSORT -----------------
    void quickSort(vector<int>& arr, int low, int high) {
        if (low < high) {
            int pivotIndex = partition(arr, low, high);
            quickSort(arr, low, pivotIndex - 1);
            quickSort(arr, pivotIndex + 1, high);
        }
    }

    int partition(vector<int>& arr, int low, int high) {
        int pivot = arr[high];
        int i = low - 1;

        for (int j = low; j < high; j++) {
            if (arr[j] <= pivot) {
                i++;
                swap(arr[i], arr[j]);
            }
        }

        swap(arr[i + 1], arr[high]);
        return i + 1;
    }

    // ----------------- RANDOMIZED QUICKSORT -----------------
    void randomizedQuickSort(vector<int>& arr, int low, int high) {
        if (low < high) {
            int pivotIndex = randomizedPartition(arr, low, high);
            randomizedQuickSort(arr, low, pivotIndex - 1);
            randomizedQuickSort(arr, pivotIndex + 1, high);
        }
    }

    int randomizedPartition(vector<int>& arr, int low, int high) {
        // Generate random pivot index between low and high
        int randomPivot = low + rand() % (high - low + 1);
        swap(arr[randomPivot], arr[high]); // Move random pivot to end
        return partition(arr, low, high);  // Normal partition now
    }
};

int main() {
    srand(time(0)); // Seed RNG once for randomness

    vector<int> arr1 = {10, 7, 8, 9, 1, 5};
    vector<int> arr2 = arr1; // copy for random variant

    Solution sol;

    cout << "Original Array: ";
    for (int num : arr1) cout << num << " ";
    cout << "\n\n";

    // Standard QuickSort
    sol.quickSort(arr1, 0, arr1.size() - 1);
    cout << "Sorted (Normal QuickSort): ";
    for (int num : arr1) cout << num << " ";
    cout << "\n";

    // Randomized QuickSort
    sol.randomizedQuickSort(arr2, 0, arr2.size() - 1);
    cout << "Sorted (Randomized QuickSort): ";
    for (int num : arr2) cout << num << " ";
    cout << "\n";

    return 0;
}
