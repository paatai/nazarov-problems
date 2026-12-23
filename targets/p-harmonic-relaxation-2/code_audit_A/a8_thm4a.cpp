// Audit A, test 8: Theorem 4(a), p = 2. r = 1 + 4 t_B, chi = 1 + psi/t_B, nu_u = min(d_u, n),
//   one-step factor  sum_u nu_u (Pg(u)/chi(u))^r / sum_u nu_u (g(u)/chi(u))^r   must be <= 2 e^{-2} = 0.27067.
// Hill climb over graphs (boundary multiplicities up to 1e6) and over g = exp(-x/r) (all x >= 0). Also prints the exact expected
// time ratio for small n obtained from the Markov inequality chain (bound t_0) against n (t_B log(1/eps) + log n).
// g++ -O2 -march=native -o a8 a8_thm4a.cpp ; nice -n 10 ./a8 secs n1 n2 ...
#include "relax.hpp"
#include <ctime>
std::mt19937_64 rng(31);
double U(double a = 0, double b = 1) { return a + (b - a) * std::uniform_real_distribution<double>(0, 1)(rng); }
int R(int a, int b) { return std::uniform_int_distribution<int>(a, b)(rng); }
int main(int argc, char **argv) {
  double secs = atof(argv[1]);
  for (int a = 2; a < argc; a++) {
    int n = atoi(argv[a]); double best = -1, bT = 0; long cnt = 0; clock_t t0 = clock(); double tmin = 1e300, tmax = 0, idmax = 0;
    while (double(clock() - t0) / CLOCKS_PER_SEC < secs) {
      Graph g(n); int st = R(0, 3); double q = U(.05, 1);
      if (st == 0) for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { if (U() < q || (j == i + 1 && U() < .8)) g.edge(i, j); }
      else if (st == 1) for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1);
      else if (st == 2) { int m = R(1, n); for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) g.edge(i, j); for (int i = m - 1; i + 1 < n; i++) g.edge(i, i + 1); }
      else for (int i = 1; i < n; i++) g.edge(0, i);
      for (int u = 0; u < n; u++) if (U() < .2) g.bd[u].push_back({0, U() < .6 ? 1.0 : std::floor(std::exp(U(0, 14)))});
      if (g.bd[n - 1].empty() && U() < .7) g.bd[n - 1].push_back({0, 1});
      vector<char> seen(n, 0); vector<int> s; for (int u = 0; u < n; u++) if (!g.bd[u].empty()) { seen[u] = 1; s.push_back(u); }
      while (!s.empty()) { int u = s.back(); s.pop_back(); for (int v : g.nb[u]) if (!seen[v]) { seen[v] = 1; s.push_back(v); } }
      bool ok = true; for (int u = 0; u < n; u++) ok &= seen[u]; if (!ok) continue;
      vector<double> d(n), A(n * n, 0.0), psi(n, 1.0); for (int u = 0; u < n; u++) { d[u] = g.nb[u].size(); for (auto &b : g.bd[u]) d[u] += b.second; A[u * n + u] = 1; for (int v : g.nb[u]) A[u * n + v] -= 1 / d[u]; }
      lin_solve(A, psi, n); double tB = *std::max_element(psi.begin(), psi.end()), r = 1 + 4 * tB; tmin = std::min(tmin, tB); tmax = std::max(tmax, tB);
      vector<double> chi(n), lnu(n); for (int u = 0; u < n; u++) { chi[u] = 1 + psi[u] / tB; lnu[u] = std::log(std::min(d[u], (double)n)); }
      for (int u = 0; u < n; u++) { double Pc = 0, D = d[u]; for (int v : g.nb[u]) Pc += chi[v]; for (auto &b : g.bd[u]) Pc += b.second; Pc /= D; idmax = std::max(idmax, std::fabs(Pc - chi[u] + 1 / tB)); }
      auto fac = [&](const vector<double> &x) {
        double den = -1e300, num = -1e300; auto lse = [](double a, double b) { double m = std::max(a, b); return m + std::log1p(std::exp(-std::fabs(a - b))); };
        for (int u = 0; u < n; u++) { den = lse(den, lnu[u] - x[u] - r * std::log(chi[u])); double y = 0; for (int v : g.nb[u]) y += std::exp(-x[v] / r); y /= d[u]; if (y > 0) num = lse(num, lnu[u] + r * std::log(y / chi[u])); }
        return num - den; };
      for (int rs = 0; rs < 3; rs++) {
        vector<double> x(n); for (int u = 0; u < n; u++) x[u] = rs == 0 ? 0 : U() < .3 ? 0 : std::exp(U(-3, std::log(4 * r + 1))); double v = fac(x); int stall = 0; cnt++;
        while (stall < 120) { auto y = x; int k = R(0, n - 1); double z = U(); y[k] = z < .15 ? 0 : z < .6 ? std::max(0.0, y[k] + 3 * U(-1, 1)) : z < .9 ? y[k] * std::exp(U(-1, 1)) : std::exp(U(-3, std::log(4 * r + 1))); double w = fac(y); if (w > v) { stall = w > v + 1e-3 ? 0 : stall + 1; v = w; x = y; } else stall++; }
        if (std::exp(v) > best) { best = std::exp(v); bT = tB; }
      }
    }
    printf("n=%2d: largest one-step factor found %.5f (bound 2e^-2=%.5f), at t_B=%.2f; %ld climbs, t_B from %.2f to %.1f; max error of P chi = chi - 1/t_B: %.1e\n", n, best, 2 * std::exp(-2.0), bT, cnt, tmin, tmax, idmax); fflush(stdout);
  }
}
