// Audit A, test 7: the one-step factor in Proposition 7. For the barrier F = MF + lam (h <= F <= h + delta/4) and r = kappa*delta/lam,
//   factor(c) = sum_u nu_u c_new(u)^r / sum_u nu_u c(u)^r,  c_new(u) = (y_u - lam)_+,  y_u = M(F+c)(u) - MF(u),
// where only u with y_u >= delta/8 are counted. The proof gives factor <= 2 e^{-kappa} C_5 (6 kappa)^{|p-2|}, uniformly in n, r, F, c.
// Here c(u) = delta*exp(-x_u/r) (so c^r = delta^r e^{-x_u}) and the factor is maximised by hill climbing over c and over the instance.
// g++ -O2 -march=native -o a7 a7_onestep.cpp ; nice -n 10 ./a7 p kappa secs n1 n2 ...
#include "relax.hpp"
#include <ctime>
std::mt19937_64 rng(4242);
double U(double a = 0, double b = 1) { return a + (b - a) * std::uniform_real_distribution<double>(0, 1)(rng); }
int R(int a, int b) { return std::uniform_int_distribution<int>(a, b)(rng); }
int main(int argc, char **argv) {
  double p = atof(argv[1]), kap = atof(argv[2]), secs = atof(argv[3]);
  for (int a = 4; a < argc; a++) {
    int n = atoi(argv[a]); clock_t t0 = clock(); double best = -1e300, bestr = 0; int inst = 0; double rmin = 1e300, rmax = 0;
    while (double(clock() - t0) / CLOCKS_PER_SEC < secs) {
      Graph g(n); double q = U(.15, 1); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (U() < q || (j == i + 1 && U() < .7)) g.edge(i, j);
      for (int u = 0; u < n; u++) if (U() < .35) g.bd[u].push_back({U() < .5 ? (double)R(0, 1) : U(), U() < .7 ? 1.0 : std::floor(std::exp(U(0, 14)))});
      vector<char> seen(n, 0); vector<int> st; for (int u = 0; u < n; u++) if (!g.bd[u].empty()) { seen[u] = 1; st.push_back(u); }
      while (!st.empty()) { int u = st.back(); st.pop_back(); for (int v : g.nb[u]) if (!seen[v]) { seen[v] = 1; st.push_back(v); } }
      bool ok = true; for (int u = 0; u < n; u++) ok &= seen[u]; if (!ok) continue;
      vector<double> h(n, .5); if (solve_barrier(g, p, 0, h, 300, 1e-13) > 1e-11) continue;
      double delta = U() < .5 ? 1.0 : std::exp(U(std::log(1e-3), 0));
      // largest lam (bisection in log) with F <= h + delta/4
      double lo = std::log(1e-9), hi = std::log(delta); vector<double> F, Fb; double lam = 0; bool fail = false;
      for (int k = 0; k < 18; k++) { double m = .5 * (lo + hi), l = std::exp(m); F = Fb.empty() ? h : Fb; for (auto &x : F) x += l; if (solve_barrier(g, p, l, F, 300, 1e-13) > 1e-6 * l) { hi = m; if (k > 12 && lam == 0) fail = true; continue; }
        double w = 0; for (int u = 0; u < n; u++) w = std::max(w, F[u] - h[u]); if (w <= delta / 4) { lo = m; lam = l; Fb = F; } else hi = m; }
      if (fail || lam == 0) continue;
      F = Fb; double r = kap * delta / lam; if (r > 1e8) continue; inst++; rmin = std::min(rmin, r); rmax = std::max(rmax, r);
      vector<double> M(n), ln(n, 0.0), mF(n); vector<int> o(n);
      for (int u = 0; u < n; u++) { o[u] = u; mF[u] = pmean(g, F, u, p); M[u] = 0; for (int v : g.nb[u]) M[u] += std::pow(std::fabs(F[u] - F[v]) + lam, p - 2); for (auto &b : g.bd[u]) M[u] += b.second * std::pow(std::fabs(F[u] - b.first) + lam, p - 2); }
      std::sort(o.begin(), o.end(), [&](int x, int y) { return M[x] < M[y]; });
      for (int i = 0; i + 1 < n; i++) ln[o[i + 1]] = ln[o[i]] + std::min(std::log(M[o[i + 1]] / M[o[i]]), std::log((double)n));
      auto fac = [&](const vector<double> &x) {
        vector<double> G(n); double den = -1e300, num = -1e300; auto lse = [](double a, double b) { double m = std::max(a, b); return m + std::log1p(std::exp(-std::fabs(a - b))); };
        for (int u = 0; u < n; u++) { G[u] = F[u] + delta * std::exp(-x[u] / r); den = lse(den, ln[u] - x[u]); }
        for (int u = 0; u < n; u++) { double y = pmean(g, G, u, p) - mF[u]; if (y < delta / 8) continue; double z = y - lam; if (z <= 0) continue; num = lse(num, ln[u] + r * std::log(z / delta)); }
        return num - den; };
      for (int rs = 0; rs < 6; rs++) {
        vector<double> x(n); for (auto &t : x) t = U() < .3 ? 0 : std::exp(U(-3, std::log(3 * r + 1))); double v = fac(x); int stall = 0;
        while (stall < 150) { auto y = x; int k = R(0, n - 1); double z = U(); y[k] = z < .2 ? 0 : z < .6 ? std::max(0.0, y[k] + U(-1, 1) * 3) : z < .9 ? y[k] * std::exp(U(-1, 1)) : std::exp(U(-3, std::log(3 * r + 1))); double w = fac(y); if (w > v) { stall = w > v + 1e-3 ? 0 : stall + 1; v = w; x = y; } else stall++; }
        if (v > best) { best = v; bestr = r; }
      }
    }
    printf("p=%.2f kappa=%g n=%2d: sup of the one-step factor found %.3e  (log %.2f, -kappa=%.0f; at r=%.0f; instances %d, r from %.0f to %.0f)\n", p, kap, n, std::exp(best), best, -kap, bestr, inst, rmin, rmax); fflush(stdout);
  }
}
