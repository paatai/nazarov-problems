// Blind reconstruction A: the strong maximal function in the plane (all rectangles with sides parallel to the axes).
// E = unit square cap strips of density 1/2; oblique strips {(i+j) mod 8 < 4} or strips parallel to an axis {i mod 8 < 4}.
// Exact computation of |{M_s 1_E > t}|/|E| over all pixel rectangles, t = 1/2 and two-level sets with t = 1/2, 1/4.
// Expected for fine oblique strips: 1/t. g++ -O2 -std=c++17 check_strong.cpp
#include <bits/stdc++.h>
using namespace std;
double level(const vector<vector<char>> &E, double t) {
    int G = E.size(); vector<vector<int>> D(G + 1, vector<int>(G, 0)); vector<double> S(G + 1), mx(G + 2);
    for (int r1 = 0; r1 < G; r1++) {
        vector<int> c(G, 0);
        for (int r2 = r1; r2 < G; r2++) {
            for (int j = 0; j < G; j++) c[j] += E[r2][j];
            S[0] = 0; for (int j = 0; j < G; j++) S[j + 1] = S[j] + c[j] - t * (r2 - r1 + 1);
            mx[G + 1] = -1e18; for (int j = G; j >= 1; j--) mx[j] = max(mx[j + 1], S[j]);
            double mn = 1e18; for (int j = 0; j < G; j++) { mn = min(mn, S[j]); if (mx[j + 1] - mn > 1e-9) D[r1][j]++, D[r2 + 1][j]--; }
        }
    }
    long n = 0; for (int j = 0; j < G; j++) { int s = 0; for (int i = 0; i < G; i++) { s += D[i][j]; n += s > 0; } } return n;
}
int main() {
    for (int S : {32, 64, 128}) for (int ob : {1, 0}) {
        int G = 3 * S + 40, o = S + 20; vector<vector<char>> E(G, vector<char>(G, 0)); long m = 0;
        for (int i = 0; i < S; i++) for (int j = 0; j < S; j++) { E[o + i][o + j] = ((ob ? i + j : i) % 8) < 4; m += E[o + i][o + j]; }
        printf("one level, period 1/%d, %s strips: |{M_s 1_E > 1/2}|/|E| = %.4f\n", S / 8, ob ? "oblique " : "parallel", level(E, .5) / m);
    }
    for (int S : {64, 128, 192}) {
        int G = 7 * S / 2, o = 5 * S / 4; vector<vector<char>> E(G, vector<char>(G, 0)); long m = 0;
        for (int i = 0; i < S; i++) for (int j = 0; j < S; j++) { E[o + i][o + j] = ((i + j) % 32) < 16 && ((i + j) % 4) < 2; m += E[o + i][o + j]; }
        printf("two levels, periods %d and 4 pixels, side %d: t|{M_s 1_E > t}|/|E| = %.4f (t=1/2), %.4f (t=1/4)\n", 32, S, .5 * level(E, .5) / m, .25 * level(E, .25) / m);
    }
}
