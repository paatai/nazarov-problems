// Audit A, test 4: exact simulation of the asynchronous dynamics (uniform interior vertex, exact l^p-mean) and of cyclic order.
// Reports the mean of tau(eps) for f_0 = 1 on I (worst case from above by monotonicity) and f_0 = 0 on I, against
//   Theorem 1 (n^beta log(1/eps)), Theorem 1' (n^3 D^theta log(1/eps)), Theorem 2 (n^beta eps^-rho), Theorem 4 (p=2).
// g++ -O2 -march=native -o a4 a4_simulate.cpp ; nice -n 10 ./a4 p mode family secs n1 n2 ...   (mode: r = random, c = cyclic)
#include "relax.hpp"
#include <ctime>
#include <cstring>
std::mt19937_64 rng(2026);
static double now() { return double(clock()) / CLOCKS_PER_SEC; }

Graph make(const std::string &fam, int n) {
  Graph g(n);
  auto clique = [&](int a, int b) { for (int i = a; i < b; i++) for (int j = i + 1; j < b; j++) g.edge(i, j); };
  if (fam == "path1") { for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1); g.bd[0].push_back({0, 1}); }
  else if (fam == "path01") { for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1); g.bd[0].push_back({0, 1}); g.bd[n - 1].push_back({1, 1}); }
  else if (fam == "lolli") { int m = std::max(1, n / 2); clique(0, m); for (int i = m - 1; i + 1 < n; i++) g.edge(i, i + 1); g.bd[n - 1].push_back({0, 1}); }
  else if (fam == "lolli01") { int m = std::max(1, n / 2); clique(0, m); for (int i = m - 1; i + 1 < n; i++) g.edge(i, i + 1); g.bd[n - 1].push_back({0, 1}); g.bd[0].push_back({1, 1}); }
  else if (fam == "pathclique01") { int m = std::max(1, n / 2), L = n - m; for (int i = 0; i + 1 < L; i++) g.edge(i, i + 1); g.bd[0].push_back({0, 1}); g.bd[L - 1].push_back({1, 1}); clique(L, n); for (int i = L; i < n; i++) g.edge(i, L / 2); }
  else if (fam == "starB") { for (int i = 0; i < n; i++) g.bd[i].push_back({0, 1}); }
  else if (fam == "starI") { for (int i = 1; i < n; i++) g.edge(0, i); g.bd[0].push_back({0, 1}); }
  else if (fam == "K1b") { clique(0, n); g.bd[0].push_back({0, 1}); }
  else if (fam == "Kallb") { clique(0, n); for (int i = 0; i < n; i++) g.bd[i].push_back({0, 1}); }
  else if (fam == "K01") { clique(0, n); for (int i = 0; i < n; i++) { g.bd[i].push_back({0, 1}); g.bd[i].push_back({1, 1}); } }
  else if (fam == "Khuge") { clique(0, n); for (int i = 0; i < n; i++) { g.bd[i].push_back({0, 1e6}); g.bd[i].push_back({1, 1e6}); } }
  else if (fam == "Kskew") { clique(0, n); for (int i = 0; i < n; i++) { g.bd[i].push_back({0, i % 2 ? 1e6 : 1}); g.bd[i].push_back({1, i % 2 ? 1 : 1e4}); } }
  else if (fam == "pathhuge") { for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1); g.bd[0].push_back({0, 1e6}); g.bd[0].push_back({0.5, 1e6}); g.bd[n - 1].push_back({1, 1}); }
  else if (fam == "acc") { int w = std::max(1, (int)std::floor(std::sqrt((double)n) / 1.0)); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (j / w - i / w == 1) g.edge(i, j); g.bd[0].push_back({0, 1}); }
  else { fprintf(stderr, "unknown family\n"); exit(1); }
  return g;
}
double hit_time(const Graph &g) { // max_u E_u[H_B], simple random walk
  int n = g.n; vector<double> A(n * n, 0.0), b(n, 1.0);
  for (int u = 0; u < n; u++) { double d = g.nb[u].size(); for (auto &x : g.bd[u]) d += x.second; A[u * n + u] = 1; for (int v : g.nb[u]) A[u * n + v] -= 1 / d; }
  lin_solve(A, b, n); return *std::max_element(b.begin(), b.end());
}
int main(int argc, char **argv) {
  double p = atof(argv[1]); bool cyc = argv[2][0] == 'c'; std::string fam = argv[3]; double secs = atof(argv[4]);
  vector<double> eps = {0.99, 0.9, 0.5, 0.25, 0.1, 1e-2, 1e-3, 1e-4};
  if (const char *e = getenv("EPS")) { eps.clear(); char *c = strdup(e), *q = strtok(c, ","); while (q) { eps.push_back(atof(q)); q = strtok(nullptr, ","); } }
  double beta = std::max(3.0, 2 * p / (p - 1)), th = p >= 2 ? std::max(0.0, (3 - p) / (p - 1)) : 1 / (p - 1), rho = p < 2 ? (2 - p) / (p - 1) : 0;
  for (int a = 5; a < argc; a++) {
    int n = atoi(argv[a]); Graph g = make(fam, n); vector<double> h(n, 0.5);
    double res = solve_barrier(g, p, 0.0, h, 400, 1e-13);
    double D = g.D(), tB = p == 2 ? hit_time(g) : 0;
    vector<double> mean(eps.size(), 0), m0(eps.size(), 0); int runs = 0; double t0 = now(); bool trunc = false;
    for (;; runs++) {
      if (runs > 0 && (now() - t0) * (runs + 1) / runs > secs) break;
      if (runs >= (cyc ? 1 : 400)) break;
      for (int side = 0; side < 2; side++) {
        vector<double> f(n, side == 0 ? 1.0 : 0.0); size_t k = 0; long cnt = 0; unsigned long long t = 0;
        double hm = *std::max_element(h.begin(), h.end()), hi = *std::min_element(h.begin(), h.end());
        if (side == 1 && hm < 1e-9) { continue; } if (side == 0 && hi > 1 - 1e-9) continue;
        auto recount = [&]() { cnt = 0; for (int v = 0; v < n; v++) cnt += std::fabs(f[v] - h[v]) > eps[k]; };
        recount();
        auto &M = side == 0 ? mean : m0;
        while (k < eps.size() && cnt == 0) { M[k] += 0; k++; if (k < eps.size()) recount(); }
        while (k < eps.size()) {
          int u = cyc ? (int)(t % n) : (int)(rng() % n); t++;
          double y = pmean(g, f, u, p); cnt += (std::fabs(y - h[u]) > eps[k]) - (std::fabs(f[u] - h[u]) > eps[k]); f[u] = y;
          while (k < eps.size() && cnt == 0) { M[k] += t; k++; if (k < eps.size()) recount(); }
          if ((t & 0xffff) == 0 && now() - t0 > 6 * secs) { trunc = true; break; }
        }
        if (trunc) break;
      }
      if (trunc) break;
    }
    if (trunc && runs == 0) { printf("p=%.2f %s %-12s n=%3d  time limit\n", p, cyc ? "cyc" : "rnd", fam.c_str(), n); continue; }
    printf("p=%.2f %s %-12s n=%3d D=%.1f runs=%d hres=%.0e%s\n", p, cyc ? "cyc" : "rnd", fam.c_str(), n, D, runs, res, p == 2 ? (" tB=" + std::to_string(tB)).c_str() : "");
    for (size_t k = 0; k < eps.size(); k++) {
      double E = std::max(mean[k], m0[k]) / runs, L = std::log(1 / eps[k]);
      double r1 = p >= 2 ? E / (std::pow(n, beta) * L) : E / (std::pow(n, beta) * std::pow(eps[k], -rho));
      double r2 = p >= 2 ? E / (std::pow(n, 3) * std::pow(D, th) * L) : E / (std::pow(n, (2 * p - 1) / (p - 1)) * std::pow(D, 1 / (p - 1)) * std::pow(eps[k], -rho));
      printf("    eps=%-7g E tau=%12.1f  ratio T1/T2=%.5f  refined=%.5f", eps[k], E, r1, r2);
      if (p == 2) printf("   T4a: %.4f   T4b: %.4f", E / (n * (tB * L + std::log((double)n))), E / (n * (tB + std::log((double)n))));
      printf("\n");
    }
    fflush(stdout);
  }
}
