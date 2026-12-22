// Sanity check of the rule of Section 1.4 (evidence, not proof).  One thread.
//   simulate graph d k n seed   random d-regular simple graph on n vertices: run the rule, compare with x=(1-t)g(x)
//   simulate tree  d k R N seed   N independent balls of radius R in T_d: run the rule on the finite tree, count errors
//   simulate msg   d k D N seed   N independent rooted trees of depth D: messages Z_1,...,Z_D of (2.3), estimates of
//                               P(Z_n != Z_{n+1}, one of the times <= T) and of the mean colour frequencies
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
typedef vector<vector<int>> G;
mt19937_64 rng;
double U01() { return uniform_real_distribution<double>(0, 1)(rng); }

struct Out { long err = 0, confl = 0; int maxchain = 0; vector<int> col; vector<double> tau; long forced = 0; };

// the rule: vertices in the order of U; own time -> first allowed colour in a random order; then forced colourings (queue)
Out run(const G &g, int k) {
    int n = g.size(); Out o; o.col.assign(n, -1); o.tau.assign(n, 2);
    vector<double> U(n); for (auto &u : U) u = U01();
    vector<int> ord(n); iota(ord.begin(), ord.end(), 0); sort(ord.begin(), ord.end(), [&](int a, int b) { return U[a] < U[b]; });
    vector<int> perm(k); iota(perm.begin(), perm.end(), 0); vector<int> q;
    auto mask = [&](int v) { int m = 0; for (int w : g[v]) if (o.col[w] >= 0) m |= 1 << o.col[w]; return m; };
    for (int v : ord) {
        if (o.col[v] >= 0) continue;
        int m = mask(v); shuffle(perm.begin(), perm.end(), rng); int c = -1;
        for (int p : perm) if (!(m >> p & 1)) { c = p; break; }
        if (c < 0) { o.confl++; c = perm[0]; }
        o.col[v] = c; o.tau[v] = U[v]; q.assign(1, v); size_t h = 0;
        while (h < q.size()) {
            int a = q[h++];
            for (int w : g[a]) if (o.col[w] < 0) {
                int mw = mask(w), cnt = __builtin_popcount(mw);
                if (cnt >= k - 1) {
                    int cc = -1; for (int p = 0; p < k; p++) if (!(mw >> p & 1)) cc = p;
                    if (cc < 0) { o.confl++; cc = 0; }
                    o.col[w] = cc; o.tau[w] = U[v]; o.forced++; q.push_back(w);
                }
            }
        }
        o.maxchain = max(o.maxchain, (int)q.size());
    }
    for (int v = 0; v < n; v++) for (int w : g[v]) if (v < w && o.col[v] == o.col[w]) o.err++;
    return o;
}

double nlaw(int m, int k, double x, int i) {   // P(|N_m(x)| = i)
    vector<double> p(k + 2, 0); p[0] = 1;
    for (int s = 0; s < m; s++) { vector<double> q(k + 2, 0); for (int j = 0; j <= k; j++) { q[j] += p[j] * (x + (1 - x) * j / k); q[j + 1] += p[j] * (1 - x) * (k - j) / k; } p = q; }
    return p[i];
}
double gdk(int m, int k, double x) { double s = 0; for (int i = 0; i <= k - 2; i++) s += nlaw(m, k, x, i); return s; }

G regular(int n, int d) {                       // configuration model with switchings that remove loops and multiple edges
    vector<int> h(n * d); for (int i = 0; i < n * d; i++) h[i] = i / d; shuffle(h.begin(), h.end(), rng);
    int m = n * d / 2; G g(n); for (int e = 0; e < m; e++) { g[h[2 * e]].push_back(h[2 * e + 1]); g[h[2 * e + 1]].push_back(h[2 * e]); }
    auto has = [&](int a, int b) { return count(g[a].begin(), g[a].end(), b); };
    auto del = [&](int a, int b) { g[a].erase(find(g[a].begin(), g[a].end(), b)); };
    bool bad = true;
    while (bad) {
        bad = false;
        for (int e = 0; e < m; e++) {
            int a = h[2 * e], b = h[2 * e + 1]; if (a != b && has(a, b) == 1) continue;
            bad = true; int f = rng() % m, c = h[2 * f], c2 = h[2 * f + 1];
            if (f == e || a == c || a == c2 || b == c || b == c2 || c == c2 || has(a, c) || has(b, c2)) continue;
            del(a, b); del(b, a); del(c, c2); del(c2, c);
            g[a].push_back(c); g[c].push_back(a); g[b].push_back(c2); g[c2].push_back(b); h[2 * e] = a; h[2 * e + 1] = c; h[2 * f] = b; h[2 * f + 1] = c2;
        }
    }
    return g;
}

int main(int c, char **a) {
    string md = a[1]; int d = atoi(a[2]), k = atoi(a[3]); rng.seed(atoll(a[c - 1]));
    if (md == "graph") {
        int n = atoi(a[4]); G g = regular(n, d); Out o = run(g, k);
        printf("graph d=%d k=%d n=%d: monochromatic edges %ld, vertices with no free colour %ld, forced %.4f, largest chain %d\n", d, k, n, o.err, o.confl, (double)o.forced / n, o.maxchain);
        printf("   t: uncoloured fraction measured / predicted (1-t)P(|N_d(x(t))|<=k-2)\n  ");
        for (double t = .1; t < .95; t += .1) {
            double x = 1; for (int i = 0; i < 100000; i++) x = (1 - t) * gdk(d - 1, k, x);
            long u = 0; for (double s : o.tau) u += s > t;
            printf(" %.1f: %.5f/%.5f", t, (double)u / n, (1 - t) * gdk(d, k, x));
        }
        puts("");
    } else if (md == "tree") {
        int R = atoi(a[4]), N = atoi(a[5]); long err = 0, confl = 0, tot = 0; int mc = 0;
        G g(1); vector<int> lev(1, 0);
        for (size_t v = 0; v < g.size(); v++) if (lev[v] < R) { int ch = v ? d - 1 : d; for (int i = 0; i < ch; i++) { int w = g.size(); g.push_back({(int)v}); g[v].push_back(w); lev.push_back(lev[v] + 1); } }
        for (int i = 0; i < N; i++) { Out o = run(g, k); err += o.err; confl += o.confl; mc = max(mc, o.maxchain); tot += g.size(); }
        printf("tree d=%d k=%d radius %d: %ld vertices in %d balls, monochromatic edges %ld, vertices with no free colour %ld, largest chain %d\n", d, k, R, tot, N, err, confl, mc);
    } else {
        int D = atoi(a[4]), N = atoi(a[5]), b = d - 1; vector<double> df(D + 1, 0); vector<vector<double>> cf(D + 1, vector<double>(k, 0)); vector<double> late(D + 1, 0);
        const double T = .9;
        for (int it = 0; it < N; it++) {
            // level arrays: message m at depth j is Z_m(parent, v), m = 0..D-j
            vector<vector<pair<double, int>>> below;             // below[v][m]
            for (int j = D - 1; j >= 0; j--) {
                long cnt = llround(pow(b, j)); vector<vector<pair<double, int>>> cur(cnt);
                vector<int> perm(k); iota(perm.begin(), perm.end(), 0); vector<pair<double, int>> E;
                for (long v = 0; v < cnt; v++) {
                    double u = U01(); shuffle(perm.begin(), perm.end(), rng); cur[v].assign(D - j + 1, {2, -1});
                    for (int m = 1; m <= D - j; m++) {
                        E.clear(); if (j < D - 1) for (int i = 0; i < b; i++) { auto &z = below[v * b + i][m - 1]; if (z.second >= 0) E.push_back(z); }
                        sort(E.begin(), E.end()); int ms = 0; double tE = 2; int mt = 0;
                        for (auto &z : E) { ms |= 1 << z.second; if (__builtin_popcount(ms) >= k - 1) { tE = z.first; mt = ms; break; } }
                        if (u < tE) { int M = 0; for (auto &z : E) if (z.first <= u) M |= 1 << z.second; for (int p : perm) if (!(M >> p & 1)) { cur[v][m] = {u, p}; break; } }
                        else { for (int p = 0; p < k; p++) if (!(mt >> p & 1)) cur[v][m] = {tE, p}; }
                    }
                }
                below.swap(cur);
            }
            auto &z = below[0];
            for (int m = 1; m < D; m++) { if (z[m] != z[m + 1] && min(z[m].first, z[m + 1].first) <= T) df[m]++; }
            for (int m = 1; m <= D; m++) { cf[m][z[m].second]++; late[m] += z[m].first > .5; }
        }
        double x = 1; for (int i = 0; i < 100000; i++) x = .5 * gdk(b, k, x);
        printf("messages d=%d k=%d, %d trees of depth %d; P(Z_n != Z_{n+1}, a time <= %.1f):", d, k, N, D, T); for (int m = 1; m < D; m++) printf(" %.4f", df[m] / N);
        printf("\n   P(time of Z_n > 1/2), n=1..%d:", D); for (int m = 1; m <= D; m++) printf(" %.4f", late[m] / N);
        printf("  limit x(1/2)=%.4f\n   colour frequencies of Z_%d:", x, D); for (int i = 0; i < k; i++) printf(" %.4f", cf[D][i] / N); puts("");
    }
}
