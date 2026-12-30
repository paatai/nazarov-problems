// Curated by Paata Ivanisvili
// own_four_variables.cpp as a shared library, for soundness.py
// Paper audit 1 of N121 (centres-circumcentre-high-dimensions, Lemma 2.3 and inequality (2.13)).
// Own program of the auditor, written before the program of the paper was opened.
//
// Method (different from the paper): every function under the three maxima is concave in phi where it is
// positive (for sqrt(r sin^2 - V cos^2): g'' = -(b/g^3)(b cos^2 2psi + 2 a cos 2psi + b) <= 0, |a| <= b), so
// the trapezoidal rule with N cells is a LOWER bound for its integral over a cell. On a cell the integral of a
// maximum is at least the maximum of the integrals. Boxes in (t, c, y, h), bisection until proved.
// The bound for rho^+ uses one well chosen mu_0: max_mu min(L, Nd) <= max(L(mu_0), max_{mu >= mu_0} Nd).
//
// Rounding: the whole program runs with rounding DOWN; upper bounds are formed as -((-x) op y).
// The nodes cos, sin, h = pi/(2N), gamma_8 are outward rounded doubles from ball arithmetic (make_nodes.py).
// Compile: g++ -O2 -march=native -frounding-math -fopenmp own_four_variables.cpp -o own4
// Usage: ./own4 region margin        region 1: t <= 0.9, Lemma 2.3;  region 2: 0.9 <= t <= 0.9875, (2.13)
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include "nodes.h"
#pragma STDC FENV_ACCESS ON
static inline double mu_(double a, double b) { return -((-a) * b); }     // upper bound of a b  (a,b >= 0)
static inline double au_(double a, double b) { return -((-a) - b); }     // upper bound of a + b
static inline double su_(double a, double b) { return -(b - a); }        // upper bound of a - b
static inline double du_(double a, double b) { return -((-a) / b); }     // upper bound of a / b (b > 0)
static inline double sqrtu(double a) { return std::nextafter(std::sqrt(a), INFINITY); }

struct Box { double t1, t2, c1, c2, y1, y2, h1, h2; int depth; };

// lower bound of (pi/2 normalised) (1/2) int max( F1, F2 [, F3] ) by trapezoids; F given at the nodes, F < 0: not allowed there
struct Acc { double s = 0; };

static double lowJ(double t1, double kth, double r, double V) {
  // 1/2 int max{ t cos, kth cos + sqrt(r sin^2 - V cos^2)_+ }
  double sum = 0, pf = t1, pg = -1;                       // node 0: cos = 1, sin = 0
  if (V == 0 && r >= 0) pg = kth;                         // the root is defined at phi = 0 only if V = 0
  for (int k = 1; k <= N; k++) {
    double f = t1 * CLO[k];
    double q = (r * SLO[k]) * SLO[k] - mu_(mu_(V, CHI[k]), CHI[k]);
    double g = q >= 0 ? kth * CLO[k] + std::sqrt(q) : -1;
    double cell = pf + f;
    if (pg >= 0 && g >= 0) cell = std::max(cell, pg + g);
    sum += cell; pf = f; pg = g;
  }
  return (sum * HLO) * 0.25;
}
static double lowA(double c1, double th2) {
  double sum = 0, pf = c1, pg = -1;
  if (th2 == 0) pg = 0;
  for (int k = 1; k <= N; k++) {
    double f = c1 * CLO[k];
    double q = SLO[k] * SLO[k] - th2;
    double g = q >= 0 ? std::sqrt(q) : -1;
    double cell = pf + f;
    if (pg >= 0 && g >= 0) cell = std::max(cell, pg + g);
    sum += cell; pf = f; pg = g;
  }
  return (sum * HLO) * 0.25;
}
static double lowD(double c1, double al, double th2, double a, double b) {
  // 1/2 int max{ c cos, sqrt(al sin^2 - th cos^2)_+, (a cos + b sin)/2 }, a >= 0, b of any sign; al < 0: second term omitted
  double sum = 0, pf = c1, pg = -1, pl = 0.5 * a;
  for (int k = 1; k <= N; k++) {
    double f = c1 * CLO[k];
    double g = -1;
    if (al >= 0) { double q = (al * SLO[k]) * SLO[k] - mu_(mu_(th2, CHI[k]), CHI[k]); if (q >= 0) g = std::sqrt(q); }
    double bs = b >= 0 ? b * SLO[k] : -mu_(-b, SHI[k]);
    double l = 0.5 * (a * CLO[k] + bs);
    double cell = pf + f;
    if (pg >= 0 && g >= 0) cell = std::max(cell, pg + g);
    if (pl >= 0 && l >= 0) cell = std::max(cell, pl + l);
    sum += cell; pf = f; pg = g; pl = l;
  }
  return (sum * HLO) * 0.25;
}
static const double KAP[6][2] = {{0, 0}, {0, 0}, {0, 0}, {0, 0}, {0, 0}, {1, 1}};
static double kaplo[6], kaphi[6];

// upper bound of max_{y in [y1,y2]} y (1 - kappa y), kappa in [kl,kh]:   <= y - kl y^2
static double maxy(double kl, double y1, double y2) {
  // concave function p(y) = y - kl y^2; tangent bound at y0
  double y0 = kl > 0 ? std::min(std::max(0.5 / kl, y1), y2) : y2;
  double p = su_(y0, (kl * y0) * y0);
  double sl_hi = su_(1.0, 2 * (kl * y0)), sl_lo = 1.0 - mu_(2 * kl, y0);
  double add = 0;
  if (sl_hi > 0 && y2 > y0) add = std::max(add, mu_(sl_hi, su_(y2, y0)));
  if (sl_lo < 0 && y0 > y1) add = std::max(add, mu_(-sl_lo, su_(y0, y1)));
  return au_(p, add);
}
// lower bound of q(y) = 1 - T y (1 + k T) + k T y^2 on [y1,y2] for the exact number T = t2 and k in [kl,kh]
static double minq(double T, double kl, double kh, double y1, double y2) {
  // q = 1 - T y - k T y (T - y);  sign of (T - y) decides about k; use both ends of the tiny interval for k
  double best = INFINITY;
  for (int j = 0; j < 2; j++) {
    double k = j ? kh : kl;
    double y0 = k > 0 ? std::min(std::max((1 + k * T) / (2 * k), y1), y2) : y2;
    // q(y0), rounded down
    double u = mu_(T, y0);
    double kt = k * T, ktu = mu_(k, T);
    double q0 = 1.0 - mu_(u, au_(1.0, ktu)) + (kt * y0) * y0;
    // slope at y0: -T (1 + k T) + 2 k T y0
    double sl_lo = -mu_(T, au_(1.0, ktu)) + (2 * kt) * y0;
    double sl_hi = -(T * (1.0 + kt) - mu_(2 * ktu, y0));
    double sub = 0;
    if (sl_lo < 0 && y2 > y0) sub = std::max(sub, mu_(-sl_lo, su_(y2, y0)));
    if (sl_hi > 0 && y0 > y1) sub = std::max(sub, mu_(sl_hi, su_(y0, y1)));
    best = std::min(best, q0 - sub);
  }
  return best;
}

static double rhs_upper(const Box& b, int region) {
  if (region == 2) {
    double x = su_(b.c2, b.t1); if (x < 0) x = 0;
    return au_(au_(b.c2, du_(x, 6.0)), du_(su_(1.0, b.t1), 3.0));
  }
  double zeta = du_(su_(mu_(7.0, b.c2), b.t1), 6.0);            // zeta = (7c - t)/6
  double th_hi = du_(GHI, 6.0);
  double u1 = du_(zeta, 1.0 - th_hi);
  double P = (7.0 * b.c1 - b.t1) * b.t1; if (P < 0) P = 0;       // (7c - t) t increases in c and in t (t < 3.5 c)
  // N^2(mu) = (16/9) [ 7/9 + mu/4 - mu^2 - P/36 ]
  double zz = zeta, k0 = 7.0 / 9.0 - P / 36.0;
  // root of (zz + mu/6)^2 = (16/9)(k0 + mu/4 - mu^2), only used as a choice
  double A = 1.0 / 36 + 16.0 / 9, B = zz / 3 - 4.0 / 9, CC = zz * zz - 16.0 / 9 * k0;
  double disc = B * B - 4 * A * CC;
  double mu0 = disc > 0 ? (-B + std::sqrt(disc)) / (2 * A) : 0;
  mu0 = std::min(std::max(mu0, 0.0), 0.4);
  double L = au_(zeta, du_(mu0, 6.0));
  double m1 = std::max(mu0, 0.125);
  double br = au_(du_(7.0, 9.0), du_(m1, 4.0)); br = su_(br, m1 * m1); br = su_(br, P / 36.0);
  double N2 = du_(mu_(16.0, br), 9.0); if (N2 < 0) N2 = 0;
  double u2 = std::max(L, sqrtu(N2));
  return std::min(u1, u2);
}
static double lhs_lower(const Box& b, double need) {
  double th1 = b.t1 * b.y1, th2 = mu_(b.t2, b.y2);
  double wy1 = 1.0 - mu_(b.y2, b.y2); if (wy1 < 0) wy1 = 0;      // lower bound of 1 - y^2
  double wy2 = su_(1.0, b.y1 * b.y1);                             // upper bound
  double m2hi = mu_(mu_(mu_(b.h2, b.h2), mu_(b.t2, b.t2)), wy2);
  // first half: A and D
  double A = lowA(b.c1, th2);
  double beta = b.h1 * std::sqrt(wy1) - du_(sqrtu(su_(1.0, b.t1 * b.t1)), 7.0);
  // boxes that contain points with y = 0: there theta = 0 and the second term of D is omitted in the paper
  double al = b.y1 > 0 ? (((b.h1 * b.h1) * b.t1) * wy1) / b.y2 : -1;
  double D = -1;
  if (b.t1 > 0) D = lowD(b.c1, al, th2, b.c1 + b.y1, beta);
  double first = std::max(A, D), J = -1;
  for (int i = 5; i >= 0; i--) {
    double kl = kaplo[i], kh = kaphi[i];
    double r = minq(b.t2, kl, kh, b.y1, b.y2) - mu_(mu_(kh, kh), m2hi); if (r < 0) r = 0;
    double V = i == 0 ? th2 : mu_(mu_(b.t2, au_(1.0, mu_(kh, b.t2))), maxy(kl, b.y1, b.y2)); if (V < 0) V = 0;
    J = std::max(J, lowJ(b.t1, kl * th1, r, V));
    if (J + first > need) break;
  }
  return J + first;
}
int main_unused(int argc, char** argv) {
  int region = argc > 1 ? atoi(argv[1]) : 1; double margin = argc > 2 ? atof(argv[2]) : 0;
  std::vector<Box> top;
  double tmax = region == 1 ? 0.9 : 0.9875, tmin = region == 1 ? 0.0 : 0.9;
  tmax = std::nextafter(tmax, 2.0); if (tmin > 0) tmin = std::nextafter(tmin, 0.0);
  int nt = 12, nc = 4, ny = 8, nh = 4; double cmin = region == 1 ? 0.8125 : 0.9375;
  auto g = [](double a, double b, int i, int n) { return i == n ? b : a + (b - a) * i / n; };
  for (int i = 0; i < nt; i++) for (int j = 0; j < nc; j++) for (int k = 0; k < ny; k++) for (int l = 0; l < nh; l++)
    top.push_back({g(tmin, tmax, i, nt), g(tmin, tmax, i + 1, nt), g(cmin, 1, j, nc), g(cmin, 1, j + 1, nc), g(0, 1, k, ny), g(0, 1, k + 1, ny), g(0, 1, l, nh), g(0, 1, l + 1, nh), 0});
  // the four grids are sequences of doubles that begin and end with the stated end points, so the boxes cover the domain
  long examined = 0, verified = 0, outside = 0, open = 0; double minex = 1e9; int maxdepth = 0;
  #pragma omp parallel reduction(+:examined,verified,outside,open) reduction(min:minex) reduction(max:maxdepth)
  {
    std::fesetround(FE_DOWNWARD);
    #pragma omp single
    { for (int i = 0; i <= 5; i++) { double lo = i / 5.0, hi = du_(i, 5.0); kaplo[i] = lo; kaphi[i] = hi; } }
    #pragma omp for schedule(dynamic, 1)
    for (int q = 0; q < (int)top.size(); q++) {
      std::vector<Box> st{top[q]};
      while (!st.empty()) {
        Box b = st.back(); st.pop_back(); examined++; maxdepth = std::max(maxdepth, b.depth);
        // c >= c_0(t) = (6 - gamma_8 + t)/7 ; the box is outside if 7 c2 < 6 - gamma_8 + t1 for certain
        if (mu_(7.0, b.c2) < (6.0 - GHI) + b.t1) { outside++; continue; }
        double R = rhs_upper(b, region), need = au_(R, margin);
        double Lw = lhs_lower(b, need);
        if (Lw > need) { verified++; minex = std::min(minex, Lw - R); continue; }
        if (b.depth > 60) { open++; continue; }
        double w[4] = {1.3 * (b.t2 - b.t1), 1.2 * (b.c2 - b.c1), 0.7 * (b.y2 - b.y1), 0.5 * (b.h2 - b.h1)};
        int d = std::max_element(w, w + 4) - w; Box u = b, v = b; u.depth++; v.depth++;
        double* pu = &u.t1 + 2 * d; double* pv = &v.t1 + 2 * d; double mid = 0.5 * (pu[0] + pu[1]);
        if (!(pu[0] < mid && mid < pu[1])) { open++; continue; }
        pu[1] = mid; pv[0] = mid; st.push_back(u); st.push_back(v);
      }
    }
  }
  printf("region %d, margin %g, N = %d: examined %ld, verified %ld, outside %ld, OPEN %ld, max depth %d, smallest proved excess %.3e\n",
         region, margin, N, examined, verified, outside, open, maxdepth, minex);
  return open != 0;
}
extern "C" {
void setup() { int m = std::fegetround(); std::fesetround(FE_DOWNWARD); for (int i = 0; i <= 5; i++) { kaplo[i] = i / 5.0; kaphi[i] = du_(i, 5.0); } std::fesetround(m); }
double L(double* p) { int m = std::fegetround(); std::fesetround(FE_DOWNWARD); Box b{p[0],p[1],p[2],p[3],p[4],p[5],p[6],p[7],0}; double r = lhs_lower(b, 1e9); std::fesetround(m); return r; }
double R(double* p, int reg) { int m = std::fegetround(); std::fesetround(FE_DOWNWARD); Box b{p[0],p[1],p[2],p[3],p[4],p[5],p[6],p[7],0}; double r = rhs_upper(b, reg); std::fesetround(m); return r; }
}
