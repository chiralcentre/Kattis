#include <bits/stdc++.h>

using namespace std;

int N;

int main() {
    scanf("%d",&N);
    printf("%d\n",N / 52 + int(N % 52 > 0));
    return 0;
}