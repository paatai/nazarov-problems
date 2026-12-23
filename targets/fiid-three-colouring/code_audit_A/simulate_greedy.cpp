// Curated by Paata Ivanisvili
// Simulation for the auditor's addition A4 (evidence only): sequential cascades with k colours on a random d-regular multigraph.
// Rule as in extension.py: activate a type with the smallest list and, among those, with the most uncoloured neighbours, among the
// types of density >= thr.  Stop when B < -0.002 (uncoloured components subcritical), then complete from the lists.
// Usage: ./simulate_greedy d k n eps seed
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
int main(int argc, char** argv) {
  int d = atoi(argv[1]), k = atoi(argv[2]), n = atoi(argv[3]); double eps = atof(argv[4]), thr = 0.003; mt19937_64 rng(atoi(argv[5])); uniform_real_distribution<double> U(0, 1);
  vector<int> st((size_t)n * d); for (size_t i = 0; i < st.size(); i++) st[i] = i / d; shuffle(st.begin(), st.end(), rng);
  vector<int> nb((size_t)n * d), cnt(n, 0); for (size_t i = 0; i + 1 < st.size(); i += 2) { int a = st[i], b = st[i + 1]; nb[(size_t)a * d + cnt[a]++] = b; nb[(size_t)b * d + cnt[b]++] = a; }
  vector<int> col(n, -1), L(n, (1 << k) - 1), q, typ(n); long conflicts = 0, steps = 0; double gmax = 0, clock = 0; auto id = [&](int a, int c) { return a * (k + 1) + c; };
  auto paint = [&](int v, int c) { q.assign(1, v); col[v] = c; while (!q.empty()) { int y = q.back(); q.pop_back(); for (int i = 0; i < d; i++) { int w = nb[(size_t)y * d + i]; if (col[w] < 0 && (L[w] >> col[y] & 1)) { L[w] &= ~(1 << col[y]); if (!L[w]) { conflicts++; col[w] = col[y]; } else if (__builtin_popcount(L[w]) == 1) { col[w] = __builtin_ctz(L[w]); q.push_back(w); } } } } };
  double B = 1, S = 0, h = 0;
  while (true) { vector<double> z((d + 1) * (k + 1), 0.0); for (int v = 0; v < n; v++) { typ[v] = -1; if (col[v] >= 0) continue; int a = 0; for (int i = 0; i < d; i++) a += col[nb[(size_t)v * d + i]] < 0; typ[v] = id(a, __builtin_popcount(L[v])); z[typ[v]] += 1.0 / n; }
    S = B = h = 0; for (int a = 0; a <= d; a++) for (int c = 2; c <= k; c++) { double x = z[id(a, c)]; S += a * x; B += a * (a - 2.0) * x; h += a * x - (c == 2 ? 2.0 / k * a * (a - 1) * x : 0); }
    gmax = max(gmax, 1 - h / S); if (B < -0.002 || h <= 0) break;
    int Ta = d, Tc = k; bool f = false; for (int c = 2; c <= k && !f; c++) for (int a = d; a >= 1 && !f; a--) if (z[id(a, c)] >= thr) { Ta = a; Tc = c; f = true; }
    double zT = z[id(Ta, Tc)], e = min(1.0, eps * h / (Ta * zT)); clock += e * Ta * zT / h;                     // steps of equal length in the time s
    vector<pair<double, int>> A; for (int v = 0; v < n; v++) if (typ[v] == id(Ta, Tc) && U(rng) < e) A.push_back({U(rng), v}); sort(A.begin(), A.end()); steps++;
    for (auto& x : A) { int v = x.second; if (col[v] >= 0) continue; int r = rng() % __builtin_popcount(L[v]), c = 0; for (;; c++) if (L[v] >> c & 1) { if (!r) break; r--; } paint(v, c); } }
  vector<char> seen(n, 0); long comps = 0, maxc = 0, cyc = 0, bad = 0, unc = 0;
  for (int v = 0; v < n; v++) if (col[v] < 0 && !seen[v]) { vector<int> C{v}, par{-1}; seen[v] = 1; long ed = 0; for (size_t i = 0; i < C.size(); i++) for (int j = 0; j < d; j++) { int w = nb[(size_t)C[i] * d + j]; if (col[w] < 0) { ed++; if (!seen[w]) { seen[w] = 1; C.push_back(w); par.push_back(i); } } }
    comps++; unc += C.size(); maxc = max<long>(maxc, C.size()); cyc += ed / 2 != (long)C.size() - 1; vector<int> cc(C.size()); for (size_t i = 0; i < C.size(); i++) { int c = 0; while (!(L[C[i]] >> c & 1) || (par[i] >= 0 && c == cc[par[i]])) c++; cc[i] = c; } for (size_t i = 0; i < C.size(); i++) col[C[i]] = 100 + cc[i]; }
  for (int v = 0; v < n; v++) if (col[v] >= 100) col[v] -= 100; for (int v = 0; v < n; v++) for (int i = 0; i < d; i++) { int w = nb[(size_t)v * d + i]; if (v < w && col[v] == col[w]) bad++; }
  printf("(%d,%d) n=%d step %g: stopped at s = %.3f after %ld steps with S = %.4f, h = %.4f, B = %.4f, max g = %.4f; conflicts %ld; uncoloured part %.4f, %ld components, largest %ld, with a cycle %ld; improper edges at the end %ld of %ld\n", d, k, n, eps, clock, steps, S, h, B, gmax, conflicts, unc / (double)n, comps, maxc, cyc, bad, (long)n * d / 2);
}
