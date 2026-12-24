#include <bits/stdc++.h>

using namespace std;

int n;

int main() {
    vector<int> pos(3,0);
    scanf("%d",&n);
    for (int i = 0; i < pos.size(); i++) scanf("%d",&pos[i]);
    sort(pos.begin(), pos.end());
    int a = pos[0], b = pos[1], c = pos[2];
    int g1 = b - a, g2 = c - b, g3 = n - (c - a);
    int h1 = min(g1,n - g1), h2 = min(g2, n - g2), h3 = min(g3, n - g3);
    int h_min = min({h1,h2,h3}), h_max = max({h1,h2,h3});
    int r = h_max - h_min;
    printf("%d\n", r / 2 + r % 2);
    return 0;
}