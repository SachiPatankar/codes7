#include <iostream>
using namespace std;

int fibo(int n)
{
    if(n == 0) return 0;
    if(n == 1) return 1;
    return fibo(n-1) + fibo(n-2);
}

void printFiboRecursive(int n) {
    cout << "Recursive Series: ";
    for(int i = 0; i < n; i++) {
        cout << fibo(i) << " ";
    }
    cout << endl;
}

void printFiboIterative(int n) {
    cout << "Iterative Series: ";
    int f0 = 0, f1 = 1;
    
    if(n >= 1) cout << f0 << " ";
    if(n >= 2) cout << f1 << " ";
    
    for(int i = 2; i < n; i++) {
        int f2 = f0 + f1;
        cout << f2 << " ";
        f0 = f1;
        f1 = f2;
    }
    cout << endl;
}

int main() {
    int n = 7;  
    
    printFiboRecursive(n);
    printFiboIterative(n);

    return 0;
}