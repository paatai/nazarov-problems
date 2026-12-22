// Curated by Paata Ivanisvili
// Interval-arithmetic proof of condition (C) for all t in [0,1).   usage: verify d q [certificate file]
// The whole program runs in rounding mode FE_UPWARD (also the nonrigorous parts, which only propose lo, hi and v).
//
// Mesh 0 = t_0 < t_1 < ... < t_N = 1.  For every cell [t_i,t_{i+1}] we certify with outward rounding:
//   (1) lo_{i+1} <= G(lo_{i+1}, t_{i+1})                 =>  lo_{i+1} <= x(t_{i+1})
//   (2) G(hi_{i+1}, t_{i+1}) <= hi_{i+1},  lo_{i+1} <= hi_{i+1} <= hi_i
//   (3) DG(xi,t) v <= 0.995 v for all xi in [lo_{i+1}, hi_i], t in [t_i,t_{i+1}], with v >= 1.
// x(t) is nonincreasing, hi_0 = 1 >= x(0).  (2) and (3) give x(t_{i+1}) <= hi_{i+1} (comparison argument in the report),
// so x(t) lies in [lo_{i+1}, hi_i] on the cell, and (3) is (C) there.  Last cell: t_N = 1, lo = 0.
#include "criterion.hpp"
#include <chrono>
typedef std::vector<double> V; typedef std::vector<Iv> VI;

int main(int argc, char** argv) {
  int d = std::atoi(argv[1]), q = std::atoi(argv[2]);
  auto c = thresholds(d);
  const char* file = d == 7 ? "constants_7.txt" : "constants_10.txt";
  std::fesetround(FE_UPWARD);
  Model<double> F(d, c, file);
  { volatile double one = 1.0, tiny = 1e-30; if (!(one + tiny > 1.0)) { std::puts("rounding mode is not active"); return 1; } }
  Model<Iv> M(d, c, file);
  const int K = M.K;
  double wmax = 0; int off = 0;
  for (int k = 0; k < K; k++) if (M.on[k]) { if (!(M.H1[k].lo() > 0)) { std::puts("H(1) not certified positive"); return 1; } wmax = std::max(wmax, (M.H1[k].hi() - M.H1[k].lo()) / M.H1[k].lo()); } else off++;
  for (int n = 1; n <= M.J; n++) if (!(M.si[n].lo() > 0)) { std::puts("sigma_n not certified positive"); return 1; }
  std::printf("d=%d q=%d J=%d: all sigma_n > 0; removed classes %d; P(o in F) in [%.15f,%.15f]; max relative width of H(1): %.2e\n", d, q, M.J, off, M.root1.lo(), M.root1.hi(), wmax);

  auto fl = [&](const V& x, double t) { return Gmap(F, q, x, 1 - t); };
  auto dfl = [&](const V& x, double t, const V& v) { return DGv(F, q, x, 1 - t, v); };
  // floating-point approximation of the largest solution, starting from x (nonrigorous, only used to propose lo, hi, v)
  auto solve = [&](V& x, double t) {
    double prev = -1;
    for (int it = 0; it < 20000; it++) {
      V y = fl(x, t); double e = 0; for (int k = 0; k < K; k++) e = std::max(e, std::fabs(y[k] - x[k]));
      double rr = prev > 0 ? e / prev : 0; prev = e;
      if (it % 8 == 7 && rr > 0.05 && rr < 0.995 && e > 1e-11) { for (int k = 0; k < K; k++) x[k] = std::min(1.0, std::max(0.0, y[k] + (y[k] - x[k]) * rr / (1 - rr))); prev = -1; }
      else x = y;
      if (e < 1e-13) return true;
    }
    return false;
  };
  auto vec = [&](V& v, const V& x, double t) {                          // approximate solution of v = 1 + DG v
    double prev = -1;
    for (int it = 0; it < 3000; it++) {
      V w = dfl(x, t, v); double e = 0, mv = 0; for (int k = 0; k < K; k++) { w[k] += 1; e = std::max(e, std::fabs(w[k] - v[k])); mv = std::max(mv, w[k]); }
      double rr = prev > 0 ? e / prev : 0; prev = e;
      if (it % 6 == 5 && rr > 0.05 && rr < 0.995) { for (int k = 0; k < K; k++) v[k] = std::max(1.0, w[k] + (w[k] - v[k]) * rr / (1 - rr)); prev = -1; } else v = w;
      if (e < 0.02) return;
    }
  };

  const double LIMIT = 0.995;
  double t = 0, h = 1e-4, worst = 0, tw = 0, minstep = 1, slack = 1; long cells = 0, fails = 0;
  std::FILE* cert = argc > 3 ? std::fopen(argv[3], "w") : nullptr;
  auto dump = [&](double a, double b, const V& l, const V& r, const V& r1, const V& w) { if (!cert) return; std::fprintf(cert, "%a %a\n", a, b); for (const V* z : {&l, &r, &r1, &w}) { for (double e : *z) std::fprintf(cert, "%a ", e); std::fputc('\n', cert); } };
  V hi(K, 1.0), x(K, 1.0), v(K, 1.0);
  auto start = std::chrono::steady_clock::now();
  for (;;) {
    // last cell [t,1): lo = 0, 1-t in [0,1-t]
    if (t > 0.03) {
      VI box(K); for (int k = 0; k < K; k++) box[k] = Iv(0.0, hi[k]);
      Iv om = Iv(1.0) - Iv(t); om = Iv(0.0, om.hi());
      VI u(K, Iv(1.0)); VI g = DGv(M, q, box, om, u);
      double m = 0; for (int k = 0; k < K; k++) if (M.on[k]) m = std::max(m, g[k].hi());
      if (m <= LIMIT) { cells++; dump(t, 1.0, V(K, 0.0), hi, V(K, 0.0), V(K, 1.0)); worst = std::max(worst, m); std::printf("last cell [%.6f,1): max DG*1 <= %.6f\n", t, m); break; }
    }
    double t1 = t + h; V x1 = x;
    if (!solve(x1, t1)) { std::puts("no convergence"); return 1; }
    vec(v, x1, t1);
    V lo1(K), hi1(K); double eta = 1e-10;
    for (int k = 0; k < K; k++) { lo1[k] = std::max(0.0, x1[k] - eta * v[k]); hi1[k] = std::min(hi[k], std::min(1.0, x1[k] + eta * v[k])); if (!M.on[k]) { lo1[k] = 0; hi1[k] = hi[k]; } }
    Iv om1 = Iv(1.0) - Iv(t1), om = Iv(1.0) - Iv(t, t1);
    bool ok = true; double sl = 1;
    { VI a(K); for (int k = 0; k < K; k++) a[k] = Iv(lo1[k]); VI g = Gmap(M, q, a, om1); for (int k = 0; k < K; k++) if (M.on[k]) { if (!(std::max(0.0, g[k].lo()) >= lo1[k])) ok = false; else if (lo1[k] > 0) sl = std::min(sl, g[k].lo() - lo1[k]); } }
    { VI a(K); for (int k = 0; k < K; k++) a[k] = Iv(hi1[k]); VI g = Gmap(M, q, a, om1); for (int k = 0; k < K; k++) if (M.on[k]) { if (!(std::min(1.0, g[k].hi()) <= hi1[k]) || lo1[k] > hi1[k]) ok = false; else if (hi1[k] < 1 && hi1[k] < hi[k]) sl = std::min(sl, hi1[k] - g[k].hi()); } }
    double m = 0;
    if (ok) {
      VI box(K), u(K); for (int k = 0; k < K; k++) { box[k] = Iv(lo1[k], hi[k]); u[k] = Iv(v[k]); }
      VI g = DGv(M, q, box, om, u);
      for (int k = 0; k < K; k++) if (M.on[k]) { m = std::max(m, g[k].hi() / v[k]); if (!(g[k].hi() < LIMIT * v[k])) ok = false; }
    }
    if (!ok) { fails++; h *= 0.5; if (h < 1e-10) { std::printf("FAILED near t=%.10f\n", t); return 1; } continue; }
    if (m > worst) { worst = m; tw = t; }
    slack = std::min(slack, sl); dump(t, t1, lo1, hi, hi1, v);
    cells++; minstep = std::min(minstep, h);
    if (cells % 200 == 0) { std::printf("cell %6ld  t=%.8f  h=%.2e  x_L=%.6f  max v=%.1f  max (DG v)/v <= %.6f\n", cells, t1, h, x1[K-1], *std::max_element(v.begin(), v.end()), m); std::fflush(stdout); }
    t = t1; x = x1; hi = hi1;
    if (m < 0.99) h *= 1.1;
  }
  double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count();
  if (std::fegetround() != FE_UPWARD) { std::puts("rounding mode changed"); return 1; }
  if (cert) std::fclose(cert);
  std::printf("smallest slack in (1) and (2): %.2e\n", slack);
  std::printf("CERTIFIED: (C) holds for all t in [0,1), d=%d, q=%d.  cells=%ld, rejected trials=%ld, smallest step=%.2e, largest certified ratio=%.6f (cell at t=%.6f), %.0f s\n", d, q, cells, fails, minstep, worst, tw, sec);
  return 0;
}
