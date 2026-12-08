#include <bits/stdc++.h>

using namespace std;

long long n;

int main() {
    // find minimum number of bits required to represent n outcomes in binary
    scanf("%lld",&n);
    int bits = 0;
    while ((1LL << bits) < n) {
        bits++;
    }
    printf("%d\n", bits);
    return 0;
}