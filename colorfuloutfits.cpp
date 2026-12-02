#include <bits/stdc++.h>

using namespace std;

int n;

int main() {
    scanf("%d",&n);
    if (n == 1) printf("1\n");
    else if (n % 2) printf("3\n");
    else printf("2\n");
    return 0;
}