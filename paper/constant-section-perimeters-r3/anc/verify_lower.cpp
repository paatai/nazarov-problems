// Curated by Paata Ivanisvili
// Proposition 5.3 of the paper (planar lower bound).  For every interval [r0,r1] of rho0 in lower_table.txt (lines "r0 r1 c l k") it proves
//        A >= l + k (rho0 - c)
// by Lemma 5.2.  The set of all admissible (rho0,h), h = rho(pi/2), is covered by rectangles; for every rectangle a number lam in [0,2] is chosen
// and the two statements (5.8) are verified with intervals:
//   (i)  2 rho0 log(h/(2 rho0)) + lam (pi - 2 sqrt(rho0^2+h^2)) >= l + k (rho0 - c)  on the rectangle;
//   (ii) G(alpha,beta) >= 0 for all alpha <= beta that are possible for some (rho0,h) of the rectangle.
// usage: verify_lower lower_table.txt [first interval] [last interval]
#include "iv.h"
#include <vector>
using namespace std;

const double M0 = 1.2113633229846208;                               // a number above sqrt(pi^2/4-1) (checked in main)
const double H0 = 0.577;                                            // rho >= 0.577, Lemma 2.1(c)
long ncell = 0, nbox = 0, nfail = 0;
int maxdepth = 0;

// ---------------------------------------------------------------- the functions m, iota of (2.4) and M(h) of (5.5)
// lower bound for m(d) = hd sin(al), al + cos(al) = pi/(2 hd), hd = sqrt(pi^2/4-d^2) >= 1
double m_low(double d) {
  I h2 = 0.25 * sqr(PI) - sqr(I(d));
  if (h2.lo() <= 1.0) h2 = I(max(1.0, h2.lo()), max(1.0, h2.hi()));
  I hd = sqrti(h2), q = PI / (2.0 * hd);
  double lo = 0, hi = 1.5707963;
  for (int k = 0; k < 40; k++) {
    double m = .5 * (lo + hi);
    if ((I(m) + cosi(I(m))).hi() <= q.lo()) lo = m; else hi = m;
  }
  if (lo <= 0 || !((I(lo) + cosi(I(lo))).hi() <= q.lo())) return 0; // now lo <= al, because x + cos x increases
  return max(0.0, (hd * sini(I(lo))).lo());
}
// lower bound for iota(d) = (d^-2 + m(d)^-2)^(-1/2)
double iota_low(double d) {
  double m = m_low(d);
  if (m <= 0) return 0;
  return inv(sqrti(inv(sqr(I(d))) + inv(sqr(I(m))))).lo();
}
// a number R with |W| <= R for all points W of the section, if rho(pi/2) <= h1:  iota(R) >= h1 or R = M0
double Mcap(double h1) {
  if (iota_low(M0) <= h1) return M0;
  double lo = .6, hi = M0;
  for (int k = 0; k < 40; k++) {
    double m = .5 * (lo + hi);
    if (iota_low(m) >= h1) hi = m; else lo = m;
  }
  return hi;
}

// ---------------------------------------------------------------- the function G of Lemma 5.2
// lower bound for Lambda(a,b) = int_0^1 dt/(a+t(b-a)), a,b>0
double LamLow(double a, double b) {
  double v = (2.0 * inv(I(a) + I(b))).lo();                         // Jensen's inequality
  if (fabs(a - b) > 1e-3 * (a + b)) {
    I q = (logi(I(max(a, b))) - logi(I(min(a, b)))) / (I(max(a, b)) - I(min(a, b)));
    v = max(v, q.lo());
  }
  return v;
}
struct Cell { I r, h, c; double M, lam, aP, aV; };                  // rho0, h, sqrt(rho0^2+h^2), radius of the circle, lambda, range of the angles
// lower bound for G on a0<=alpha<=a1, b0<=beta<=b1, alpha<=beta
double Glow(const Cell &A, double a0, double a1, double b0, double b1) {
  I a(a0, a1), b(b0, b1), M(A.M);
  I Ya = M * sini(a), Xa = M * cosi(a), Yb = M * sini(b), Xb = M * cosi(b);
  I t1 = A.r * logi(Ya / A.h), t2(0.0);
  double db = -(a1 - b0);                                           // lower bound for beta-alpha
  if (db > 0) t2 = I((sqr(M) * sini(I(db))).lo()) * I(LamLow(Ya.hi(), Yb.hi()));
  I t3 = I(max(0.0, Xb.lo())) * I(A.h.lo()) * I(LamLow(Yb.hi(), A.h.lo()));
  double d1 = b1 - a0;                                              // upper bound for beta-alpha
  I l1 = sqrti(sqr(Xa - A.r) + sqr(Ya)), l3 = sqrti(sqr(Xb) + sqr(Yb - A.h));
  I l2 = 2.0 * (M * I(0.0, sini(I(.5 * max(d1, 0.0))).hi()));
  return (t1 + t2 + t3 - A.lam * (l1 + l2 + l3 - A.c)).lo();
}
bool posG(const Cell &A, double a0, double a1, double b0, double b1, int depth) {
  if (b1 < a0) return true;                                         // no point with alpha <= beta
  nbox++;
  if (Glow(A, a0, a1, b0, b1) >= 0) return true;
  if (depth >= 22) return false;
  if (a1 - a0 >= b1 - b0) {
    double m = .5 * (a0 + a1);
    return posG(A, a0, m, b0, b1, depth + 1) && posG(A, m, a1, b0, b1, depth + 1);
  }
  double m = .5 * (b0 + b1);
  return posG(A, a0, a1, b0, m, depth + 1) && posG(A, a0, a1, m, b1, depth + 1);
}
// The points of the circle |W|=M between the lines l_P and l_V have angles in [aP,aV], for all (rho0,h) of the cell:
// F_V(al) = M sin al - h (1 + M cos al / rho0) and F_P(al) = M sin al - h (M cos al / rho0 - 1) are increasing on [0,pi/2],
// F_V > 0 above l_V, F_P < 0 below l_P.
bool angles(Cell &A) {
  I M(A.M);
  auto FV = [&](double al) { return (M * sini(I(al)) - A.h * (I(1.0) + M * cosi(I(al)) / A.r)).lo(); };
  auto FP = [&](double al) { return (M * sini(I(al)) - A.h * (M * cosi(I(al)) / A.r - I(1.0))).hi(); };
  double lo = 0, hi = 1.5707963;
  if (FV(hi) < 0) A.aV = 1.5707964;
  else {
    for (int k = 0; k < 40; k++) { double m = .5 * (lo + hi); if (FV(m) >= 0) hi = m; else lo = m; }
    A.aV = hi;
  }
  lo = 1e-9; hi = 1.5707963;
  if (FP(lo) > 0) return false;                                     // does not occur, because M > rho0
  for (int k = 0; k < 40; k++) { double m = .5 * (lo + hi); if (FP(m) <= 0) lo = m; else hi = m; }
  A.aP = lo;
  return true;
}

// ---------------------------------------------------------------- one rectangle
double c, ell, s;                                                   // the target l + k (rho0-c), s = k
I f(const I &r, const I &h, double lam) {
  return 2.0 * (r * logi(h / (2.0 * r))) + lam * (PI - 2.0 * sqrti(sqr(r) + sqr(h))) - I(ell) - I(s) * (r - I(c));
}
bool cond_i(double r0, double r1, double h0, double h1, double lam) {       // statement (i), mean value form
  double rc = .5 * (r0 + r1), hc = .5 * (h0 + h1);
  I r(r0, r1), h(h0, h1), rt = sqrti(sqr(r) + sqr(h));
  I dr = 2.0 * logi(h / (2.0 * r)) - I(2.0) - (2 * lam) * (r / rt) - I(s), dh = 2.0 * (r / h) - (2 * lam) * (h / rt);
  return (f(I(rc), I(hc), lam) + dr * (r - I(rc)) + dh * (h - I(hc))).lo() >= 0;
}
bool rect(double r0, double r1, double h0, double h1, int depth) {
  ncell++;
  maxdepth = max(maxdepth, depth);
  // rectangles without admissible points: 4 sqrt(rho0^2+h^2) <= 2 pi, h >= m(rho0) and h >= iota(rho0) are necessary
  if ((PI - 2.0 * sqrti(sqr(I(r0)) + sqr(I(h0)))).hi() < 0) return true;
  if (r0 > 1.0 && m_low(r0) > h1) return true;
  if (iota_low(min(r0, M0)) > h1) return true;
  // choice of lambda (floating point; every value in [0,2] is allowed)
  double need = -1;
  for (int k = 0; k < 4; k++) {
    double rr = (k & 1) ? r1 : r0, hh = (k & 2) ? h1 : h0, e = 3.14159265358979 - 2 * hypot(rr, hh);
    if (e > 1e-3) need = max(need, (ell + s * (rr - c) - 2 * rr * log(hh / (2 * rr))) / e);
  }
  double lam = max(need, 0.0);
  bool ok = cond_i(r0, r1, h0, h1, lam);
  for (double dl : {.002, .008, .025}) if (!ok) { lam = max(need, 0.0) + dl; ok = cond_i(r0, r1, h0, h1, lam); }
  if (lam > 2) ok = false;
  if (ok && lam > 0) {                                              // for lam = 0 statement (ii) is trivial
    Cell A;
    A.r = I(r0, r1); A.h = I(h0, h1); A.c = sqrti(sqr(A.r) + sqr(A.h)); A.lam = lam;
    A.M = max(Mcap(h1), max(r1, h1) + .012);
    ok = angles(A);
    const int na = 8;
    double w = (A.aV - A.aP) / na;
    for (int i = 0; i < na && ok; i++)
      for (int j = i; j < na && ok; j++)
        ok = posG(A, A.aP + i * w, i == na - 1 ? A.aV : A.aP + (i + 1) * w, A.aP + j * w, j == na - 1 ? A.aV : A.aP + (j + 1) * w, 0);
  }
  if (ok) return true;
  if (depth >= 7) {
    if (nfail++ < 30) printf("NOT PROVED: rho0 [%.5f,%.5f] h [%.5f,%.5f] lambda %.4f\n", r0, r1, h0, h1, lam);
    return false;
  }
  if (r1 - r0 >= h1 - h0) {
    double m = .5 * (r0 + r1);
    bool a = rect(r0, m, h0, h1, depth + 1);
    return rect(m, r1, h0, h1, depth + 1) && a;
  }
  double m = .5 * (h0 + h1);
  bool a = rect(r0, r1, h0, m, depth + 1);
  return rect(r0, r1, m, h1, depth + 1) && a;
}

int main(int ac, char **av) {
  FILE *fp = ac > 1 ? fopen(av[1], "r") : 0;
  if (!fp) return 1;
  int i0 = ac > 2 ? atoi(av[2]) : 0, i1 = ac > 3 ? atoi(av[3]) : 1000000;
  vector<vector<double>> T;
  char line[512];
  while (fgets(line, sizeof line, fp)) {
    double a, b, cc, l, ss;
    if (line[0] != '#' && sscanf(line, "%lf %lf %lf %lf %lf", &a, &b, &cc, &l, &ss) == 5) T.push_back({a, b, cc, l, ss});
  }
  fclose(fp);
  fesetround(FE_UPWARD);
  if (!(sqr(I(M0)).lo() >= (0.25 * sqr(PI) - I(1.0)).hi())) { printf("M0 is too small\n"); return 1; }
  if (!(T.front()[0] <= H0 && T.back()[1] >= M0)) { printf("the intervals do not cover [0.577,M0]\n"); return 1; }
  for (size_t k = 0; k + 1 < T.size(); k++) if (T[k][1] != T[k + 1][0]) { printf("gap between the intervals\n"); return 1; }
  i1 = min(i1, (int)T.size() - 1);
  bool all = true;
  for (int k = i0; k <= i1; k++) {
    double r0 = T[k][0], r1 = T[k][1];
    c = T[k][2]; ell = T[k][3]; s = T[k][4];
    double h0 = H0 - 1e-9, h1 = min(sqrti(0.25 * sqr(PI) - sqr(I(r0))).hi(), M0);     // range of h by (5.4)
    int n = max(1, (int)ceil((h1 - h0) / .01));
    bool ok = true;
    long b0 = nbox;
    for (int i = 0; i < n; i++) ok = rect(r0, r1, h0 + (h1 - h0) * i / n, i == n - 1 ? h1 : h0 + (h1 - h0) * (i + 1) / n, 0) && ok;
    all = all && ok;
    if (!ok || k % 10 == 0 || k == i1) printf("interval %d [%.5f,%.5f] l %.4f %s, boxes %ld\n", k, r0, r1, ell, ok ? "ok" : "NOT VERIFIED", nbox - b0), fflush(stdout);
  }
  printf("%s: intervals %d-%d of 0-%d, rectangles %ld, boxes %ld, depth %d, failures %ld\n", all ? "VERIFIED" : "NOT VERIFIED", i0, i1, (int)T.size() - 1, ncell, nbox, maxdepth, nfail);
  return all ? 0 : 1;
}
