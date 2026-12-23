// Curated by Paata Ivanisvili
// Floating-point exploration: the largest solution x(t) and the spectral radius of DG(x(t),t).
// usage: explore d q N [t0 t1]
#include "criterion.hpp"
int main(int argc, char** argv) {
  int d = std::atoi(argv[1]), q = std::atoi(argv[2]), N = std::atoi(argv[3]);
  auto c = thresholds(d);
  Model<double> M(d, c, d == 7 ? "constants_7.txt" : "constants_10.txt");
  std::printf("d=%d q=%d J=%d  P(o in F)=%.6f  P_J=%.3e  min sigma=%.4f\n", d, q, M.J, M.root1, M.P[M.J], *std::min_element(M.si.begin() + 1, M.si.end()));
  int off = 0; for (char o : M.on) off += !o; std::printf("removed classes: %d of %d\n", off, M.K);
  std::vector<double> x(M.K, 1.0), v(M.K, 1.0);
  double best = 0, tb = 0;
  for (int i = 0; i <= N; i++) {
    double t = i == 0 ? 0.0 : (argc > 5 ? std::atof(argv[4]) + (std::atof(argv[5]) - std::atof(argv[4])) * i / N : double(i) / N * 0.999), om = 1 - t; int it = 0;
    for (; it < 200000; it++) { auto y = Gmap(M, q, x, om); double e = 0; for (int k = 0; k < M.K; k++) e = std::max(e, std::fabs(y[k] - x[k])); x = y; if (e < 1e-13) break; }
    double rho = 0;
    for (int r = 0; r < 60; r++) { auto w = DGv(M, q, x, om, v); double mx = 0; for (double a : w) mx = std::max(mx, a); rho = mx; if (mx == 0) break; for (int k = 0; k < M.K; k++) v[k] = 0.5 * (v[k] + w[k] / mx) ; double mv = *std::max_element(v.begin(), v.end()); for (double& a : v) a /= mv; }
    double lo = 1e9, hi = 0; auto w = DGv(M, q, x, om, v); for (int k = 0; k < M.K; k++) if (M.on[k] && v[k] > 1e-12) { lo = std::min(lo, w[k] / v[k]); hi = std::max(hi, w[k] / v[k]); }
    if (hi > best) { best = hi; tb = t; }
    if (i % std::max(1, N / 40) == 0) std::printf("t=%.4f  iter=%6d  x_L=%.6f  min x=%.6f  max x=%.6f  rho in [%.5f,%.5f]\n", t, it, x[M.K-1], *std::min_element(x.begin(), x.end()), *std::max_element(x.begin(), x.end()), lo, hi);
    for (double& a : v) a = std::max(a, 1e-6);
  }
  std::printf("largest upper bound for rho: %.6f at t=%.5f\n", best, tb);
}
