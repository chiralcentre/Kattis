#include <bits/stdc++.h>

using namespace std;

int n,kr,kc,sr,sc,tr,tc;

int main() {
    scanf("%d\n%d %d\n%d %d\n%d %d",&n,&kr,&kc,&sr,&sc,&tr,&tc);
    // compare turns required to get from king square to target square and spawn square to target square, take minimum
    int a = max(abs(kr - tr), abs(kc - tc));
    int b = 1 + abs(sr - tr) + abs(sc - tc);
    printf("%d\n", min(a,b));
    return 0;
}