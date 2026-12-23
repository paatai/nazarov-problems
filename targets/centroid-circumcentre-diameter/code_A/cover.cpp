// Curated by Paata Ivanisvili
// Rigorous covering for the inequality |g-o| < (c_3/2) diam K in R^3 (constructor_A.md, Sections 6 and 7).
//   cover B  : Lemma B (three contact points; five parameters y1>=y2>=y3, D12, D23)
//   cover A  : Lemma A (nearly antipodal pair; parameters b, zeta_a, v_e) for 0.01<=b<=0.15
// Data of the boxes: interval arithmetic with outward rounding (type I).  The criterion P<N is evaluated in double precision with
// one-sided bounds; every sum has fewer than 10^3 terms, so the rounding errors are far below the margins 1e-9 (relative) and 1e-10 (absolute).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
const double PI = M_PI, C3LO = 0.597082517, C3HI = 0.597082518, COSF = 1.0000381; // 1/cos(0.5 deg) = 1.00003808
const int NK = 3601; static double U[91][NK], MS[NK];
const double B0 = 0.15, BMAX = 2.95;

struct I { double lo, hi; };
inline double dn(double x) { return nextafter(x, -INFINITY); }
inline double up(double x) { return nextafter(x, INFINITY); }
inline I mk(double a, double b) { return {a, b}; }
inline I operator+(I a, I b) { return {dn(a.lo + b.lo), up(a.hi + b.hi)}; }
inline I operator-(I a, I b) { return {dn(a.lo - b.hi), up(a.hi - b.lo)}; }
inline I operator*(I a, I b) { double p = a.lo * b.lo, q = a.lo * b.hi, r = a.hi * b.lo, s = a.hi * b.hi; return {dn(min(min(p, q), min(r, s))), up(max(max(p, q), max(r, s)))}; }
inline I operator/(I a, I b) { I c = {dn(1 / b.hi), up(1 / b.lo)}; return a * c; }            // only for b.lo>0
inline I operator*(double k, I a) { return mk(k, k) * a; }
inline I isqrt(I a) { return {a.lo <= 0 ? 0 : dn(sqrt(a.lo)), up(sqrt(max(a.hi, 0.0)))}; }
inline I sqr(I a) { double l = fabs(a.lo), h = fabs(a.hi); double m = (a.lo <= 0 && a.hi >= 0) ? 0 : min(l, h), M = max(l, h); return {m == 0 ? 0 : dn(m * m), up(M * M)}; }
inline I meet(I a, double lo, double hi) { return {max(a.lo, lo), min(a.hi, hi)}; }
inline I icos(I a) { // 0 <= a <= pi (+ rounding): decreasing
  return meet({cos(min(a.hi, PI)) - 4e-16, cos(max(a.lo, 0.0)) + 4e-16}, -1, 1); }
inline I isin(I a) { double s = sin(a.lo), t = sin(a.hi); double hi = (a.lo <= PI / 2 && a.hi >= PI / 2) ? 1 : max(s, t) + 4e-16; return meet({min(s, t) - 4e-16, hi}, 0, 1); } // 0<=a<=pi

// upper bound of M(kappa; sin th, cos th) for kappa <= kap and th (degrees) in [t0,t1], 0<=t0<=t1<=90
inline double Uhat(double kap, double t0, double t1) {
  double x = (kap + 0.6) * 1000 + 1e-7; int j = (int)ceil(x); if (j < 0) j = 0; if (j >= NK) return 1e9;
  int i0 = (int)floor(t0 - 1e-7), i1 = (int)ceil(t1 + 1e-7); if (i0 < 0) i0 = 0; if (i1 > 90) i1 = 90; if (i1 == i0) { if (i1 < 90) i1++; else i0--; }
  double m = 0; for (int i = i0; i <= i1; i++) m = max(m, U[i][j]); m *= COSF;
  if (kap <= 0) m = min(m, C3HI); else if (kap <= B0) m = min(m, C3HI + 0.7 * kap + 1e-13);
  return m; }
inline double mass(double kap) { double x = (kap + 0.6) * 1000 + 1e-7; int j = (int)ceil(x); if (j < 0) j = 0; if (j >= NK) return 1e9; return MS[j]; }

struct Grid { int n; vector<double> f, c, s; };   // f_0=0 < ... < f_n = pi
Grid mkgrid(vector<double> f) { Grid G; G.f = f; G.n = (int)f.size() - 1; for (double x : f) { G.c.push_back(cos(x)); G.s.push_back(sin(x)); } G.s[0] = 0; G.s[G.n] = 0; G.c[G.n] = -1; return G; }

struct Rect { I a, p; };                    // rectangle that contains a point of G (components along w^ and orthogonal to it)
struct Feat { I ve, wm, za, zp; double kcap, g; vector<Rect> A; };

// true: V(K)<0 is certified for all data in the box.  stat: 1 = no window, 2 = criterion P<N
static int stat_; static double ratio_;
bool crit(const Feat &F, const Grid &G) {
  const int n = G.n; static double E[2][512], R2[2][512]; bool win = false; double P = 0; stat_ = 0;
  for (int k = 0; k < n; k++) {
      double c0 = G.c[k + 1], c1 = G.c[k], s0 = min(G.s[k], G.s[k + 1]), s1 = (G.f[k] < PI / 2 && G.f[k + 1] > PI / 2) ? 1 : max(G.s[k], G.s[k + 1]);
      I C = {c0 - 1e-15, c1 + 1e-15}, S = {max(s0 - 1e-15, 0.0), min(s1 + 1e-15, 1.0)}; bool upward = c1 > 1e-14; double n1 = 0, n2 = 0, t = 90, a0 = 90, a1 = 90;
      if (upward) { double t1 = F.wm.hi * c1, v = F.ve.hi, q = F.wm.lo * S.lo; n1 = sqrt(v * v + t1 * t1); n2 = sqrt(max(1 - q * q, 0.0)); t = atan2(v, t1) * 180 / PI;
        a0 = atan2(F.ve.lo, t1) * 180 / PI; a1 = atan2(F.ve.hi, F.wm.lo * max(c0, 0.0)) * 180 / PI; }
      I X1 = F.za * C, X2 = F.zp * S;
      for (int side = 0; side < 2; side++) { double kp = min(side == 0 ? up(X1.hi + X2.hi) : up(X1.hi - X2.lo), F.kcap);
        double M = upward ? min(n1 * Uhat(kp, t, t), n2 * Uhat(kp, a0, a1)) : F.ve.hi * Uhat(kp, 90, 90);
        double e = M - F.g + 1e-13; E[side][k] = e; if (e > -1e-9) { win = true; R2[side][k] = mass(kp); P += max(e, 0.0) * R2[side][k] * (G.f[k + 1] - G.f[k]); } } }
  if (!win) { stat_ = 1; return true; }
  if (!(P < 1e6)) return false;
  // N for each point A
  for (const Rect &Q : F.A) { double ax[4], ay[4]; ax[0] = ax[1] = Q.a.lo; ax[2] = ax[3] = Q.a.hi; ay[0] = ay[2] = max(Q.p.lo, 0.0); ay[1] = ay[3] = Q.p.hi;
    static double X[4][513]; for (int m = 0; m < 4; m++) for (int k = 0; k <= n; k++) X[m][k] = G.c[k] * ay[m] - G.s[k] * ax[m];   // cross(u,A) at the nodes 0..n
    double Nmin = 1e300; bool ok = true;
    for (int side = 0; side < 2 && ok; side++) for (int k = 0; k < n && ok; k++) if (E[side][k] > -1e-9) {
          double f0 = side == 0 ? G.f[k] : -G.f[k + 1], f1 = side == 0 ? G.f[k + 1] : -G.f[k], h2 = (f1 - f0) / 2; double R = sqrt(R2[side][k]);
          double bf[3] = {f0, f1, (f0 + f1) / 2}, br[3] = {R, R, R / cos(h2)}; double xs[3][4]; 
          for (int b = 0; b < 3 && ok; b++) for (int m = 0; m < 4; m++) { xs[b][m] = cos(bf[b]) * ay[m] - sin(bf[b]) * ax[m]; if (!(xs[b][m] > 1e-12)) ok = false; }
          if (!ok) break; double N = 0;
          for (int c = 0; c < n; c++) { if (E[0][c] >= 0 || G.f[c] < f1 - 1e-15) continue; double q = 0; bool in = true;
            for (int e = c; e <= c + 1 && in; e++) for (int m = 0; m < 4 && in; m++) { if (X[m][e] < 0) { in = false; break; } for (int b = 0; b < 3; b++) q = max(q, (sin(G.f[e] - bf[b]) + X[m][e] / br[b]) / xs[b][m]); }
            if (!in) break; double h = G.f[c + 1] - G.f[c]; q /= cos(h / 2); if (q > 0) N += h * (-E[0][c]) / (q * q); }
          Nmin = min(Nmin, N); if (!(P * (1 + 1e-9) + 1e-10 < Nmin * (1 - 1e-9))) ok = false; }
    if (ok) { stat_ = 2; ratio_ = P / Nmin; return true; } }
  return false; }

const I T3 = {dn(sqrt(1.0 / 3)), up(sqrt(1.0 / 3))};
static Grid GB;

struct Box { double lo[5], hi[5]; };
static long cnt[8];

// returns true if the box is settled
bool boxB(const Box &x) {
  I y[3]; for (int k = 0; k < 3; k++) y[k] = {x.lo[k], x.hi[k]};
  if (y[0].hi < y[1].lo || y[1].hi < y[2].lo) { cnt[0]++; return true; }                       // order y1>=y2>=y3
  if (y[1].lo + y[2].lo > 1e-14) { cnt[0]++; return true; }                                     // y2+y3<=0 (constructor_A.md, (6.2))
  I d12 = {x.lo[3], x.hi[3]}, d23 = {x.lo[4], x.hi[4]}; if (d12.hi + d23.hi < PI - 1e-12) { cnt[0]++; return true; }
  I d31 = {max(2 * PI - d12.hi - d23.hi - 1e-14, 0.0), min(2 * PI - d12.lo - d23.lo + 1e-14, PI + 1e-14)};
  I one = {1, 1}, r[3]; for (int k = 0; k < 3; k++) r[k] = isqrt(one - sqr(y[k]));
  I s12 = isin(d12), s23 = isin(d23), s31 = isin(d31), c12 = icos(d12), c23 = icos(d23), c31 = icos(d31);
  I S12 = r[0] * r[1] * s12, S23 = r[1] * r[2] * s23, S31 = r[2] * r[0] * s31;
  I h = S23 * y[0] + S31 * y[1] + S12 * y[2]; if (h.lo > 0) { cnt[0]++; return true; }          // -a v in conv F with a>=0
  { // for every i some j!=i satisfies B_ij = r_i y_j - r_j y_i cos D_ij <= 0 (constructor_A.md, (3.5))
    I *cc[3][3]; cc[0][1] = cc[1][0] = &c12; cc[1][2] = cc[2][1] = &c23; cc[0][2] = cc[2][0] = &c31;
    for (int i = 0; i < 3; i++) { int j = (i + 1) % 3, k = (i + 2) % 3; if ((r[i] * y[j] - r[j] * y[i] * (*cc[i][j])).lo > 0 && (r[i] * y[k] - r[k] * y[i] * (*cc[i][k])).lo > 0) { cnt[0]++; return true; } } }
  I C12 = meet(y[0] * y[1] + r[0] * r[1] * c12, -1, 1), C23 = meet(y[1] * y[2] + r[1] * r[2] * c23, -1, 1), C31 = meet(y[2] * y[0] + r[2] * r[0] * c31, -1, 1);
  // distances: |p_i-p_j|^2 = 2-2C
  double D = sqrt(8.0 / 3) - 1e-15; D = max(D, dn(sqrt(max(0.0, 2 - 2 * C12.hi - 1e-15)))); D = max(D, dn(sqrt(max(0.0, 2 - 2 * C23.hi - 1e-15)))); D = max(D, dn(sqrt(max(0.0, 2 - 2 * C31.hi - 1e-15))));
  if (y[2].hi < 0) D = max(D, -4 * y[2].hi / (3 - 2 * C3LO) * (1 - 1e-14));                      // otherwise 4<g,v> <= 3(D-s)-s < 2 c_3 D, s=-y3
  if (2 * C3LO * D >= 3 + y[2].hi + 1e-12) { cnt[1]++; return true; }                            // Minkowski-Radon
  // Lemma A
  I *C[3][3]; C[0][1] = C[1][0] = &C12; C[1][2] = C[2][1] = &C23; C[0][2] = C[2][0] = &C31; I *SS[3][3]; SS[0][1] = SS[1][0] = &S12; SS[1][2] = SS[2][1] = &S23; SS[0][2] = SS[2][0] = &S31;
  double cb = -(1 - B0 * B0) / (1 + B0 * B0) - 1e-14; bool sm[3][3];                              // b<=B0  <=>  C <= -(1-B0^2)/(1+B0^2)
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) sm[i][j] = i != j && C[i][j]->hi <= cb;
  if (sm[1][2]) { cnt[2]++; return true; }                                                       // y3 <= C23 y2 holds because y2+y3<=0, y3<=0, C23<0
  for (int i = 0; i < 3; i++) { int j = (i + 1) % 3, k = (i + 2) % 3; if (sm[i][j] && sm[i][k]) { cnt[2]++; return true; } }
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (sm[i][j]) { I q = y[j] - (*C[i][j]) * y[i]; if (q.hi <= 0) { cnt[2]++; return true; } }
  I S = S12 + S23 + S31;
  static const int PR[3][3] = {{0, 2, 1}, {1, 2, 0}, {0, 1, 2}};
  for (int t = 0; t < 3; t++) { int i = PR[t][0], j = PR[t][1], k = PR[t][2]; I c = *C[i][j];
    if (c.hi > (BMAX * BMAX - 1) / (BMAX * BMAX + 1)) continue;                                   // b<=BMAX
    I rho2 = 0.5 * (one - c); I rho = isqrt(rho2); if (rho.lo < 0.1) continue; I b = isqrt((one + c) / (one - c));
    I d = y[i] - y[j]; I ve = d / (2.0 * rho); { double l = ve.lo, u = ve.hi; if (l < 0) { l = 0; } ve = {min(l, 1.0), min(max(u, -ve.lo), 1.0)}; } // y_i>=y_j up to the box
    I w2 = meet(one - sqr(ve), 0, 1), wm = meet(isqrt(w2), 0, 1); I su = y[i] + y[j];
    I hs = (-0.5) * su / rho; double g = C3LO * max(1.0, D / (2 * rho.hi) * (1 - 1e-15)) + hs.lo - 1e-14;
    Feat F; F.ve = ve; F.wm = wm; F.g = g; F.kcap = b.hi; I dd = {d.lo, d.hi};
    if (wm.lo > 0.02) { I den = rho * wm; F.za = meet((-0.5) * su / den, -b.hi, b.hi); F.zp = meet(0.5 * (*SS[i][j]) / (rho2 * wm), 0, b.hi);
      I ak = T3 * ((y[k] - 0.5 * su - ((*C[i][k]) - (*C[j][k])) * dd / (4.0 * rho2)) / den), pk = T3 * (0.5 * S / (rho2 * wm)); pk.lo = max(pk.lo, 0.0);
      F.A.push_back({ak, pk}); F.A.push_back({T3 * F.za, T3 * F.zp}); }
    else { F.za = {-b.hi, b.hi}; F.zp = {0, b.hi}; }
    if (crit(F, GB)) { cnt[stat_ == 1 ? 3 : 4]++; return true; } }
  return false; }

int runB(double minw, double y3hi, long maxbox) {
  vector<Box> st; Box b0; b0.lo[0] = -0.824; b0.hi[0] = 1; b0.lo[1] = -0.824; b0.hi[1] = 1; b0.lo[2] = -0.824; b0.hi[2] = y3hi; b0.lo[3] = b0.lo[4] = 0; b0.hi[3] = b0.hi[4] = up(PI);
  st.push_back(b0); long tot = 0, un = 0; double smallest = 9; clock_t t0 = clock();
  double vol = 0, V0 = 1; for (int k = 0; k < 5; k++) V0 *= b0.hi[k] - b0.lo[k];
  while (!st.empty()) { Box b = st.back(); st.pop_back(); tot++;
    if (tot % 500000 == 0) { printf("  boxes %ld, open %zu, unsettled %ld, settled part of the volume %.5f, time %.0f s\n", tot, st.size(), un, vol / V0, double(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout); }
    if (boxB(b)) { double v = 1; for (int k = 0; k < 5; k++) v *= b.hi[k] - b.lo[k]; vol += v; continue; } int m = 0; double w = 0; for (int k = 0; k < 5; k++) { double q = (b.hi[k] - b.lo[k]) * (k < 3 ? 1.0 : 0.8); if (q > w) { w = q; m = k; } }
    smallest = min(smallest, w); if (w < minw || tot > maxbox) { un++; if (un <= 12) { printf("UNSETTLED y=(%.5f %.5f %.5f) D12=%.5f D23=%.5f\n", b.lo[0], b.lo[1], b.lo[2], b.lo[3], b.lo[4]); fflush(stdout); } if (un > 2000) { printf("too many unsettled boxes\n"); break; } continue; }
    double mid = (b.lo[m] + b.hi[m]) / 2; Box c = b; c.hi[m] = mid; b.lo[m] = mid; st.push_back(b); st.push_back(c); }
  printf("Lemma B: boxes %ld, unsettled %ld, smallest side %.3g, time %.0f s\n", tot, un, smallest, double(clock() - t0) / CLOCKS_PER_SEC);
  printf("  settled: outside the domain %ld, Minkowski-Radon %ld, Lemma A %ld, no window %ld, criterion P<N %ld\n", cnt[0], cnt[1], cnt[2], cnt[3], cnt[4]);
  printf(un == 0 ? "LEMMA B VERIFIED\n" : "LEMMA B NOT VERIFIED\n"); return un ? 1 : 0; }

// Lemma A: parameters b in [b0,b1], al = zeta_a/b in [-1,1], ve in [0,1]; zeta_p = b sqrt(1-al^2); condition zeta_a |w| >= -b^2 ve
int runA() { long tot = 0, un = 0, nw = 0, cr = 0; double worst = 0; clock_t t0 = clock(); double b = 0.01;
  while (b < B0) { double b1 = min(b * 1.02, B0); vector<double> f; double x = 0; f.push_back(0); while (x < PI - 1e-9) { double h = x < 6 * b ? 0.06 * b : min(0.012 * (1 + 0) * (x / (6 * b)) * (b / 0.03 + 1), 0.05); x += h; if (x > PI - 0.5 * h) x = PI; f.push_back(x); }
    if (f.size() > 510) { printf("grid too large\n"); return 1; } Grid G = mkgrid(f);
    struct Bx { double a0, a1, v0, v1; }; vector<Bx> st; for (int i = 0; i < 20; i++) st.push_back({-1, 1, i / 20.0, (i + 1) / 20.0});
    while (!st.empty()) { Bx q = st.back(); st.pop_back(); tot++; I B = {b, b1}, al = {q.a0, q.a1}, ve = {q.v0, q.v1}, one = {1, 1}; I w = isqrt(meet(one - sqr(ve), 0, 1));
      // condition zeta_a |w| >= -b^2 ve, i.e. al |w| >= -b ve : discard if al.hi*|w| < -b ve for all data
      if (q.a1 < 0 && up(q.a1 * w.lo) < dn(-b1 * q.v1)) continue;
      double alo = q.a0; if (w.lo > 0) alo = max(alo, dn(-b1 * q.v1 / w.lo) - 1e-15); al.lo = min(alo, al.hi);
      Feat F; F.ve = ve; F.wm = w; F.za = B * al; F.zp = B * isqrt(meet(one - sqr(al), 0, 1)); F.kcap = b1; double hs = max((F.za * w).lo, -up(b1 * b1 * q.v1)); F.g = C3LO + hs - 1e-14; F.A.push_back({T3 * F.za, T3 * F.zp});
      if (crit(F, G)) { if (stat_ == 1) nw++; else { cr++; worst = max(worst, ratio_); } continue; }
      double wa = (q.a1 - q.a0) , wv = (q.v1 - q.v0) * 2; if (max(wa, wv) < 1e-5) { un++; if (un < 10) printf("UNSETTLED b=%.5f al=%.6f ve=%.6f\n", b, q.a0, q.v0); if (un > 100) break; continue; }
      if (wa >= wv) { double m = (q.a0 + q.a1) / 2; st.push_back({q.a0, m, q.v0, q.v1}); st.push_back({m, q.a1, q.v0, q.v1}); } else { double m = (q.v0 + q.v1) / 2; st.push_back({q.a0, q.a1, q.v0, m}); st.push_back({q.a0, q.a1, m, q.v1}); } }
    if (un > 100) break; b = b1; }
  printf("Lemma A (0.01<=b<=%.2f): boxes %ld, unsettled %ld, no window %ld, criterion %ld, largest quotient P/N %.3f, time %.0f s\n", B0, tot, un, nw, cr, worst, double(clock() - t0) / CLOCKS_PER_SEC);
  printf(un == 0 ? "LEMMA A VERIFIED\n" : "LEMMA A NOT VERIFIED\n"); return un ? 1 : 0; }

int main(int argc, char **argv) {
  FILE *f = fopen("table.bin", "rb"); if (!f) { printf("table.bin is missing\n"); return 2; } size_t r = fread(U, 8, 91 * NK, f); r += fread(MS, 8, NK, f); fclose(f); if (r != (size_t)(92 * NK)) return 2;
  printf("Curated by Paata Ivanisvili\n");
  { vector<double> g; int n = 90; for (int i = 0; i <= n; i++) g.push_back(i == n ? PI : PI * i / n); GB = mkgrid(g); }
  if (argc > 1 && argv[1][0] == 'A') return runA();
  double minw = argc > 2 ? atof(argv[2]) : 1e-4; long mb = argc > 3 ? atol(argv[3]) : 2000000000L; return runB(minw, 0.0, mb); }
