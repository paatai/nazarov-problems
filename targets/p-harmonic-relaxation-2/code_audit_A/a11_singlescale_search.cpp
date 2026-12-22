// Audit A, test 11: direct attack on Proposition 8 / Theorem 5 (single scale). Number of cyclic sweeps needed from h+delta to h+delta/2,
// divided by n^2 D^theta (p >= 2) or by (n^p D)^{1/(p-1)} delta^{-rho} (p < 2); hill climb over graphs, boundary data (several scales),
// multiplicities, delta. A counterexample to the theorem would show up as growth in n.
// g++ -O2 -march=native -o a11 a11_singlescale_search.cpp ; nice -n 10 ./a11 p seconds_per_n n1 n2 ...
#include "relax.hpp"
#include <ctime>
std::mt19937_64 rng(12345);
double U(double a = 0, double b = 1) { return a + (b - a) * std::uniform_real_distribution<double>(0, 1)(rng); }
int R(int a, int b) { return std::uniform_int_distribution<int>(a, b)(rng); }

struct State { int n; vector<char> A; vector<vector<pair<double,double>>> bd; double llam; };
bool ok(const State &s) {
  int n = s.n; vector<char> seen(n, 0); vector<int> st;
  for (int u = 0; u < n; u++) if (!s.bd[u].empty()) { seen[u] = 1; st.push_back(u); }
  while (!st.empty()) { int u = st.back(); st.pop_back(); for (int v = 0; v < n; v++) if (s.A[u * n + v] && !seen[v]) { seen[v] = 1; st.push_back(v); } }
  for (int u = 0; u < n; u++) if (!seen[u]) return false;
  return true;
}
double bval() { double k = U(); if (k < .3) return 0; if (k < .5) return 1; if (k < .75) return U(); double x = std::exp(U(std::log(1e-6), 0)); return U() < .5 ? x : 1 - x; }
double bmult() { return U() < .7 ? 1 : std::floor(std::exp(U(0, std::log(1e9)))); }

double eval(const State &s, double p, double &out) {
  int n = s.n; Graph g(n);
  for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (s.A[u * n + v]) g.edge(u, v);
  g.bd = s.bd; double delta = std::min(1.0, std::exp(s.llam) * 3.4); if (p < 2) delta = std::max(delta, 0.01);
  vector<double> h(n, 0.5); double r0 = solve_barrier(g, p, 0.0, h, 200, 1e-12);
  if (r0 > 1e-6 * delta) { out = -1; return -1; }
  double th = p >= 2 ? std::max(0.0, (3 - p) / (p - 1)) : 0, nn = n;
  double unit = p >= 2 ? nn * nn * std::pow(g.D(), th) : std::pow(std::pow(nn, p) * g.D(), 1 / (p - 1)) * std::pow(delta, -(2 - p) / (p - 1));
  vector<double> f = h; for (auto &x : f) x += delta;
  long cap = (long)(40 * unit) + 10; double maxupd = 3e5; long k = 0;
  for (; k < cap && k * nn < maxupd; k++) { double m = 0; for (int u = 0; u < n; u++) m = std::max(m, f[u] - h[u]); if (m <= delta / 2) break; for (int u = 0; u < n; u++) f[u] = pmean(g, f, u, p); }
  out = k / unit; return out;
}
State fam(int n, int k, double p) {
  State s; s.n = n; s.A.assign(n * n, 0); s.bd.assign(n, {});
  auto E = [&](int u, int v) { if (u != v) s.A[u * n + v] = s.A[v * n + u] = 1; };
  if (k == 0) { for (int i = 0; i + 1 < n; i++) E(i, i + 1); s.bd[0].push_back({bval(), 1}); if (U() < .5) s.bd[n - 1].push_back({bval(), 1}); }
  else if (k == 1) { int m = std::max(1, (int)(n * U(.2, .7))); for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) E(i, j); for (int i = m - 1; i + 1 < n; i++) E(i, i + 1); s.bd[n - 1].push_back({0, 1}); if (U() < .5) s.bd[0].push_back({bval(), 1}); }
  else if (k == 2) { // path with ends 0 and 1, clique hung in the middle
    int m = std::max(1, (int)(n * U(.2, .7))), L = n - m; if (L < 1) { L = 1; m = n - 1; }
    for (int i = 0; i + 1 < L; i++) E(i, i + 1); s.bd[0].push_back({0, 1}); s.bd[L - 1].push_back({1, 1});
    int c = L / 2; for (int i = L; i < n; i++) { E(i, c); for (int j = i + 1; j < n; j++) E(i, j); } }
  else if (k == 3) { double q = U(.1, .9); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (U() < q) E(i, j); for (int i = 0; i + 1 < n; i++) if (U() < .7) E(i, i + 1); for (int i = 0; i < n; i++) if (U() < .3) s.bd[i].push_back({bval(), bmult()}); }
  else { // layered graph (accordion)
    int w = std::max(1, R(1, std::max(1, n / 4))); for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (std::abs(i / w - j / w) == 1) E(i, j); s.bd[0].push_back({0, 1}); s.bd[n - 1].push_back({bval(), bmult()}); }
  s.llam = U(std::log(p < 2 ? 1e-5 : 1e-7), std::log(0.3));
  return s;
}
int main(int argc, char **argv) {
  double p = atof(argv[1]), secs = atof(argv[2]);
  for (int a = 3; a < argc; a++) {
    int n = atoi(argv[a]); double best = -1; State bs; clock_t t0 = clock(); long ev = 0, fail = 0; double bf[5] = {-1, -1, -1, -1, -1};
    while (double(clock() - t0) / CLOCKS_PER_SEC < secs) {
      int k = R(0, 4); State s = fam(n, k, p); if (!ok(s)) continue;
      double v, o; v = eval(s, p, o); ev++; if (v < 0) { fail++; }
      int stall = 0;
      while (stall < 150 && double(clock() - t0) / CLOCKS_PER_SEC < secs) {
        State q = s; int mv = R(0, 6), u = R(0, n - 1), w = R(0, n - 1);
        if (mv <= 1 && u != w) q.A[u * n + w] = q.A[w * n + u] = !q.A[u * n + w];
        else if (mv == 2) q.bd[u].push_back({bval(), bmult()});
        else if (mv == 3) { if (q.bd[u].empty()) continue; q.bd[u].erase(q.bd[u].begin() + R(0, q.bd[u].size() - 1)); }
        else if (mv == 4) { if (q.bd[u].empty()) continue; auto &b = q.bd[u][R(0, q.bd[u].size() - 1)]; b.first = std::min(1.0, std::max(0.0, U() < .5 ? bval() : b.first + .1 * U(-1, 1) * U())); }
        else if (mv == 5) { if (q.bd[u].empty()) continue; auto &b = q.bd[u][R(0, q.bd[u].size() - 1)]; b.second = U() < .5 ? 1 : bmult(); }
        else q.llam = std::min(std::log(0.3), std::max(std::log(p < 2 ? 1e-5 : 1e-8), q.llam + 2 * U(-1, 1)));
        if (!ok(q)) continue;
        double o2, vq = eval(q, p, o2); ev++; if (vq < 0) { fail++; stall++; continue; }
        if (vq > v) { if (vq > v * 1.001) stall = 0; s = q; v = vq; } else stall++;
      }
      bf[k] = std::max(bf[k], v);
      if (v > best) { best = v; bs = s; }
    }
    Graph g(n); for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (bs.A[u * n + v]) g.edge(u, v);
    int nb = 0; double mm = 0; for (auto &b : bs.bd) { nb += b.size(); for (auto &x : b) mm = std::max(mm, x.second); }
    printf("p=%.2f n=%2d  best ratio %.4f  (evals %ld, unsolved %ld)  best D=%.2f lam=%.1e bdry nbrs=%d maxmult=%.0f | by start family path %.3f lollipop %.3f path+clique %.3f random %.3f layered %.3f\n",
           p, n, best, ev, fail, g.D(), std::exp(bs.llam), nb, mm, bf[0], bf[1], bf[2], bf[3], bf[4]);
    fflush(stdout);
  }
}
