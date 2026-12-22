// Curated by Paata Ivanisvili
// Tests of the pair and kernel estimates of constructor_A.md, second folder (evidence only).
// (1) Lemma 5.2: p = E_sigma[ g 1_A (|xi'|+|xi*'|-|xi|-|xi*|) ], A: z(v'), z(v*') in D_n; the claim (i) is
//     p >= g^2/4 - C (xi^2+xi*^2) if min(|v|,|v*|) <= N/50.  Printed: sup of (g^2/4-p)/(xi^2+xi*^2) over random pairs, and
//     for all pairs sup of (-p)/(g(|xi|+|xi*|)) (claim (ii): <= 1).
// (2) (2.6):  g E[ |v'|^2/|xi'| e^{-tau|v'|/(2|xi'|)} ] / (E K(tau)),  K = (1+log_+(1/tau)) e^{-tau/4}.
// (3) 9.3:    g E[ 1/|xi'| e^{-tau|v'|/(2|xi'|)} ] / K_0(tau),  K_0 = (1+tau^{-1/2}) e^{-tau/4}.
// (4) (3.3):  P(A^c) - (8 eta/r + 2/N^2 + 2 lambda^2)  <= 0.
// sigma is integrated on a product grid: sigma_1 (graded near xi'=0) and the azimuth.
#include <cstdio>
#include <cmath>
#include <random>
#include <vector>
#include <algorithm>
using namespace std;
mt19937_64 R(7); uniform_real_distribution<double> U(0, 1); normal_distribution<double> G(0, 1);
struct V3 { double a, b, c; };
static double nr(V3 v) { return sqrt(v.a * v.a + v.b * v.b + v.c * v.c); }
template <class F> double avg(V3 v, V3 w, F f, int NT, int NP) { // mean over sigma of f(xi', |v'|^2, xi*', |v*'|^2), xi' uniform; graded at xi'=0
  double g = nr({v.a - w.a, v.b - w.b, v.c - w.c}), r = g / 2, m = (v.a + w.a) / 2, Vb = (v.b + w.b) / 2, Vc = (v.c + w.c) / 2, Vp = sqrt(Vb * Vb + Vc * Vc), S = nr(v) * nr(v) + nr(w) * nr(w);
  vector<double> e; double lo = m - r, hi = m + r; e.push_back(lo); e.push_back(hi);
  auto add = [&](double x) { if (x > lo && x < hi) e.push_back(x); };
  for (int i = 0; i <= NT; i++) add(lo + (hi - lo) * i / NT); for (double q = 1e-9; q < 1; q *= 1.25) { add(q * r); add(-q * r); add(2 * m - q * r); add(2 * m + q * r); add(lo + q * r); add(hi - q * r); } add(0); add(2 * m);
  sort(e.begin(), e.end()); double s = 0;
  for (size_t i = 0; i + 1 < e.size(); i++) { double t = (e[i] + e[i + 1]) / 2, d = e[i + 1] - e[i]; if (d <= 0) continue; double c = (t - m) / r, sn = sqrt(max(0.0, 1 - c * c)), q = 0;
    for (int k = 0; k < NP; k++) { double ph = M_PI * (k + 0.5) / NP; double x = 2 * r * (m * c + Vp * sn * cos(ph)); q += f(t, max(S / 2 + x, t * t), 2 * m - t, max(S / 2 - x, (2 * m - t) * (2 * m - t))); }
    s += d * q / NP; }
  return s / (2 * r); }
static V3 rnd(double N, double eta, int mode) { for (;;) { double x = G(R), y = G(R), z = G(R), n = sqrt(x * x + y * y + z * z), rr = mode == 0 ? N * cbrt(U(R)) : mode == 1 ? N * (1 - pow(10, -4 * U(R))) : pow(10, log10(2 * eta) + (log10(N) - log10(2 * eta)) * U(R));
    V3 v{rr * x / n, rr * y / n, rr * z / n}; if (mode >= 2 && U(R) < 0.5) v.a = (v.a > 0 ? 1 : -1) * eta * pow(10, 1.5 * U(R)); if (fabs(v.a) >= eta && v.b * v.b + v.c * v.c >= eta * eta && nr(v) <= N) return v; } }
int main() {
  printf("(1),(4): n, sup (g^2/4-p)/(xi^2+xi*^2) for min<=N/50, sup (-p)/(g(|xi|+|xi*|)), sup of P(A^c) minus the bound (3.3)\n");
  for (double n : {100., 1000., 10000.}) { double N = n, eta = 1 / n, s1 = -1e9, s2 = -1e9, s4 = -1e9;
    for (int it = 0; it < 6000; it++) { V3 v = rnd(N, eta, R() % 4), w = rnd(N, eta, R() % 4); if (U(R) < 0.3) { double q = pow(10, -3 * U(R)); w = {v.a * (1 + q * G(R)), v.b * (1 + q * G(R)), v.c * (1 + q * G(R))}; if (fabs(w.a) < eta || w.b * w.b + w.c * w.c < eta * eta || nr(w) > N) continue; }
      double g = nr({v.a - w.a, v.b - w.b, v.c - w.c}), x = fabs(v.a) + fabs(w.a), q2 = v.a * v.a + w.a * w.a, mn = min(nr(v), nr(w));
      auto in = [&](double t, double e) { return fabs(t) >= eta && e - t * t >= eta * eta && e <= N * N; };
      double p = g * avg(v, w, [&](double t, double e, double t2, double e2) { return in(t, e) && in(t2, e2) ? fabs(t) + fabs(t2) - x : 0.0; }, 60, 48);
      double pa = avg(v, w, [&](double t, double e, double t2, double e2) { return in(t, e) && in(t2, e2) ? 0.0 : 1.0; }, 60, 48);
      if (mn <= N / 50) s1 = max(s1, (g * g / 4 - p) / q2); s2 = max(s2, -p / (g * x)); s4 = max(s4, pa - (16 * eta / g + 2 / (N * N) + 2 * mn * mn / (N * N))); }
    printf("  n=%6.0f  %10.3f  %8.4f  %9.4f\n", n, s1, s2, s4); fflush(stdout); }
  printf("(2),(3): tau, sup over random pairs of the quotient in (2.6) and in 9.3\n");
  for (double tau : {1e-4, 1e-3, 1e-2, 1e-1, 1., 4., 16., 40.}) { double a = 0, b = 0;
    for (int it = 0; it < 2500; it++) { V3 v = rnd(1, 1e-7, 2), w = rnd(1, 1e-7, R() % 3); if (U(R) < 0.3) { double q = pow(10, -4 * U(R)); w = {v.a * (1 + q * G(R)), v.b * (1 + q * G(R)), v.c * (1 + q * G(R))}; } if (U(R) < 0.3) { w.b = -v.b * (1 + 1e-3 * G(R)); w.c = -v.c * (1 + 1e-3 * G(R)); }
      double g = nr({v.a - w.a, v.b - w.b, v.c - w.c}), S = nr(v) * nr(v) + nr(w) * nr(w); if (g < 1e-12) continue;
      double x = g * avg(v, w, [&](double t, double e, double, double) { double at = fabs(t) + 1e-300; return e / at * exp(-tau * sqrt(e) / (2 * at)); }, 40, 96);
      double y = g * avg(v, w, [&](double t, double e, double, double) { double at = fabs(t) + 1e-300; return 1 / at * exp(-tau * sqrt(e) / (2 * at)); }, 40, 96);
      a = max(a, x / (S * (1 + max(0.0, log(1 / tau))) * exp(-tau / 4))); b = max(b, y / ((1 + 1 / sqrt(tau)) * exp(-tau / 4))); }
    printf("  tau=%8.1e  %8.4f  %8.4f\n", tau, a, b); fflush(stdout); }
}
