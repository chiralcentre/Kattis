#include <bits/stdc++.h>

using namespace std;

typedef vector<int> vi;

int t,n;
string s;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cin >> t;
    for (int i = 0; i < t; i++) {
        cin >> n >> s;
        vi pos_A = {}, pos_B = {};
        for (int j = 0; j < n; j++) {
            (s[j] == 'A') ? pos_A.push_back(j) : pos_B.push_back(j);
        }
        // 1 is always possible
        vi ans = {1};
        for (int k = 2; k <= n; k++) {
            // a,b represent number of A-wins,number of B wins so far
            // at start of every match at index i, a + b = i
            int a = 0, curr = 0;
            while (curr < n) {
                int b = curr - a;
                int first = a + k - 1 < pos_A.size() ? pos_A[a + k - 1] : INT_MAX;
                int second = b + k - 1 < pos_B.size() ? pos_B[b + k - 1] : INT_MAX;
                if (first < second) {
                    a += k;
                    curr = first + 1;
                } else if (second < first) {
                    b += k;
                    curr = second + 1;
                    a = curr - b;
                } else break; // both unreachable
            }
            if (curr == n) ans.push_back(k);  
        }
        cout << ans.size() << "\n";
        for (int j = 0; j < ans.size(); j++) {
            cout << ans[j];
            if (j < ans.size() - 1) cout << " ";
        }
        cout << "\n";
    }
    return 0;
}