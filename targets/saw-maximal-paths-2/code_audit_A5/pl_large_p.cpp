// Curated by Paata Ivanisvili
// Audit A5: property (Pl) as stated in Section 5.2 of constructor_A_part5.md is false for large p (d = 3).
// Call x full if x and all its neighbours in b* are open. If a path s that starts and ends outside b* visits b and has only full sites in b*, then no step
// (u,v) of s has a set U as in (Pl): U contains a neighbour of u different from v, this site is open, in b* and in U. So (Pl) fails for b.
// Such a path exists if some full x in b has two paths of full sites to the boundary of b* that are disjoint except for x (max-flow with vertex capacity 1).
// Output: share of the samples in which such a path exists. usage: pl_large_p samples seed
#include <cstdio>
#include <cstdlib>
#include <queue>
#include <random>
#include <vector>
using namespace std;
int A, n;                                   // side 9M, number of sites
inline int id(int x, int y, int z) { return x + A * (y + A * z); }
int main(int argc, char **argv) {
    int samples = atoi(argv[1]); mt19937 g(atoi(argv[2])); uniform_real_distribution<double> un(0, 1);
    int D[6][3] = {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
    printf("share of the cubes b* in which (Pl) of part 5 fails because of a path of full sites (d = 3)\n    p");
    for (int M = 1; M <= 5; ++M) printf("    M=%d", M); printf("\n");
    for (double p : {0.75, 0.80, 0.84, 0.86, 0.88, 0.90, 0.93, 0.96, 0.99}) {
        printf("%.2f ", p);
        for (int M = 1; M <= 5; ++M) {
            A = 9 * M; n = A * A * A; int hit = 0;
            for (int t = 0; t < samples; ++t) {
                vector<char> o(n), f(n); for (auto &c : o) c = un(g) < p;
                auto in = [&](int x, int y, int z) { return x >= 0 && y >= 0 && z >= 0 && x < A && y < A && z < A; };
                for (int z = 0; z < A; ++z) for (int y = 0; y < A; ++y) for (int x = 0; x < A; ++x) { bool k = o[id(x, y, z)]; for (auto &e : D) if (in(x + e[0], y + e[1], z + e[2]) && !o[id(x + e[0], y + e[1], z + e[2])]) k = false; f[id(x, y, z)] = k; }
                bool found = false;
                for (int c = 0; c < M * M * M && !found; ++c) {
                    int x0 = 4 * M + c % M, y0 = 4 * M + (c / M) % M, z0 = 4 * M + c / (M * M), s = id(x0, y0, z0); if (!f[s]) continue;
                    // two augmenting paths; next[i], prev[i]: flow through i; states 2i (entering side), 2i+1 (leaving side)
                    vector<int> next(n, -1), prev(n, -1); int flow = 0;
                    for (int round = 0; round < 2; ++round) {
                        vector<int> par(2 * n, -2); queue<int> q; q.push(2 * s + 1); par[2 * s + 1] = -1; int end = -1;
                        while (!q.empty() && end < 0) {
                            int w = q.front(); q.pop(); int i = w / 2, x = i % A, y = (i / A) % A, z = i / (A * A); bool out = w & 1, used = i != s && prev[i] >= 0;
                            if (out) {
                                if (x == 0 || y == 0 || z == 0 || x == A - 1 || y == A - 1 || z == A - 1) if (!(used && next[i] == -1)) { end = w; break; }
                                for (auto &e : D) if (in(x + e[0], y + e[1], z + e[2])) { int j = id(x + e[0], y + e[1], z + e[2]); if (f[j] && j != s && next[i] != j && !(i == s && prev[j] == s) && par[2 * j] == -2) { par[2 * j] = w; q.push(2 * j); } }
                                if (used && par[2 * i] == -2) { par[2 * i] = w; q.push(2 * i); }             // cancel the flow through i
                            } else {
                                if (!used) { if (par[2 * i + 1] == -2) { par[2 * i + 1] = w; q.push(2 * i + 1); } }
                                else { int j = prev[i]; if (j != s && par[2 * j + 1] == -2) { par[2 * j + 1] = w; q.push(2 * j + 1); } }   // cancel the step j -> i
                            }
                        }
                        if (end < 0) break; ++flow;
                        // collect the arcs of the augmenting path and apply them
                        vector<pair<int, int>> add, del; for (int w = end; par[w] >= 0; w = par[w]) { int v = par[w], i = v / 2, j = w / 2; if ((v & 1) && !(w & 1) && i != j) add.push_back({i, j}); if (!(v & 1) && (w & 1) && i != j) del.push_back({j, i}); }
                        for (auto &e : del) { if (next[e.first] == e.second) next[e.first] = -1; prev[e.second] = -1; }
                        for (auto &e : add) { if (e.first != s) next[e.first] = e.second; prev[e.second] = e.first; }
                    }
                    if (flow == 2) found = true;
                }
                hit += found;
            }
            printf("  %.3f", double(hit) / samples); fflush(stdout);
        }
        printf("\n");
    }
}
