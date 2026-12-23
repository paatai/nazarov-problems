// Curated by Paata Ivanisvili
// Paper audit 1: simulation of the rule of Section 1.4 on random d-regular graphs (configuration model, evidence only).
// Reports: conflicts, largest chain of forced colourings / N, mean chain length at times near the worst t, and the fraction of
// vertices uncoloured at time t against the prediction (1-t) P(|N_d(x(t))| <= k-2), x(t) = lim x_n(t), x_n = (1-t) g(x_{n-1}).
// usage: sim d k N seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
static double pat(int m, int k, double x) {                  // P(at most k-2 colours among m variables)
    vector<double> p(k + 1, 0.0); p[0] = 1;
    for (int r = 0; r < m; r++) { vector<double> q(k + 1, 0.0); for (int i = 0; i <= k; i++) if (p[i] > 0) { q[i] += p[i] * (x + (1 - x) * i / k); if (i < k) q[i + 1] += p[i] * (1 - x) * (k - i) / k; } p = q; }
    double s = 0; for (int i = 0; i <= k - 2; i++) s += p[i]; return s;
}
int main(int c, char** v) {
    int d = atoi(v[1]), k = atoi(v[2]); int N = atoi(v[3]); mt19937_64 rng(atoi(v[4]));
    vector<int> stub((size_t)N * d); for (size_t i = 0; i < stub.size(); i++) stub[i] = i / d; shuffle(stub.begin(), stub.end(), rng);
    vector<vector<int>> g(N); for (size_t i = 0; i + 1 < stub.size(); i += 2) { int a = stub[i], b = stub[i + 1]; if (a != b) { g[a].push_back(b); g[b].push_back(a); } }
    vector<pair<double, int>> ord(N); uniform_real_distribution<double> U(0, 1); for (int i = 0; i < N; i++) ord[i] = {U(rng), i}; sort(ord.begin(), ord.end());
    vector<int> col(N, -1), seen(N, 0); long conf = 0, big = 0, done = 0; const int B = 20; vector<double> unc(B + 1, 0); int nb = 1; vector<int> q; double sumlen[21] = {0}; long cnt[21] = {0}; vector<char> qf; double ff[21] = {0}, fo[21] = {0};
    auto place = [&](int x, int cc, bool forced) { col[x] = cc; done++; for (int y : g[x]) { if (col[y] == cc && y != x) conf++; if (col[y] < 0) { int s0 = __builtin_popcount(seen[y]); seen[y] |= 1 << cc; if (s0 == k - 2 && __builtin_popcount(seen[y]) == k - 1) { q.push_back(y); qf.push_back(forced); } } } };
    unc[0] = 1;
    for (auto& o : ord) {
        while (nb <= B && o.first > nb / (double)B) { unc[nb] = 1 - done / (double)N; nb++; }
        int x = o.second; if (col[x] >= 0) continue; vector<int> fr; for (int i = 0; i < k; i++) if (!(seen[x] >> i & 1)) fr.push_back(i);
        long len = 0; q.clear(); qf.clear(); int bb = (int)(o.first * B); if (fr.empty()) { conf++; place(x, 0, false); } else place(x, fr[rng() % fr.size()], false);
        for (size_t h = 0; h < q.size(); h++) { int y = q[h]; if (col[y] >= 0) continue; int cc = 0; while (cc < k && (seen[y] >> cc & 1)) cc++; if (cc == k) { cc = 0; conf++; } fo[bb]++; if (qf[h]) ff[bb]++; place(y, cc, true); len++; }
        big = max(big, len); int b = (int)(o.first * B); sumlen[b] += len; cnt[b]++;
    }
    while (nb <= B) unc[nb++] = 1 - done / (double)N;
    double err = 0; printf("(d,k)=(%d,%d) N=%d: conflicts %ld, largest chain %ld (%.2e N)\n   t: simulated / predicted uncoloured fraction\n  ", d, k, N, conf, big, big / (double)N);
    for (int b = 1; b < B; b++) { double t = b / (double)B, x = 1; for (int i = 0; i < 20000; i++) x = (1 - t) * pat(d - 1, k, x); double pr = (1 - t) * pat(d, k, x); err = max(err, fabs(pr - unc[b])); if (b % 3 == 0) printf(" %.2f: %.4f/%.4f", t, unc[b], pr); }
    printf("\n   largest deviation %.4f; mean chain length per activation in the 20 time bins: ", err); for (int b = 0; b < B; b++) printf("%.2f ", cnt[b] ? sumlen[b] / cnt[b] : 0.0); printf("\n");
    printf("   offspring of a forced vertex, simulated / (1-t)g'(x(t)) averaged over the bin: ");
    for (int b = 1; b < B; b++) { double a = 0; for (int j = 0; j < 20; j++) { double t = (b + (j + .5) / 20) / B, x = 1; for (int i = 0; i < 4000; i++) x = (1 - t) * pat(d - 1, k, x); double h = 1e-5; a += (1 - t) * (pat(d - 1, k, x + h) - pat(d - 1, k, x - h)) / (2 * h) / 20; } if (b <= 9) printf("%.3f/%.3f ", fo[b] > 0 ? ff[b] / fo[b] : 0.0, a); } printf("\n");
}
