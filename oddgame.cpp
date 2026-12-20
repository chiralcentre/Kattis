#include <bits/stdc++.h>

using namespace std;

int t,n,m;

// let total number of white squares be W
// note that Manhattan ball of radius k has 2k^2 + 2k + 1 cells, which is always odd
// the cells coloured in each move cannot be coloured again
// let the total number of moves made be c, and number of cells coloured in the ith move be s_i
// s_1 + s_2 + .. + s_c = W, and each s_i is odd
// W is congruent to c mod 2 (sum of c odd numbers is congruent to c mod 2)
// since Alice starts first, for Alice to win, W % 2 must be 1
int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> t;
    while (t--) {
        cin >> n >> m;
        string s;
        int W = 0;
        for (int i = 0; i < n; i++) {
            cin >> s;
            for (int j = 0; j < m; j++) {
                if (s[j] == 'W') W++;
            }
        }
        cout << ((W % 2) ? "Alice" : "Bob") << "\n";
    }
    return 0;
}