// Curated by Paata Ivanisvili
// Hostile audit A: exhaustive search in the row game for small R (states (Z/m)^R, moves M1-M4).
// Prints which constant vectors (c,...,c) can be reached from (1,3,...,2R-1).      usage: bfs_small m Rmax maxstates
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <unordered_set>
typedef unsigned long long u64;
int main(int argc, char **argv) {
    int m = atoi(argv[1]), Rmax = atoi(argv[2]); size_t cap = (size_t)atoll(argv[3]);
    int k = (m - 1) / 2;
    std::vector<std::vector<int>> fr(4, std::vector<int>(k + 1)), inc(4, std::vector<int>(k + 1));
    for (int t = 0; t <= k; t++) {
        fr[0][t] = 2 * t;            inc[0][t] = t < k ? 2 : 1;
        fr[1][t] = t ? 2 * t : 1;    inc[1][t] = t ? 2 : 1;
        fr[2][t] = 0;                inc[2][t] = t ? 2 : 1;
        fr[3][t] = t < k ? 0 : 1;    inc[3][t] = t < k ? 2 : 1;
    }
    for (int R = k + 1; R <= Rmax; R++) {
        std::vector<u64> pw(R); pw[0] = 1; for (int j = 1; j < R; j++) pw[j] = pw[j - 1] * m;
        u64 s0 = 0; for (int j = 0; j < R; j++) s0 += pw[j] * ((2 * j + 1) % m);
        std::unordered_set<u64> seen; seen.reserve(1 << 16); std::vector<u64> st{ s0 }; seen.insert(s0);
        bool full = true; std::vector<int> w(R);
        for (size_t h = 0; h < st.size(); h++) {
            u64 x = st[h]; for (int j = 0; j < R; j++) { w[j] = x % m; x /= m; }
            for (int p = 0; p + k < R; p++) for (int ty = 0; ty < 4; ty++) {
                int a = (w[p] - fr[ty][0] + 2 * m) % m; bool ok = true;
                for (int t = 1; t <= k && ok; t++) ok = w[p + t] == (a + fr[ty][t]) % m;
                if (!ok) continue;
                u64 y = st[h]; for (int t = 0; t <= k; t++) { int nw = (w[p + t] + inc[ty][t]) % m; y += pw[p + t] * nw; y -= pw[p + t] * w[p + t]; }
                if (seen.insert(y).second) st.push_back(y);
            }
            if (st.size() > cap) { full = false; break; }
        }
        printf("m=%d R=%d: %zu states%s; constants reached:", m, R, st.size(), full ? "" : " (search stopped)");
        u64 one = 0; for (int j = 0; j < R; j++) one += pw[j];
        for (int c = 0; c < m; c++) if (seen.count(one * c)) printf(" %d", c);
        printf("   [allowed by the sum:"); for (int c = 0; c < m; c++) if ((R * c - R * R) % m == 0) printf(" %d", c); printf("]\n"); fflush(stdout);
    }
}
