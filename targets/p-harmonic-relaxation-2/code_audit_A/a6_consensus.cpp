// Audit A, test 6: Theorem 6 (no boundary). Mean of T_p(eps) = min{t: osc f_t <= eps}, against n^beta log(1/eps).
// Initial profile: 0 on one half, 1 on the other half (order of the vertices of the family).
// g++ -O2 -march=native -o a6 a6_consensus.cpp ; nice -n 10 ./a6 p family secs n1 n2 ...
#include "relax.hpp"
#include <ctime>
std::mt19937_64 rng(77);
static double now() { return double(clock()) / CLOCKS_PER_SEC; }
Graph make(const std::string &fam, int n) {
  Graph g(n); auto clique = [&](int a, int b) { for (int i = a; i < b; i++) for (int j = i + 1; j < b; j++) g.edge(i, j); };
  if (fam == "path") for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1);
  else if (fam == "cycle") { for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1); if (n > 2) g.edge(n - 1, 0); }
  else if (fam == "K") clique(0, n);
  else if (fam == "star") for (int i = 1; i < n; i++) g.edge(0, i);
  else if (fam == "barbell") { int m = std::max(1, n / 3); clique(0, m); for (int i = m - 1; i < n - m; i++) if (i + 1 < n) g.edge(i, i + 1); clique(n - m, n); }
  else { fprintf(stderr, "?\n"); exit(1); }
  return g;
}
int main(int argc, char **argv) {
  double p = atof(argv[1]); std::string fam = argv[2]; double secs = atof(argv[3]); double beta = std::max(3.0, 2 * p / (p - 1));
  vector<double> eps = {0.5, 0.1, 1e-2, 1e-3};
  for (int a = 4; a < argc; a++) {
    int n = atoi(argv[a]); Graph g = make(fam, n); vector<double> mean(eps.size(), 0); int runs = 0; double t0 = now(); bool trunc = false;
    for (;; runs++) {
      if (runs > 0 && (now() - t0) * (runs + 1) / runs > secs) break; if (runs >= 1000) break;
      vector<double> f(n); for (int i = 0; i < n; i++) f[i] = i < n / 2 ? 0.0 : 1.0; unsigned long long t = 0; size_t k = 0; double mx = 1, mn = 0;
      while (k < eps.size()) {
        int u = rng() % n; t++; double old = f[u]; f[u] = pmean(g, f, u, p);
        if (old == mx || old == mn) { mx = *std::max_element(f.begin(), f.end()); mn = *std::min_element(f.begin(), f.end()); }
        while (k < eps.size() && mx - mn <= eps[k]) { mean[k] += t; k++; }
        if ((t & 0xffff) == 0 && now() - t0 > 6 * secs) { trunc = true; break; }
      }
      if (trunc) break;
    }
    if (runs == 0) { printf("p=%.2f %-8s n=%3d time limit\n", p, fam.c_str(), n); continue; }
    printf("p=%.2f %-8s n=%3d runs=%4d ", p, fam.c_str(), n, runs);
    for (size_t k = 0; k < eps.size(); k++) printf(" | eps=%g ET=%.1f ratio=%.5f", eps[k], mean[k] / runs, mean[k] / runs / (std::pow(n, beta) * std::log(1 / eps[k])));
    printf("\n"); fflush(stdout);
  }
}
