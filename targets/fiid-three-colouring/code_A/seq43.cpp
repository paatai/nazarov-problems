// Curated by Paata Ivanisvili
// Sanity simulation (not part of the proof): sequential cascades with 3 colours on a random 4-regular graph; counts conflicts
// and measures how many vertices change if one active vertex is removed. Usage: ./seq43 n eps samples seed
// Sequential list-colouring cascades on a random 4-regular graph (3 colours): conflicts and influence sets.
#include <cstdio>
#include <cmath>
#include <array>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <numeric>
using namespace std;
typedef vector<int> VI;
int n; vector<array<int,4>> nb; 
struct St { vector<signed char> col; vector<unsigned char> L; long conflicts = 0; };
static VI q;
void colour(St& s, int v, int c) {
  q.clear(); s.col[v] = c; q.push_back(v);
  for (size_t h = 0; h < q.size(); h++) { int y = q[h]; int cy = s.col[y];
    for (int w : nb[y]) if (s.col[w] < 0 && (s.L[w] >> cy & 1)) { s.L[w] &= ~(1 << cy);
      int m = s.L[w]; if (m == 0) { s.conflicts++; s.col[w] = 0; }
      else if ((m & (m - 1)) == 0) { s.col[w] = m == 1 ? 0 : m == 2 ? 1 : 2; q.push_back(w); } } } }
int main(int argc, char** argv) {
  n = atoi(argv[1]); double eps = atof(argv[2]); int M = atoi(argv[3]); mt19937_64 rng(atoi(argv[4]));
  VI st(4 * (size_t)n); for (size_t i = 0; i < st.size(); i++) st[i] = i / 4; shuffle(st.begin(), st.end(), rng);
  nb.resize(n); VI cnt(n, 0); for (size_t i = 0; i < st.size(); i += 2) { nb[st[i]][cnt[st[i]]++] = st[i + 1]; nb[st[i + 1]][cnt[st[i + 1]]++] = st[i]; }
  uniform_real_distribution<double> U; St s; s.col.assign(n, -1); s.L.assign(n, 7);
  bool done = false; double t = 0, maxg = 0;
  for (int step = 0; step < 100000; step++) {
    double S = 0, S2 = 0, Sg = 0; long R = 0, n32 = 0;
    vector<unsigned char> deg(n, 0);
    for (int v = 0; v < n; v++) if (s.col[v] < 0) { R++; int a = 0; for (int w : nb[v]) a += s.col[w] < 0; deg[v] = a; int c = __builtin_popcount(s.L[v]); S += a; S2 += a * (a - 1.0); if (c == 2) { Sg += a * (a - 1.0); if (a == 3) n32++; } }
    double g = S > 0 ? 2.0 / 3 * Sg / S : 0, br = S > 0 ? S2 / S : 0; maxg = max(maxg, g);
    if (br < 1) { printf("n=%d eps=%g end: t=%.4f |R|=%.4f branching=%.3f conflicts=%ld max g=%.4f\n", n, eps, t, R / (double)n, br, s.conflicts, maxg); break; }
    // active: type (3,2) with total density eps, or type (4,3) at the start
    vector<pair<double, int>> A; bool start = n32 < 2 * eps * n; double p = start ? eps * n / max<double>(1, R) : eps * n / n32;
    for (int v = 0; v < n; v++) if (s.col[v] < 0) { int c = __builtin_popcount(s.L[v]); bool ok = start ? true : (deg[v] == 3 && c == 2); if (ok && U(rng) < p) A.push_back({U(rng), v}); }
    sort(A.begin(), A.end()); VI pr(A.size()); for (auto& x : pr) x = rng() % 6;
    static const int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    auto run = [&](St& z, int skip) { for (int i = 0; i < (int)A.size(); i++) if (i != skip) { int v = A[i].second; if (z.col[v] < 0) { int c = -1; for (int k = 0; k < 3; k++) if (z.L[v] >> perm[pr[i]][k] & 1) { c = perm[pr[i]][k]; break; } colour(z, v, c); } } };
    if (!done && g > 0.88) { done = true; St full = s; run(full, -1); double sum = 0, mx = 0, sum2 = 0;
      for (int m = 0; m < M; m++) { int i = rng() % A.size(); St z = s; run(z, i); long D = 0; for (int v = 0; v < n; v++) D += z.col[v] != full.col[v]; sum += D; sum2 += (double)D * D; mx = max<double>(mx, D); }
      printf("n=%d eps=%g g=%.4f active=%zu mean influence=%.2f rms=%.2f max=%.0f\n", n, eps, g, A.size(), sum / M, sqrt(sum2 / M), mx); fflush(stdout); }
    run(s, -1); t += A.size() / (double)n;
  }
}
