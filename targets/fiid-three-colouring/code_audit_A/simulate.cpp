// Curated by Paata Ivanisvili
// Hostile audit of constructor_A.md: independent simulation (evidence only, not part of any proof).
// The sequential step of Section 4 is iterated on a random d-regular multigraph (configuration model) with n vertices, with the
// phases of the certificate.  Reported and compared with the exact solution of (8.1), integrated here by RK4:
//   * densities z_t at the end of each phase (the clock is s, ds = a_T z_T dt / h);
//   * conflicts (only possible because of the few short cycles of the finite graph);
//   * nearsightedness: joint law of the types at the two ends of an uncoloured edge against the product law q x q;
//   * uniformity of the lists among c-subsets, symmetry in the colours;
//   * after the last phase: sizes of the uncoloured components, completion from the lists, number of improper edges.
// Usage: ./simulate d k n eps seed
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <vector>
using namespace std;
typedef vector<double> Vec;
int d, k, n;
struct Phase { int a, c; double len; };
static vector<Phase> phases(int d, int k) {
  if (d == 4 && k == 3) return {{4, 3, .01}, {3, 2, 1.8}};
  if (d == 5 && k == 4) return {{5, 4, .01}, {4, 3, 1.05}, {3, 2, .38}};
  if (d == 6 && k == 4) return {{6, 4, .01}, {5, 3, 1.07}, {4, 2, .33}, {3, 2, .42}};
  exit(1);
}
static int id(int a, int c) { return a * (k - 1) + (c - 2); }
static double S(const Vec& z) { double s = 0; for (int a = 0; a <= d; a++) for (int c = 2; c <= k; c++) s += a * z[id(a, c)]; return s; }
static double H(const Vec& z) { double s = S(z); for (int a = 0; a <= d; a++) s -= 2.0 / k * a * (a - 1) * z[id(a, 2)]; return s; }
static double B(const Vec& z) { double s = 0; for (int a = 0; a <= d; a++) for (int c = 2; c <= k; c++) s += a * (a - 2.0) * z[id(a, c)]; return s; }
// right-hand side of (8.1), written as exposures: an uncoloured vertex of type (a,c) is reached at rate a z
static Vec rhs(const Vec& z, int aT, int cT) {
  Vec r(z.size(), 0.0);
  for (int a = 1; a <= d; a++) for (int c = 2; c <= k; c++) {
    double x = a * z[id(a, c)]; r[id(a, c)] -= x; r[id(a - 1, c)] += x * (k - c) / k; if (c > 2) r[id(a - 1, c - 1)] += x * c / k; }
  r[id(aT, cT)] -= H(z) / aT; return r; }
int main(int argc, char** argv) {
  d = atoi(argv[1]); k = atoi(argv[2]); n = atoi(argv[3]); double eps = atof(argv[4]); mt19937_64 rng(atoi(argv[5]));
  uniform_real_distribution<double> U(0, 1);
  vector<int> st((size_t)n * d); for (size_t i = 0; i < st.size(); i++) st[i] = i / d;
  shuffle(st.begin(), st.end(), rng);
  vector<vector<int>> nb(n); for (auto& x : nb) x.reserve(d);
  for (size_t i = 0; i + 1 < st.size(); i += 2) { nb[st[i]].push_back(st[i + 1]); nb[st[i + 1]].push_back(st[i]); }
  vector<int> col(n, -1), L(n, (1 << k) - 1); long conflicts = 0; vector<int> q;
  auto paint = [&](int v, int c) {                    // colour v, complete the cascade
    q.clear(); col[v] = c; q.push_back(v);
    while (!q.empty()) { size_t i = rng() % q.size(); int y = q[i]; q[i] = q.back(); q.pop_back();   // arbitrary order
      for (int w : nb[y]) if (col[w] < 0 && (L[w] >> col[y] & 1)) { L[w] &= ~(1 << col[y]);
        if (L[w] == 0) { conflicts++; col[w] = col[y]; }
        else if (__builtin_popcount(L[w]) == 1) { col[w] = __builtin_ctz(L[w]); q.push_back(w); } } } };
  Vec ode((d + 1) * (k - 1), 0.0); ode[id(d, k)] = 1; double gmax = 0; long steps = 0;
  vector<int> typ(n); Vec z;
  auto measure = [&]() { z.assign((d + 1) * (k - 1), 0.0);
    for (int v = 0; v < n; v++) { typ[v] = -1; if (col[v] >= 0) continue; int a = 0; for (int w : nb[v]) a += col[w] < 0; int c = __builtin_popcount(L[v]); typ[v] = id(a, c); z[typ[v]] += 1.0 / n; } };
  for (auto& ph : phases(d, k)) {
    double s = 0;
    while (true) {
      measure(); double h = H(z), SS = S(z), zT = z[id(ph.a, ph.c)]; gmax = max(gmax, 1 - h / SS);
      double e = eps, ds = e * ph.a * zT / h; bool last = false;
      if (s + ds >= ph.len) { e = (ph.len - s) * h / (ph.a * zT); last = true; }
      vector<pair<double, int>> A; for (int v = 0; v < n; v++) if (typ[v] == id(ph.a, ph.c) && U(rng) < e) A.push_back({U(rng), v});
      sort(A.begin(), A.end()); steps++;
      for (auto& x : A) { int v = x.second; if (col[v] >= 0) continue; int m = __builtin_popcount(L[v]), r = rng() % m, c = 0; for (;; c++) if (L[v] >> c & 1) { if (r == 0) break; r--; } paint(v, c); }
      s += ds; if (last || steps > 2000000) break; }
    int N = 4000; double w = ph.len / N;               // RK4
    for (int i = 0; i < N; i++) { Vec k1 = rhs(ode, ph.a, ph.c), y = ode; for (size_t j = 0; j < y.size(); j++) y[j] += w / 2 * k1[j]; Vec k2 = rhs(y, ph.a, ph.c); y = ode; for (size_t j = 0; j < y.size(); j++) y[j] += w / 2 * k2[j]; Vec k3 = rhs(y, ph.a, ph.c); y = ode; for (size_t j = 0; j < y.size(); j++) y[j] += w * k3[j]; Vec k4 = rhs(y, ph.a, ph.c); for (size_t j = 0; j < y.size(); j++) ode[j] += w / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]); }
    measure(); double dev = 0; for (size_t j = 0; j < z.size(); j++) dev = max(dev, fabs(z[j] - ode[j]));
    printf("(%d,%d) n=%d eps=%g  end of phase (%d,%d), s-length %.2f: S %.4f/%.4f  h %.4f/%.4f  B %.4f/%.4f (simulation/ODE)  max|z-ode| = %.5f\n", d, k, n, eps, ph.a, ph.c, ph.len, S(z), S(ode), H(z), H(ode), B(z), B(ode), dev);
    // nearsightedness on uncoloured edges
    map<pair<int, int>, double> J; double tot = 0; Vec qq(z.size(), 0.0);
    for (int v = 0; v < n; v++) if (typ[v] >= 0) for (int w : nb[v]) if (typ[w] >= 0) { J[{typ[v], typ[w]}]++; qq[typ[v]]++; tot++; }
    double worst = 0; for (size_t a = 0; a < z.size(); a++) for (size_t b = 0; b < z.size(); b++) { double e = qq[a] / tot * qq[b] / tot, o = J.count({(int)a, (int)b}) ? J[{(int)a, (int)b}] / tot : 0; double sd = sqrt(2 * e * (1 - e) / tot) + 1e-12; if (e * tot > 50) worst = max(worst, fabs(o - e) / sd); }
    // uniformity of the lists of size c
    double wl = 0; for (int c = 2; c <= k; c++) { map<int, double> M; double m = 0; for (int v = 0; v < n; v++) if (typ[v] >= 0 && __builtin_popcount(L[v]) == c) { M[L[v]]++; m++; } double cnt = 1; for (int i = 0; i < c; i++) cnt = cnt * (k - i) / (i + 1); for (auto& x : M) if (m > 200) wl = max(wl, fabs(x.second - m / cnt) / sqrt(m / cnt)); }
    printf("     types at the two ends of an uncoloured edge: largest deviation from the product law %.2f standard errors; lists: %.2f\n", worst, wl);
  }
  // completion
  vector<char> seen(n, 0); long comps = 0, maxc = 0, cyc = 0, bad = 0; double sum2 = 0, sum1 = 0;
  for (int v = 0; v < n; v++) if (col[v] < 0 && !seen[v]) { vector<int> C{v}, par{-1}; seen[v] = 1; long edges = 0;
    for (size_t i = 0; i < C.size(); i++) for (int w : nb[C[i]]) if (col[w] < 0) { edges++; if (!seen[w]) { seen[w] = 1; C.push_back(w); par.push_back(i); } }
    comps++; maxc = max<long>(maxc, C.size()); sum1 += C.size(); sum2 += (double)C.size() * C.size(); if (edges / 2 != (long)C.size() - 1) cyc++;
    vector<int> cc(C.size()); for (size_t i = 0; i < C.size(); i++) { int c = 0; while (!(L[C[i]] >> c & 1) || (par[i] >= 0 && c == cc[par[i]])) c++; cc[i] = c; }
    for (size_t i = 0; i < C.size(); i++) col[C[i]] = cc[i] + 100; }
  for (int v = 0; v < n; v++) if (col[v] >= 100) col[v] -= 100;
  for (int v = 0; v < n; v++) for (int w : nb[v]) if (v < w && col[v] == col[w]) bad++;
  printf("     max g = %.4f; steps %ld; conflicts %ld; uncoloured components: %ld, largest %ld, mean size seen from a vertex %.1f, with a cycle %ld; improper edges at the end: %ld of %ld\n", gmax, steps, conflicts, comps, maxc, sum2 / max(1.0, sum1), cyc, bad, (long)n * d / 2);
}
