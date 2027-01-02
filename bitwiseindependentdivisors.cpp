#include <bits/stdc++.h>
using namespace std;

int t,n,p;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> t;
    // number of divisors in largest subset is exponent of 2 in prime factorisation of n + 1
    for (int i = 0; i < t; i++) {
        cin >> n;
        p = __builtin_ctz(n);
        cout << p + 1 << "\n";
        int curr = 1;
        for (int j = 0; j < p + 1; j++) {
            cout << curr;
            if (j < p) cout << " ";
            curr <<= 1;
        }
        cout << "\n";
    }
    return 0;
}