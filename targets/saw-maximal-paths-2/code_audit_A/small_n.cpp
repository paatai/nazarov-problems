// Curated by Paata Ivanisvili
// Hostile audit A of saw-maximal-paths-2: exact numbers N_n of maximal self-avoiding paths with n sites in Z^2 for Bernoulli weights
// (evidence only: n is far too small for the theorem; the table shows the growth of the mean and of the minimum of log2 N_n).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
const int R = 24, W = 2 * R + 1;
int w_[W * W];
bool used[W * W];
int n, best;
long cnt;
void go(int v, int k, int s) {
  if (s + (n - k) < best) return;
  if (k == n) { if (s > best) { best = s; cnt = 0; } cnt++; return; }
  static const int d[4] = {1, -1, W, -W};
  for (int e : d) { int u = v + e; if (!used[u]) { used[u] = true; go(u, k + 1, s + w_[u]); used[u] = false; } }
}
int main() {
  mt19937_64 g(5);
  for (double p : {0.2, 0.35, 0.5}) {
    printf("P(max) = %.2f\n", p);
    for (n = 6; n <= 18; n += 3) {
      int T = n <= 12 ? 300 : n <= 15 ? 100 : 30;
      double sum = 0, mn = 1e9, mu = 0;
      for (int t = 0; t < T; t++) {
        for (int i = 0; i < W * W; i++) { w_[i] = (g() % 1000000) < p * 1e6; used[i] = false; }
        int o = R * W + R;
        used[o] = true; best = 0; cnt = 0;
        go(o, 1, w_[o]);
        double l = log2((double)cnt);
        sum += l; mn = min(mn, l); mu += (double)best / n;
      }
      printf("  n = %2d: mean of log2 N_n = %5.2f (%.3f n), minimum %5.2f, mean of M_n / n = %.3f, %d environments\n", n, sum / T, sum / T / n, mn, mu / T, T);
      fflush(stdout);
    }
  }
}
