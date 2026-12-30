// Curated by Paata Ivanisvili
// Independent verification of the two inequalities of A9, Section 9, for d = 8 (n = 7), with outward rounding of every floating point operation.
//  region 1: 0 <= t <= .9,    c0(t) <= c <= 1, 0 <= y,h <= 1:  max_k J_k + max(A,D) > min{ zeta/(1-theta), max_{0<=mu<=.4} min(zeta+mu/6, N(mu)) }
//  region 2: .9 <= t <= .988, same c, y, h:                    max_k J_k + max(A,D) > c+(c-t)_+/6+2(1-t)/6
//  t = 0 (where D is not defined) is treated separately: (1+sqrt(1+c^2))/2 > right side of region 1.
// Method (different from the constructor's program): V_k = theta(1-k y)(1+k t) >= 0, hence sqrt(R^2 sin^2-V cos^2) is concave in phi where it is positive;
// a lower bound of the integral of a maximum over a cell is the largest of the integrals: cos and sin exactly, the root by the trapezoidal rule.
// Minimum of R_k^2 and maximum of V_k over a box are exact (monotone in t, h; quadratic in y).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
static inline double dn(double x) { return x - std::fabs(x) * 2.3e-16 - 1e-300; }
static inline double up(double x) { return x + std::fabs(x) * 2.3e-16 + 1e-300; }
static const int M = 128; static double sL[M + 1], sU[M + 1], cL[M + 1], cU[M + 1], H;                 // enclosures of sin, cos at phi_i = i pi/(2M); H <= pi/(2M)
static const double PIL = 3.141592653589793, PIU = 3.1415926535897936;                                 // PIL < pi < PIU
static double IC[M], ISl[M], ISu[M];                                                                   // integrals of cos (lower), sin (lower, upper) over the cells
static double THU;                                                                                     // upper bound of theta_8 = gamma_8/6 = 32/(210 pi)
static void init() {
  for (int i = 0; i <= M; i++) { double a = i * (M_PI / 2) / M; sL[i] = std::sin(a) - 1e-15; sU[i] = std::sin(a) + 1e-15; cL[i] = std::cos(a) - 1e-15; cU[i] = std::cos(a) + 1e-15; }
  sL[0] = sU[0] = 0; cL[0] = cU[0] = 1; sL[M] = sU[M] = 1; cL[M] = cU[M] = 0; H = dn(PIL / (2 * M));
  for (int i = 0; i < M; i++) { IC[i] = std::max(0., dn(sL[i + 1] - sU[i])); ISl[i] = std::max(0., dn(cL[i] - cU[i + 1])); ISu[i] = up(cU[i] - cL[i + 1]); }
  THU = up(32 / dn(210 * PIL));
}
struct Box { double c1, c2, t1, t2, y1, y2, h1, h2; };
// lower bound of (1/2) int_0^{pi/2} max( a cos, b cos + sqrt(R2 sin^2 - V cos^2)_+, l cos + w sin ),  a,b >= 0, V >= 0
static double integ(double a, double b, double R2, double V, bool third, double l, double w) {
  double S = 0, gp = 0; bool pos = false; if (R2 < 0) R2 = 0;
  for (int i = 0; i < M; i++) {
    double rad = dn(dn(R2 * dn(sL[i + 1] * sL[i + 1])) - up(V * up(cU[i + 1] * cU[i + 1]))); double g = rad > 0 ? dn(std::sqrt(rad)) : 0; bool p = rad > 0;
    double v = dn(a * IC[i]); if (pos && p) v = std::max(v, dn(dn(b * IC[i]) + dn(dn(.5 * H) * dn(gp + g)))); else v = std::max(v, dn(b * IC[i]));
    if (third) { double q = dn(dn(l * IC[i]) + (w >= 0 ? dn(w * ISl[i]) : dn(w * ISu[i]))); v = std::max(v, q); }
    S = dn(S + v); gp = g; pos = p;
  }
  return dn(.5 * S);
}
static double Jk(const Box& B, double k) {
  double t = B.t2, kt = up(k * t);                                                                      // V = t(1+k t) y(1-k y): maximum over the box
  double ys = B.y2; if (k > 0) { double yv = 1 / (2 * k); ys = std::min(B.y2, std::max(B.y1, yv)); } double yy = std::max(up(ys * up(1 - dn(k * ys))), std::max(up(B.y1 * up(1 - dn(k * B.y1))), up(B.y2 * up(1 - dn(k * B.y2))))); if (k > 0) yy = std::min(yy, B.y1 <= 1 / (2 * k) && 1 / (2 * k) <= B.y2 ? up(1 / dn(4 * k)) : yy);
  double V = up(up(t * up(1 + kt)) * yy);
  // R2(y) = P y^2 - Q y + E at (t2,h2), P = k t + k^2 h^2 t^2, Q = t + k t^2, E = 1-k^2 h^2 t^2 ; the minimum over [y1,y2]
  double kh = k * k * B.h2 * B.h2 * t * t; double khu = up(up(up(k * k) * up(B.h2 * B.h2)) * up(t * t)), khl = dn(dn(dn(k * k) * dn(B.h2 * B.h2)) * dn(t * t)); (void)kh;
  double Pl = dn(dn(k * t) + khl), Qu = up(t + up(k * up(t * t))), El = dn(1 - khu); auto R = [&](double y) { return dn(dn(dn(Pl * dn(y * y)) - up(Qu * y)) + El); };
  double lo = std::min(R(B.y1), R(B.y2)); if (Pl > 0) { double yv = Qu / (2 * Pl); if (yv > B.y1 && yv < B.y2) lo = std::min(lo, dn(El - up(up(Qu * Qu) / dn(4 * Pl)))); }   // exact minimum of the lower parabola
  return integ(B.t1, dn(k * dn(B.t1 * B.y1)), lo, V, false, 0, 0);
}
static double Ab(const Box& B) { double th = up(B.t2 * B.y2); return integ(B.c1, 0, dn(1 - th), th, false, 0, 0); }
static double Db(const Box& B) {
  double q2 = dn(1 - up(B.y2 * B.y2)); if (q2 < 0) q2 = 0; double q = dn(std::sqrt(q2)); if (q < 0) q = 0; double r = B.y2 > 0 ? dn(dn(dn(dn(B.h1 * B.h1) * B.t1) * q2) / B.y2) : 0; if (r < 0) r = 0;
  double w = dn(dn(B.h1 * q) - up(up(std::sqrt(up(1 - dn(B.t1 * B.t1)))) / 7)); return integ(B.c1, 0, r, up(B.t2 * B.y2), true, dn(.5 * dn(B.c1 + B.y1)), dn(.5 * w));
}
// upper bound of the right side of (9.5), d = 8
static double rhs1(const Box& B) {
  double z = up(up(up(7 * B.c2) - B.t1) / 6), x = dn(dn(dn(dn(7 * B.c1) - B.t1) * B.t1) / 8); if (x < 0) x = 0;                 // x = (7c-t)t/8 increases in c and in t
  double r1 = up(z / dn(1 - THU)); double e0 = up(up(7. / 9) - dn(dn(2 * x) / 9));                       // N^2 = (16/9)(e0+mu/4-mu^2)
  auto N2 = [&](double m) { return up(up(16 * up(up(e0 + m / 4) - dn(m * m))) / 9); }; auto Lm = [&](double m) { return up(z + up(m / 6)); }; auto Ll = [&](double m) { return dn(z + dn(m / 6)); };
  double r2; double l8 = Ll(.125); if (N2(.125) <= dn(l8 * l8)) r2 = up(std::sqrt(N2(.125)));
  else { double a = 1. / 36 + 16. / 9, b = z / 3 - 4. / 9, cc = z * z - 16. / 9 * e0, ds = b * b - 4 * a * cc, m = ds > 0 ? (-b + std::sqrt(ds)) / (2 * a) + 1e-9 : .4; if (m < .125) m = .125;
    if (m >= .4) r2 = Lm(.4); else { double lm = Ll(m); r2 = N2(m) <= dn(lm * lm) ? Lm(m) : Lm(.4); } }
  return std::min(r1, r2);
}
static double rhs2(const Box& B) { double e = up(1 - B.t1), s = up(B.c2 - B.t1); if (s < 0) s = 0; return up(B.c2 + up(up(s + up(2 * e)) / 6)); }
static double c0dn(double t) { return dn(dn(dn(6 * dn(1 - THU)) + t) / 7); }                            // lower bound of c0(t) = 1-(1+gamma_8-t)/7
static const double KS[] = {1, .5, .75, .25, 0, .625, .875, .375, .125}; static const int NK = 9;
int main(int argc, char** argv) {
  init(); if (argc > 1 && argv[1][0] == 'p') { double c, t, y, h; while (scanf("%lf %lf %lf %lf", &c, &t, &y, &h) == 4) { Box B{c, c, t, t, y, y, h, h}; for (int k = 0; k < NK; k++) printf("%.17g ", Jk(B, KS[k])); printf("%.17g %.17g %.17g %.17g\n", Ab(B), Db(B), rhs1(B), rhs2(B)); } return 0; }   // point mode (tests)
  if (argc > 1 && argv[1][0] == 'b') { Box B; while (scanf("%lf %lf %lf %lf %lf %lf %lf %lf", &B.c1, &B.c2, &B.t1, &B.t2, &B.y1, &B.y2, &B.h1, &B.h2) == 8) { for (int k = 0; k < NK; k++) printf("%.17g ", Jk(B, KS[k])); printf("%.17g %.17g %.17g %.17g\n", Ab(B), Db(B), rhs1(B), rhs2(B)); } return 0; }   // box mode (tests)
  double shift = argc > 1 ? atof(argv[1]) : 0, MINB = argc > 2 ? atof(argv[2]) : 2e-5;                                                   // shift: test value added to the right side
  FILE* ft = fopen("table_T9.txt", "w"); fprintf(ft, "Curated by Paata Ivanisvili\n%d %a %a\n", M, H, THU); for (int i = 0; i <= M; i++) fprintf(ft, "%a %a %a %a\n", sL[i], sU[i], cL[i], cU[i]); fclose(ft);
  // t = 0
  { double w0 = 9; int n0 = 0; double a = c0dn(0); const int K = 4000; for (int i = 0; i < K; i++) { double c1 = a + (1 - a) * i / K, c2 = i == K - 1 ? 1 : a + (1 - a) * (i + 1) / K; Box B{c1, c2, 0, 0, 0, 0, 0, 0}; double l = dn(.5 * dn(1 + dn(std::sqrt(dn(1 + dn(c1 * c1)))))); double e = dn(l - up(rhs1(B) + shift)); w0 = std::min(w0, e); n0++; }
    printf("t = 0: %d intervals of c, smallest proved excess %.4e\n", n0, w0); }
  int bad = 0;
  for (int reg = 1; reg <= 2; reg++) {
    double T0 = reg == 1 ? 0 : .9, T1 = reg == 1 ? .9000000000000001 : .988; if (reg == 2) T0 = .8999999999999999; std::vector<Box> init_; const int nt = 32, nc = 4, ny = 4, nh = 2;
    for (int i = 0; i < nt; i++) { double a = i == 0 ? T0 : T0 + (T1 - T0) * i / nt, b = i == nt - 1 ? T1 : T0 + (T1 - T0) * (i + 1) / nt, cl = c0dn(a); for (int j = 0; j < nc; j++) for (int p = 0; p < ny; p++) for (int q = 0; q < nh; q++) init_.push_back({j == 0 ? cl : cl + (1 - cl) * j / nc, j == nc - 1 ? 1. : cl + (1 - cl) * (j + 1) / nc, a, b, (double)p / ny, (double)(p + 1) / ny, (double)q / nh, (double)(q + 1) / nh}); }
    long ok = 0, ex = 0, op = 0, out = 0; double worst = 9;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : ok, ex, op, out) reduction(min : worst)
    for (size_t s = 0; s < init_.size(); s++) {
      std::vector<std::pair<Box, int>> st{{init_[s], 0}};
      while (!st.empty()) {
        auto [B, k0] = st.back(); st.pop_back(); ex++; if (B.c2 < c0dn(B.t1)) { out++; continue; }
        double r = up((reg == 1 ? rhs1(B) : rhs2(B)) + shift), a = std::max(Ab(B), Db(B)), e = -9; int kb = k0;
        for (int i = 0; i < NK; i++) { int k = i == 0 ? k0 : (i <= k0 ? i - 1 : i); double v = dn(dn(Jk(B, KS[k]) + a) - r); if (v > e) { e = v; kb = k; } if (v > 0) break; }
        if (e > 0) { ok++; worst = std::min(worst, e); continue; }
        double wc = (B.c2 - B.c1) * .9, wt = (B.t2 - B.t1) * .7, wy = (B.y2 - B.y1) * .4 * (.15 + B.t2), wh = (B.h2 - B.h1) * .35 * (.05 + B.t2);
        if (std::max(std::max(wc, wt), std::max(wy, wh)) < MINB) { op++; if (op < 2 && s % 97 == 0) printf("OPEN c=%.5f t=%.5f y=%.5f h=%.5f excess %.2e\n", B.c1, B.t1, B.y1, B.h1, e); continue; }
        Box X = B, Y = B; double mx = std::max(std::max(wc, wt), std::max(wy, wh)); if (wc == mx) X.c2 = Y.c1 = .5 * (B.c1 + B.c2); else if (wt == mx) X.t2 = Y.t1 = .5 * (B.t1 + B.t2); else if (wy == mx) X.y2 = Y.y1 = .5 * (B.y1 + B.y2); else X.h2 = Y.h1 = .5 * (B.h1 + B.h2);
        st.push_back({X, kb}); st.push_back({Y, kb});
      }
    }
    printf("region %d: %ld boxes examined, %ld verified, %ld outside of the region, %ld open, smallest proved excess %.3e\n", reg, ex, ok, out, op, worst); fflush(stdout); if (op) bad = 1;
  }
  return bad;
}
