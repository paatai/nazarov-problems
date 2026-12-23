// Audit A, test 10: the auditor's optional addition. Path b=v_0,...,v_n, B={b}, f_0 = 1 on I (dynamics the same for every p > 1).
// Claim: for EVERY order of the updates M_{t+s} >= (3/4) M_t with s = floor(n^3/256), M_t = max f_t; hence tau(eps) >= c n^3 log(1/eps), eps <= 1/2.
// Orders: rnd, out (v_1..v_n), in (v_n..v_1), oddeven, greedy (largest decrease), greedyw (largest weighted decrease sin(j theta) s_j), top (greedy near v_n).
// g++ -O2 -o a10 a10_path_any_order.cpp ; ./a10 n1 n2 ...
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <random>
#include <algorithm>
int main(int argc, char **argv) {
  std::mt19937_64 rng(3);
  for (int a = 1; a < argc; a++) for (std::string ord : {"rnd", "out", "in", "oddeven", "greedy", "greedyw", "top"}) {
    int n = atoi(argv[a]); std::vector<double> f(n + 2, 1.0); f[0] = 0; long s = (long)n * n * n / 256; std::vector<double> hist(std::max(1L, s) + 1, 1.0);
    std::vector<double> eps = {0.5, 0.1, 1e-2, 1e-4}; std::vector<double> r; size_t k = 0; long t = 0, viol = 0; double minr = 1;
    auto avg = [&](int j) { return j < n ? .5 * (f[j - 1] + f[j + 1]) : f[n - 1]; };
    while (k < eps.size()) {
      int u = 1;
      if (ord == "rnd") u = 1 + rng() % n; else if (ord == "out") u = 1 + t % n; else if (ord == "in") u = n - t % n; else if (ord == "oddeven") { int i = t % n; int h = (n + 1) / 2; u = i < h ? 2 * i + 1 : 2 * (i - h) + 2; }
      else { double b = -1; for (int j = 1; j <= n; j++) { double v = f[j] - avg(j); if (ord == "greedyw") v *= std::sin(j * M_PI / (2 * n)); if (ord == "top") v *= std::pow(double(j) / n, 3); if (v > b) { b = v; u = j; } } }
      f[u] = avg(u); t++;
      double M = f[n]; for (int j = 1; j < n; j++) M = std::max(M, f[j]);
      if (s >= 1) { if (t >= s) { double q = M / hist[(t - s) % (s + 1)]; minr = std::min(minr, q); if (q < .75) viol++; } hist[t % (s + 1)] = M; }
      while (k < eps.size() && M <= eps[k]) { r.push_back(t / (double(n) * n * n * std::log(1 / eps[k]))); k++; }
    }
    printf("n=%3d %-8s min M_{t+s}/M_t = %.4f (claim >= 0.75, violations %ld) | tau/(n^3 log(1/eps)):", n, ord.c_str(), minr, viol); for (size_t i = 0; i < r.size(); i++) printf(" %g:%.3f", eps[i], r[i]); printf("\n"); fflush(stdout);
  }
}
