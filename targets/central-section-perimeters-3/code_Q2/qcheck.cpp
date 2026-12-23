// Curated by Paata Ivanisvili
// Interval verification of (Q0), (Q1), (Q2) of Theorem 9 in NOTE_A4.md, written from the text of its Sections 4 and 5. Explanation: ../Q_CHECK.md.
// usage: qcheck certificate lower_table EL MU [part nparts target]     (formats: Q_CHECK.md, Section 2)
// build: g++ -O3 -march=native -frounding-math -ffp-contract=off -o qcheck qcheck.cpp
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;

// ===== interval arithmetic; the rounding mode is "upward" during the whole run; an interval [lo,hi] is stored as (a,b)=(-lo,hi) =====
struct I { double a, b; I() : a(0), b(0) {} I(double x) : a(-x), b(x) {} I(double l, double h) : a(-l), b(h) {} };
static inline double lo(const I &x) { return -x.a; }
static inline double hi(const I &x) { return x.b; }
static inline double mx(double p, double q) { return p > q ? p : q; }
static inline I operator+(const I &x, const I &y) { I r; r.a = x.a + y.a; r.b = x.b + y.b; return r; }
static inline I operator-(const I &x) { I r; r.a = x.b; r.b = x.a; return r; }
static inline I operator-(const I &x, const I &y) { I r; r.a = x.a + y.b; r.b = x.b + y.a; return r; }
static inline I operator*(const I &x, const I &y) {
  double na = -x.a, nb = -x.b; I r;
  r.b = mx(mx(x.a * y.a, na * y.b), mx(nb * y.a, x.b * y.b));      // max of the four products of end points, rounded up
  r.a = mx(mx(na * y.a, x.a * y.b), mx(x.b * y.a, nb * y.b));      // max of their negatives, rounded up
  return r;
}
static inline I inv(const I &y) { if (!(lo(y) > 0)) { fprintf(stderr, "inv: interval not positive\n"); exit(2); } I r; r.b = 1.0 / lo(y); r.a = (-1.0) / hi(y); return r; }
static inline I operator/(const I &x, const I &y) { return x * inv(y); }
static inline I &operator+=(I &x, const I &y) { x.a += y.a; x.b += y.b; return x; }
static inline I hull(const I &x, const I &y) { I r; r.a = mx(x.a, y.a); r.b = mx(x.b, y.b); return r; }
static inline I pm(double r) { I z; z.a = r; z.b = r; return z; }                                  // [-r,r]
static inline double mag(const I &x) { return mx(x.a, x.b); }                                        // sup |x|  (x.a>=-hi: correct, one of them is the maximum)
static inline I sq(const I &x) { double m = mag(x); I r; r.b = m * m; double l = lo(x) > 0 ? lo(x) : (hi(x) < 0 ? -hi(x) : 0); r.a = l > 0 ? (-l) * l : 0; return r; }
static inline I sqrtI(const I &x) { if (!(lo(x) >= 0)) { fprintf(stderr, "sqrt\n"); exit(2); } double l = sqrt(lo(x)); l = l > 0 ? nextafter(l, -1.0) : 0; return I(l, sqrt(hi(x))); }
static const I PI(3.141592653589793, 3.1415926535897936);                                             // consecutive doubles
static I exp1(double x) {                                                                              // e^x for |x|<=8
  if (!(fabs(x) <= 8)) { fprintf(stderr, "exp range\n"); exit(2); }
  I t(x / 256), s(1.0), p(1.0); for (int n = 1; n <= 9; n++) { p = p * t / I((double)n); s += p; }     // |t|<=1/32, remainder < 32^-10/10!*1.1 < 1e-21
  s += pm(1e-20); for (int i = 0; i < 8; i++) s = sq(s); return s;
}
static I expI(const I &x) { return I(lo(exp1(lo(x))), hi(exp1(hi(x)))); }
static I logI(const I &s) { double l0 = log(hi(s)); I r = s / exp1(l0); I a = I(1.0) - inv(I(lo(r))), b = I(hi(r)) - I(1.0); return I(l0) + I(lo(a), hi(b)); }   // 1-1/r <= log r <= r-1
static I cosS(const I &x) { I s(1.0), p(1.0), x2 = sq(x); for (int n = 1; n <= 10; n++) { p = p * x2 / I((2. * n - 1) * (2. * n)); s += (n & 1) ? -p : p; } return s + pm(1e-20); } // 0<=x<=0.8
static I sinS(const I &x) { I s = x, p = x, x2 = sq(x); for (int n = 1; n <= 10; n++) { p = p * x2 / I((2. * n) * (2. * n + 1)); s += (n & 1) ? -p : p; } return s + pm(1e-20); }
struct Trig { int N; vector<I> c;                                                                      // cos(pi j/N), 0<=j<2N, N divisible by 4
  Trig(int n) : N(n), c(2 * n) { for (int j = 0; j < 2 * N; j++) { int k = j > N ? 2 * N - j : j; bool neg = k > N / 2; if (neg) k = N - k;
      I v = 4 * k <= N ? cosS(PI * I((double)k) / I((double)N)) : sinS(PI * I((double)(N / 2 - k)) / I((double)N)); c[j] = neg ? -v : v; } }
  I C(long j) const { return c[((j % (2 * N)) + 2 * N) % (2 * N)]; } I S(long j) const { return C(j - N / 2); } };

// ===== truncated power series in delta = v - vc =====
const int K = 8;
struct S { I c[K + 1]; };
static S cst(const I &x) { S r; r.c[0] = x; return r; }
static S operator+(const S &x, const S &y) { S r; for (int n = 0; n <= K; n++) r.c[n] = x.c[n] + y.c[n]; return r; }
static S operator-(const S &x, const S &y) { S r; for (int n = 0; n <= K; n++) r.c[n] = x.c[n] - y.c[n]; return r; }
static S operator*(const S &x, const S &y) { S r; for (int i = 0; i <= K; i++) for (int j = 0; i + j <= K; j++) r.c[i + j] += x.c[i] * y.c[j]; return r; }
static S operator*(const I &x, const S &y) { S r; for (int n = 0; n <= K; n++) r.c[n] = x * y.c[n]; return r; }
static S sqrtS(const S &x) { S r; r.c[0] = sqrtI(x.c[0]); I h = inv(I(2.0) * r.c[0]); for (int n = 1; n <= K; n++) { I t = x.c[n]; for (int i = 1; i < n; i++) t = t - r.c[i] * r.c[n - i]; r.c[n] = t * h; } return r; }
static S invS(const S &x) { S r; r.c[0] = inv(x.c[0]); for (int n = 1; n <= K; n++) { I t; for (int i = 1; i <= n; i++) t += x.c[i] * r.c[n - i]; r.c[n] = -(t * r.c[0]); } return r; }

// ===== values with first and second derivative in one variable =====
struct J { I f, d, e; J() {} J(const I &x) : f(x) {} J(double x) : f(x) {} J(const I &x, const I &y, const I &z) : f(x), d(y), e(z) {} };
static J operator+(const J &x, const J &y) { return J(x.f + y.f, x.d + y.d, x.e + y.e); }
static J operator-(const J &x, const J &y) { return J(x.f - y.f, x.d - y.d, x.e - y.e); }
static J operator*(const J &x, const J &y) { return J(x.f * y.f, x.d * y.f + x.f * y.d, x.e * y.f + I(2.0) * x.d * y.d + x.f * y.e); }
static J operator-(const J &x) { return J(-x.f, -x.d, -x.e); }

// ===== certificate =====
// the certificate is a polynomial in s and q; s = y, or s = rho-1 if VARW; d/dy = (ds/dy) d/ds with ds/dy = 1 or rho
// mu; h = sum Hc[i] s^i (i<=DH); g_j = sum Gc[i][j] s^i (i<=DG, j=1..JM); F = sum Pc[i][k] s^i q^k (i<=PY,k<=PJ), q = X/(1+X); e = sum Ec[i][k] s^i q^k (i<=EY,k<=EJ)
const int JMAX = 6, DMAX = 7; static int DH, JM, DG, PY, PJ, EY, EJ; static bool VARW = false; static double Mu, Hc[DMAX], Gc[DMAX][JMAX], Pc[DMAX][DMAX], Ec[DMAX][DMAX]; static I MUST, BETA1;
template <class T> static T horner(const double *a, int st, int n, const T &y) { T r(a[n * st]); for (int i = n - 1; i >= 0; i--) r = T(a[i * st]) + y * r; return r; }                       // sum a[i st] y^i
template <class T> static T hornerd(const double *a, int st, int n, const T &y) { if (n == 0) return T(0.0); T r(I((double)n) * I(a[n * st])); for (int i = n - 1; i >= 1; i--) r = T(I((double)i) * I(a[i * st])) + y * r; return r; }   // its derivative
template <class T> static T var(const T &y, const T &rho) { return VARW ? rho - T(1.0) : y; }
template <class T> static T dvar(const T &rho) { return VARW ? rho : T(1.0); }
template <class T> static T hf(const T &s) { return horner(Hc, 1, DH, s); }                             // h
template <class T> static T hp(const T &s, const T &rho) { return dvar(rho) * hornerd(Hc, 1, DH, s); }   // dh/dy
template <class T> static T gf(int j, const T &s) { return horner(&Gc[0][j], JMAX, DG, s); }
template <class T> static T gp(int j, const T &s, const T &rho) { return dvar(rho) * hornerd(&Gc[0][j], JMAX, DG, s); }
// polynomials sum A[i][k] y^i q^k: value, derivatives with respect to the two variables
template <class T> static void poly(const double A[DMAX][DMAX], int ny, int nq, const T &y, const T &q, T &F, T &Fy, T &Fq) {
  T r[DMAX], rq[DMAX]; for (int i = 0; i <= ny; i++) { r[i] = horner(A[i], 1, nq, q); rq[i] = hornerd(A[i], 1, nq, q); }
  F = r[ny]; Fq = rq[ny]; for (int i = ny - 1; i >= 0; i--) { F = r[i] + y * F; Fq = rq[i] + y * Fq; }
  Fy = T(0.0); for (int i = ny; i >= 1; i--) Fy = T((double)i) * r[i] + y * Fy; }

// ===== the basic functions of (v,psi); X = e^v-1, C^2 = 1+X c^2, W = X c^2/C^2 (so xi^2/C^2 = W, C^-2 = 1-W) =====
// even: 0 s2/C  1 c2/(1+C)  2 X s2c2  3 c2(1+X s2)  4 s2/C^3  5 2 s2c2+c2^2/2  6 s2c2  7 c2(1+C+C^2)/(C^3(1+C))
//       BP+j c2 W^j   BQ+j c2 W^(j-1)((2j+1)-2jW) [= gamma_j C^2]   BC+j gamma_j c2   BS+j gamma_j s2   (j=1..JMAX);   means only: BM c2(C+2)/(C(1+C)^2)  BM+1 2/(C(1+C))  BM+2 c2(2C+1)/(C^3(1+C)^2)
// odd:  NE sc/C^3   NE+1 2sc(c2-s2)-c2 sc   BO+j gamma_j sc
const int BP = 7, BQ = BP + JMAX, BC = BQ + JMAX, BS = BC + JMAX, BM = BS + JMAX + 1, NE = BM + 3, BO = NE + 1, NB = BO + JMAX + 1, MM = 48, NS = 128; int NF = 256;
static Trig *TS, *TF;
static void basics(const S &X, int k, S B[NB]) {                                                      // at psi_k = pi k/NS
  I c = TS->C(k), s = TS->S(k), c2 = sq(c), s2 = sq(s), sc = s * c, s2c2 = sq(sc); S one = cst(1.0), C2 = one + c2 * X, C = sqrtS(C2), Ci = invS(C), Ci2 = Ci * Ci, Ci3 = Ci2 * Ci, ip = invS(one + C), W = (c2 * X) * Ci2;
  B[0] = s2 * Ci; B[1] = c2 * ip; B[2] = s2c2 * X; B[3] = cst(c2) + B[2]; S Wp = one;
  for (int j = 1; j <= JM; j++) { S G = Wp * (cst(I(2. * j + 1)) - I(2. * j) * W), g = c2 * (G * Ci2); Wp = Wp * W; B[BP + j] = c2 * Wp; B[BQ + j] = c2 * G; B[BC + j] = c2 * g; B[BS + j] = s2 * g; B[BO + j] = sc * g; }
  B[4] = s2 * Ci3; B[5] = cst(I(2.0) * s2c2 + I(0.5) * sq(c2)); B[6] = cst(s2c2); B[7] = c2 * ((one + C + C2) * Ci3 * ip);
  B[BM] = c2 * ((C + cst(2.0)) * Ci * ip * ip); B[BM + 1] = I(2.0) * (Ci * ip); B[BM + 2] = c2 * ((I(2.0) * C + one) * Ci3 * ip * ip);
  B[NE] = sc * Ci3; B[NE + 1] = cst(I(2.0) * sc * (c2 - s2) - c2 * sc);
}
// sup of |basic| on the complex domain |v-vc|<=R, |Im 2psi|<=eta, ch=cosh eta, sh=sinh eta  (Q_CHECK.md, Section 3)
static void supbasic(double vc, double R, double ch, double sh, double M[NB]) {
  I e = exp1(vc), eR = exp1(R), Emax = e * eR, Emin = e * (I(1.0) - I(R)) * (I(1.0) - I(0.5) * sq(I(R))), Ei = Emax * I(R), kap = I(0.5) * (I(1.0) + I(ch));
  I r1 = I(0.5) * ((I(1.0) + I(ch)) - (I(ch) - I(1.0)) * Emax) - I(0.5) * Ei * I(sh), r2 = I(0.5) * ((I(1.0) - I(ch)) + Emin * (I(1.0) + I(ch))) - I(0.5) * Ei * I(sh);
  double m2 = min(lo(r1), lo(r2)); if (!(m2 > 0.1)) { fprintf(stderr, "supbasic %g %g %g\n", vc, R, m2); exit(2); }
  I m(m2), i2 = inv(m), i1 = inv(sqrtI(m)), i3 = i2 * i1, Xm = Emax + I(1.0), Cm = sqrtI(I(1.0) + Xm * kap), om = I(1.0) + i2, wp(1.0), sc = I(0.5) * I(ch);
  M[0] = hi(kap * i1); M[1] = hi(kap); M[2] = hi(Xm * sq(kap)); M[3] = hi(kap + Xm * sq(kap));
  for (int j = 1; j <= JM; j++) { I G = wp * (I(2. * j + 1) + I(2. * j) * om); wp = wp * om; M[BP + j] = hi(kap * wp); M[BQ + j] = hi(kap * G); M[BC + j] = M[BS + j] = hi(sq(kap) * G * i2); M[BO + j] = hi(sc * kap * G * i2); }
  M[4] = hi(kap * i3); M[5] = hi(I(2.5) * sq(kap)); M[6] = hi(sq(kap)); M[7] = hi(kap * (I(1.0) + Cm + sq(Cm)) * i3); M[BM] = hi(kap * (Cm + I(2.0)) * i1); M[BM + 1] = hi(I(2.0) * i1); M[BM + 2] = hi(kap * (I(2.0) * Cm + I(1.0)) * i3);
  M[NE] = hi(sc * i3); M[NE + 1] = hi(I(2.0) * sc * I(ch) + kap * sc);
}

// index of a basic function that occurs for the given JM
static bool used(int b) { if (b <= BP) return true; if (b <= BS + JMAX) return (b - BP - 1) % JMAX < JM; if (b <= BO) return b >= BM; return b - BO <= JM; }
// ===== all data of one v-cell =====
struct VCell { double v1, v2; vector<I> V[2][NB], C0[NB], C1[NB], C2[NB], P1[NB], P2[NB]; double r0[NB], r1[NB], r2[NB], rp1[NB], rp2[NB]; I mean[2][NE]; J meanc[NE]; };
static double powi(double x, int n) { double r = 1; for (int i = 0; i < n; i++) r *= x; return r; }      // upper bound for x>=0
static void build(VCell &D, double v1, double v2) {
  D.v1 = v1; D.v2 = v2; double vc = 0.5 * (v1 + v2), H = mx(v2 - vc, vc - v1);                         // exact for dyadic v1, v2
  S X; I f = exp1(vc); for (int n = 0; n <= K; n++) { X.c[n] = f; f = f / I(n + 1.0); } X.c[0] = X.c[0] - I(1.0);
  static vector<vector<S>> smp(NS / 2 + 1, vector<S>(NB)); for (int k = 0; k <= NS / 2; k++) basics(X, k, smp[k].data());
  double M1[NB] = {0}, M2[NB] = {0}; const double R1 = 0.3, R2 = 0.02; supbasic(vc, R1, 1.0251, 0.2251, M1); supbasic(vc, R2, 1.25, 0.75, M2);   // e^-eta = 0.8 (cosh eta = 1.025, sinh eta = 0.225, rounded up) and 0.5
  double q = H / R1; if (!(q <= 0.06)) { fprintf(stderr, "v-cell too large\n"); exit(2); }
  double tq[3] = {1.2 * powi(q, K + 1), 1.2 * (K + 1) * powi(q, K + 1) / -(-H), 1.2 * (K + 1) * K * powi(q, K + 1) / -((-H) * H)};     // sums over n>K of (1, n/H, n(n-1)/H^2) q^n
  const double sr[4] = {40, 720, 19360, 694080};                                                         // sums over m>=1 of 2 m (2m)^a 0.8^m, a=0..3
  double t49[4]; for (int a = 0; a < 4; a++) t49[a] = 6 * powi(98, a) * 49 * 0x1p-49;                       // >= sums over m>48 of 2 m (2m)^a 2^-m
  double hf2 = 0.5 * hi(PI / I(2.0 * NF));
  for (int b = 0; b < NB; b++) { if (!used(b)) continue;
    bool odd = b >= NE; static I A[MM + 1][K + 1];
    for (int m = 0; m <= MM; m++) for (int n = 0; n <= K; n++) { I t;
        if (odd) { for (int k = 1; k < NS / 2; k++) t += smp[k][b].c[n] * TS->S(2L * m * k); t = I(4.0 / NS) * t; }
        else { t = smp[0][b].c[n] + smp[NS / 2][b].c[n] * I((m & 1) ? -1.0 : 1.0); for (int k = 1; k < NS / 2; k++) t += I(2.0) * smp[k][b].c[n] * TS->C(2L * m * k); t = I((m ? 2.0 : 1.0) / NS) * t; }
        A[m][n] = t + pm(5 * M2[b] * powi(50, n) * powi(0.5, NS - m)); }                                  // aliasing
    if (!odd) { I p[2], Hn(1.0), HH(H); double r = 0, rv = 0, rvv = 0;
      for (int n = 0; n <= K; n++) { I t = A[0][n]; p[0] += (n & 1) ? -(t * Hn) : t * Hn; p[1] += t * Hn; double g = mag(t);
        if (n >= 1) r += g * powi(H, n); if (n >= 2) rv += n * g * powi(H, n - 1); if (n >= 3) rvv += n * (n - 1) * g * powi(H, n - 2); Hn = Hn * HH; }
      for (int i = 0; i < 2; i++) D.mean[i][b] = p[i] + pm(M1[b] * tq[0]);
      D.meanc[b] = J(A[0][0] + pm(r + M1[b] * tq[0]), A[0][1] + pm(rv + M1[b] * tq[1]), I(2.0) * A[0][2] + pm(rvv + M1[b] * tq[2])); }
    if (b >= BM && b < NE) continue;
    double Ab[4][K + 1]; for (int a = 0; a < 4; a++) for (int n = 0; n <= K; n++) { double t = 0; for (int m = 1; m <= MM; m++) t += m * powi(2. * m, a) * mag(A[m][n]); Ab[a][n] = t + M2[b] * powi(50, n) * t49[a]; }
    double tail0 = 0, at1 = 0, at2 = 0, at3 = 0, d0 = 0, d1 = 0, d2 = 0, e1 = 0, e2 = 0, p1 = 0, p2 = 0;
    for (int n = 0; n <= K; n++) { double Hn = powi(H, n); tail0 += M2[b] * powi(50, n) * t49[0] * Hn; at1 += Ab[1][n] * Hn; at2 += Ab[2][n] * Hn; at3 += Ab[3][n] * Hn;
      if (n >= 1) { d0 += Ab[0][n] * Hn; p1 += Ab[1][n] * Hn; p2 += Ab[2][n] * Hn; e1 += n * Ab[1][n] * powi(H, n - 1); }
      if (n >= 2) { d1 += n * Ab[0][n] * powi(H, n - 1); e2 += n * (n - 1) * Ab[1][n] * powi(H, n - 2); } if (n >= 3) d2 += n * (n - 1) * Ab[0][n] * powi(H, n - 2); }
    double m1 = M1[b], tn0 = M2[b] * t49[0], tn1 = M2[b] * 50 * t49[0], tn2 = 2 * M2[b] * 2500 * t49[0], tq1 = M2[b] * t49[1], tq2 = M2[b] * t49[2];   // truncated modes of the orders 0,1,2
    D.r0[b] = d0 + sr[0] * m1 * tq[0] + tn0 + hf2 * (at1 + sr[1] * m1 * tq[0]);
    D.r1[b] = d1 + sr[0] * m1 * tq[1] + tn1 + hf2 * (e1 + sr[1] * m1 * tq[1]);
    D.r2[b] = d2 + sr[0] * m1 * tq[2] + tn2 + hf2 * (e2 + sr[1] * m1 * tq[2]);
    D.rp1[b] = p1 + sr[1] * m1 * tq[0] + tq1 + hf2 * (at2 + sr[2] * m1 * tq[0]);
    D.rp2[b] = p2 + sr[2] * m1 * tq[0] + tq2 + hf2 * (at3 + sr[3] * m1 * tq[0]);
    vector<I> cf[7]; for (auto &x : cf) x.assign(MM + 1, I());
    for (int m = 1; m <= MM; m++) { I Hn(1.0), s0, s1; for (int n = 0; n <= K; n++) { I t = A[m][n] * Hn; s1 += t; s0 += (n & 1) ? -t : t; Hn = Hn * I(H); }
      double dm = m; cf[0][m] = I(dm) * s0; cf[1][m] = I(dm) * s1; cf[2][m] = I(dm) * A[m][0]; cf[3][m] = I(dm) * A[m][1]; cf[4][m] = I(2 * dm) * A[m][2]; cf[5][m] = I(2 * dm * dm) * A[m][0]; cf[6][m] = I(-4 * dm * dm * dm) * A[m][0]; if (!odd) cf[5][m] = -cf[5][m]; }
    vector<I> *out[7] = {&D.V[0][b], &D.V[1][b], &D.C0[b], &D.C1[b], &D.C2[b], &D.P1[b], &D.P2[b]};
    for (int i = 0; i < 7; i++) { bool useS = odd != (i == 5); out[i]->assign(NF + 1, I()); double ex = i < 2 ? tail0 + sr[0] * m1 * tq[0] : 0;
      for (int k = 0; k <= NF; k++) { I t; for (int m = 1; m <= MM; m++) t += cf[i][m] * (useS ? TF->S((long)m * k) : TF->C((long)m * k)); (*out[i])[k] = t + pm(ex); } }
  }
}

// ===== the functions l_0, l_11, l_22, l_d =====
template <class T> static void ells(const T &y, const T &rho, const T &X, const T &E, const T &q, const T *m, T L[4]) {      // E=1+X, q=X/(1+X), dq/dX=(1-q)^2
  T one(1.0), w = rho - one, sv = var(y, rho), h = hf(sv), h1 = hp(sv, rho), F, Fy, Fq, e, ey, eq; poly(Pc, PY, PJ, sv, q, F, Fy, Fq); poly(Ec, EY, EJ, sv, q, e, ey, eq); Fy = dvar(rho) * Fy; ey = dvar(rho) * ey; T dq = (one - q) * (one - q), FX = Fq * dq, eX = eq * dq;
  T z = -(rho * m[0]) + T(Mu) * rho * m[1], Gc2(0.0), Gs2(0.0); for (int j = 1; j <= JM; j++) { T g = gf(j - 1, sv); z = z + gp(j - 1, sv, rho) * m[BP + j] + g * m[BQ + j]; Gc2 = Gc2 + g * m[BC + j]; Gs2 = Gs2 + g * m[BS + j]; }
  T s16(I(0.0625)), hh(0.5);
  L[0] = w * z + s16 * w * (h1 * X + h * (T(4.0) + T(3.0) * X)) + hh * rho * (T(2.0) * rho - one) + hh * rho * w + X * Fy + (T(2.0) + X) * F + T(2.0) * E * (F + X * FX);
  T k1 = hh * rho * w * m[BM];
  L[1] = -k1 - T(I(0.1875)) * w * h - w * Gc2 + hh * e - T(3.0) * F - T(2.0) * X * FX;
  L[2] = -k1 + hh * rho * (T(4.0) * rho - T(3.0)) * m[BM + 1] - E * rho * w * m[BM + 2] - T(2.0) * rho * w * m[4] - s16 * w * h - w * Gs2 + hh * e + hh * X * (T(2.0) * e + ey) + E * (e + X * eX) - F;
  L[3] = -(T(2.0) * e) - X * eX;
}
// coefficients in y of the basic functions in z_0, z_11, z_22, z_12, z_d
const int NC = 7 + 4 * JMAX;                    // 0 -rho  1 mu rho  2 h'/2+2h  3 -h/2  4 -3h/2  5 -2rho  6 h   7.. g_j'   7+JMAX.. g_j   7+2JMAX.. -g_j   7+3JMAX.. -2g_j
template <class T> static void coefs(const T &y, const T &rho, T c[NC]) {
  T sv = var(y, rho), h = hf(sv), h1 = hp(sv, rho); c[0] = -rho; c[1] = T(Mu) * rho; c[2] = T(0.5) * h1 + T(2.0) * h; c[3] = -(T(0.5) * h); c[4] = -(T(1.5) * h); c[5] = -(T(2.0) * rho); c[6] = h;
  for (int j = 0; j < JM; j++) { T g = gf(j, sv); c[7 + j] = gp(j, sv, rho); c[7 + JMAX + j] = g; c[7 + 2 * JMAX + j] = -g; c[7 + 3 * JMAX + j] = -(T(2.0) * g); } }
struct Term { int c, b; };
static vector<Term> ZT[5];                                                                              // z_0, z_11, z_22, z_12, z_d as sums of coefficient * basic function
static void setterms() { ZT[0] = {{0, 0}, {1, 1}, {2, 2}, {3, 3}}; ZT[1] = {{4, 6}}; ZT[2] = {{5, 4}, {6, 5}}; ZT[3] = {{5, NE}, {6, NE + 1}}; ZT[4] = {{0, 7}};
  for (int j = 0; j < JM; j++) { ZT[0].push_back({7 + j, BP + 1 + j}); ZT[0].push_back({7 + JMAX + j, BQ + 1 + j}); ZT[1].push_back({7 + 2 * JMAX + j, BC + 1 + j}); ZT[2].push_back({7 + 2 * JMAX + j, BS + 1 + j}); ZT[3].push_back({7 + 3 * JMAX + j, BO + 1 + j}); } }

// ===== planar upper bound (PLANAR_UPPER.md, Theorem U(a)):  a(S) <= lam*pi - 2 rho log Sigma(lam,x) if Sigma > 2|x|exp(lam*xhat);  T = x^2 =====
static vector<I> Bk; 
static I sigma0(double lam) { static map<double, I> mem; auto it = mem.find(lam); if (it != mem.end()) return it->second;
  I s, t(1.0), L(lam); for (int k = 0; k <= 45; k++) { s += t * Bk[k]; t = t * L / I(k + 1.0); } s += pm(hi(I(2.0) * t * exp1(lam))); s = L * s; mem[lam] = s; return s; }
static I sigma1(double lam, const I &T) { I P2 = I(1.0) + T, P = sqrtI(P2), q = T / P2, A = T / (P + I(1.0)), L(lam), L2 = sq(L), t = L, s = L * A, qj(1.0); const int JJ = 14;   // P-1 = T/(P+1)
  for (int j = 1; j <= JJ; j++) { qj = qj * q; A = (I(2. * j) * A - P * qj) / I(2. * j - 1); t = t * L2 / I((2. * j) * (2. * j + 1)); s += t * A; }
  t = t * L2 / I((2. * JJ + 2) * (2. * JJ + 3)); s += pm(hi(I(hi(P)) * t * exp1(lam))); return I(2.0) * s; }
static double Bf[60];
static double sigf(double l, double x) { double s = 0, t = 1; for (int k = 0; k < 40; k++) { s += t * Bf[k]; t *= l / (k + 1); } double P = sqrt(1 + x * x), q = x * x / P / P, A = P - 1, r = l * A, qj = 1; t = l;
  for (int j = 1; j < 14; j++) { qj *= q; A = (2 * j * A - P * qj) / (2 * j - 1); t *= l * l / (2. * j) / (2. * j + 1); r += t * A; } return l * s + 2 * r; }
const int TR = 70, TX = 84; static double Lam[TR + 1][TX + 1];                                          // floating point table of good lambdas (no rigour needed)
static void lamtable() { for (int i = 0; i <= TR; i++) for (int k = 0; k <= TX; k++) { double r = .55 + .01 * i, x = k / 40., a = .3, b = 3.5;
      auto u = [&](double l) { return l * 3.14159265358979 - 2 * r * log(sigf(l, x)); }; for (int it = 0; it < 60; it++) { double p = a + (b - a) / 3, q = b - (b - a) / 3; if (u(p) < u(q)) b = q; else a = p; }
      double l = .5 * (a + b); while (sigf(l, x) - 2 * x * exp(l * x / sqrt(1 + x * x)) < 1e-3 && l < 3.6) l += .002; Lam[i][k] = l; } }
static double lamguess(double r, double x) { double a = (r - .55) * 100, b = x * 40; int i = min(max((int)a, 0), TR - 1), k = min((int)b, TX - 1); a -= i; b -= k; double l = (1 - a) * ((1 - b) * Lam[i][k] + b * Lam[i][k + 1]) + a * ((1 - b) * Lam[i + 1][k] + b * Lam[i + 1][k + 1]); return floor(l * 1024 + .5) / 1024; }

// ===== lower bound: L(rho0) = linear interpolation in rho0 of the table (constant outside the nodes) - EL.  As a function of y = log rho0 it is concave on
//       every interval between nodes where it decreases, so it lies above the linear interpolation in y of its values at the ends of a cell; for increasing pieces see "Lerr" =====
static vector<double> Lr, Lv; static double EL;
static int Lseg(double r) { return (int)(upper_bound(Lr.begin(), Lr.end(), r) - Lr.begin()) - 1; }
static double lowerL(const I &rho, int seg) { if (seg < 0) return lo(I(Lv[0]) - I(EL)); if (seg >= (int)Lr.size() - 1) return lo(I(Lv.back()) - I(EL));           // value at rho of the affine function of the segment
  I t = (rho - I(Lr[seg])) / (I(Lr[seg + 1]) - I(Lr[seg])); return lo(I(Lv[seg]) + t * (I(Lv[seg + 1]) - I(Lv[seg])) - I(EL)); }
static double Lerr(double rhohi, int seg, const I &h8y) { if (seg < 0 || seg >= (int)Lr.size() - 1) return 0; double sl = hi((I(Lv[seg + 1]) - I(Lv[seg])) / (I(Lr[seg + 1]) - I(Lr[seg]))); return sl > 0 ? hi(h8y * I(sl) * I(rhohi)) : 0; }
// ===== beta(nu) of (6.1): alpha - sin(alpha) = pi/2 (1-1/b), b = sqrt(pi^2/4-nu^2), beta = b cos(alpha); lower bound for nu in [1,M_*], 0 if none is found =====
static I sinB(double a) { I t(a / 4); I s = sinS(t), c = cosS(t); for (int i = 0; i < 2; i++) { I s2 = I(2.0) * s * c; c = I(1.0) - I(2.0) * sq(s); s = s2; } return s; }     // 0<=a<=3.2
static I cosB(double a) { I s = sinB(.5 * a); return I(1.0) - I(2.0) * sq(s); }
static double betalow(double n1, double n2) { I b1 = sq(PI) / I(4.0) - sq(I(n1)), b2 = sq(PI) / I(4.0) - sq(I(n2)); if (!(lo(b1) >= 1) || !(lo(b2) > 0.9)) return 0;      // for nu in [n1,n2]: b >= b(n2), alpha <= alpha(n1)
  I k = PI / I(2.0) * (I(1.0) - inv(sqrtI(b1))); double a = 0, c = 1.5707; for (int i = 0; i < 60; i++) { double m = .5 * (a + c); if (lo(I(m) - sinB(m) - k) >= 0) c = m; else a = m; }
  if (!(lo(I(c) - sinB(c) - k) >= 0)) return 0; double r = lo(sqrtI(b2) * cosB(c)); return r > 0 ? r : 0; }

static double best[3] = {9, 9, 9}; static double bestat[3][2];
// upper bound of the admissible X on the cell rho in [r1,r2]: X <= rho^2/mu_*^2-1, and X <= rho^2/beta(rho)^2 for rho >= 1 (beta increases)
static double Xadmiss(const I &r1, const I &r2) { double x = hi(sq(r2 / MUST) - I(1.0)); if (lo(r1) >= 1) { double b = betalow(lo(r1), hi(r2)); if (b > 0.3) x = min(x, hi(sq(r2 / I(b)))); } return x > 0 ? x : 0; }
const int NBETA = 128; static vector<double> cb, sb; static double trigerr;                              // beta_k = k pi/(2 NBETA), doubles near cos 2beta, sin 2beta

// returns the mask of the tests that could not be proved on the cell [y1,y2] x [D.v1,D.v2]; need: mask of the tests to do; target: required lower bound
static int test(const VCell &D, double y1, double y2, int need, double target, double *val) {
  static vector<double> We[2][2]; const I hyI = I(y2) - I(y1), hvI = I(D.v2) - I(D.v1), hfI = PI / I(2.0 * NF); double yy[2] = {y1, y2};
  I yc(y1, y2), rhoc = expI(yc), Ec_ = expI(I(D.v1, D.v2)); I rho[2] = {exp1(y1), exp1(y2)}, E[2] = {exp1(D.v1), exp1(D.v2)}, X[2] = {E[0] - I(1.0), E[1] - I(1.0)}; if (lo(X[0]) < 0) X[0] = I(0.0, hi(X[0]));
  // --- l at the corners and their second derivatives on the cell
  I lc[2][2][4]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) ells<I>(I(yy[i]), rho[i], X[j], E[j], I(1.0) - inv(E[j]), D.mean[j], lc[i][j]);
  J ly[4], lvj[4]; { J m[NE]; for (int b = 0; b < NE; b++) m[b] = J(D.meanc[b].f); I Xc = Ec_ - I(1.0), qc = I(1.0) - inv(Ec_); J Y(yc, I(1.0), I(0.0)), R(rhoc, rhoc, rhoc); ells<J>(Y, R, J(Xc), J(Ec_), J(qc), m, ly);
    J XV(Xc, Ec_, Ec_), EV(Ec_, Ec_, Ec_), QV(qc, I(1.0) - qc, -(I(1.0) - qc)); ells<J>(J(yc), J(rhoc), XV, EV, QV, D.meanc, lvj); }
  const I h8y = sq(hyI) / I(8.0), h8v = sq(hvI) / I(8.0), h12 = sq(hfI) / I(12.0), wgt = hfI / PI; double reml[4]; for (int a = 0; a < 4; a++) reml[a] = hi(h8y * I(mx(hi(ly[a].e), 0)) + h8v * I(mx(hi(lvj[a].e), 0)));
  // --- W = U - L: for every phi-cell one lambda; W on the box is the multilinear interpolation of the numbers Wb[i][j][side]
  const int seg = Lseg(.5 * (hi(rho[0]) + hi(rho[1]))); { bool ok = true; if (seg >= 0) ok = mx(lo(rho[0]), lo(MUST)) >= Lr[seg] * (1 - 1e-12); if (seg + 1 < (int)Lr.size()) ok = ok && hi(rho[1]) <= Lr[seg + 1] * (1 + 1e-12);
    if (!ok) { fprintf(stderr, "cell not aligned with the table of L\n"); exit(2); } }                      // a misalignment of relative size 1e-12 changes L by less than 1e-9 (slopes < 100)
  const double L0[2] = {lowerL(rho[0], seg), lowerL(rho[1], seg)}, Le = Lerr(hi(rho[1]), seg, h8y) + 1e-9; static vector<double> Wb[2][2][2]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { We[i][j].assign(NF + 1, 0.); for (int s = 0; s < 2; s++) Wb[i][j][s].assign(NF, 0.); }
  const double Xadm = Xadmiss(rho[0], rho[1]), Xt = mx(min(hi(X[1]), Xadm), 0), rmid = .5 * (hi(rho[0]) + hi(rho[1])), Xmid = .5 * (hi(X[0]) + Xt);
  static vector<I> c2f; if ((int)c2f.size() != NF + 1) { c2f.resize(NF + 1); for (int k = 0; k <= NF; k++) c2f[k] = I(0.5) * (I(1.0) + TF->c[k]); }                                  // cos^2 phi_k, cos 2phi_k = cos(pi k/NF)
  for (int k = 0; k < NF; k++) {
    double x = sqrt(mx(Xmid * .5 * (hi(c2f[k]) + hi(c2f[k + 1])), 0)), lam = lamguess(rmid, x); I Tm = I(Xt) * c2f[k]; if (lo(Tm) < 0) Tm = I(0.0, hi(Tm)); I xm = sqrtI(Tm);
    for (int it = 0;; it++) { I d = sigma0(lam) + sigma1(lam, Tm) - I(2.0) * xm * expI(I(lam) * (xm / sqrtI(I(1.0) + Tm))); if (lo(d) > 0) break; lam += 1. / 256; if (it > 400) { val[0] = val[1] = val[2] = -9; return need; } }   // condition (C) on the admissible part of the box
    if (!(lam >= 0.3 && lam <= 4)) { fprintf(stderr, "lambda out of range\n"); exit(2); }
    I S0 = sigma0(lam), ell[2][2]; for (int j = 0; j < 2; j++) for (int s = 0; s < 2; s++) { I T = X[j] * c2f[k + s]; if (lo(T) < 0) T = I(0.0, hi(T)); ell[j][s] = logI(S0 + sigma1(lam, T)); }
    // interpolation error of u on the box: h^2/8 sup(-u''), -u'' = 2 rho ell'' in v and phi, = 2 rho ell in y  (Q_CHECK.md, Section 4)
    I Tx = X[1] * c2f[k], th = sq(I(lam)) * Tx / (I(1.0) + Tx), sh(0.0), shp(0.0), t(1.0); for (int n = 0; n <= 14; n++) { sh += t; if (n < 14) { shp += I(n + 1.0) * t / I((2. * n + 2) * (2. * n + 3)); t = t * th / I((2. * n + 2) * (2. * n + 3)); } }
    sh += pm(1e-9); shp += pm(1e-9); I Smin(lo(S0)); double d1 = hi(I(lam) * sh), d2 = hi(I(lam) * sq(I(lam)) * shp), Eh = hi(E[1]), Xh = hi(X[1]), ch = hi(c2f[k]);
    I r2 = I(2.0) * I(hi(rho[1])) / Smin; double dlt = hi(h8y * I(2.0) * I(hi(rho[1])) * I(mx(hi(ell[1][0]), 0)) + h8v * r2 * (I(d1) * I(Eh) * I(ch) + I(d2) * sq(I(Eh) * I(ch))) + sq(hfI) / I(8.0) * r2 * (I(2.0) * I(Xh) * I(d1) + sq(I(Xh)) * I(d2)));
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int s = 0; s < 2; s++) { double w = hi(I(lam) * PI - I(2.0) * rho[i] * ell[j][s]) - L0[i] + dlt + Le; if (w < 0) w = 0; Wb[i][j][s][k] = w; }
  }
  const double wh = hi(wgt); for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int k = 0; k < NF; k++) { We[i][j][k] += .5 * wh * Wb[i][j][0][k]; We[i][j][k + 1] += .5 * wh * Wb[i][j][1][k]; }      // trapezoidal weights on [0,pi/2]
  // --- zhat at the corners
  I cy[2][NC]; coefs<I>(I(y1), rho[0], cy[0]); coefs<I>(I(y2), rho[1], cy[1]); J cc[NC]; coefs<J>(J(yc, I(1.0), I(0.0)), J(rhoc, rhoc, rhoc), cc);
  static vector<I> zc[2][2][5]; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int z = 0; z < 5; z++) { auto &o = zc[i][j][z]; o.assign(NF + 1, I()); for (auto &t : ZT[z]) { const I c = cy[i][t.c]; const vector<I> &V = D.V[j][t.b]; for (int k = 0; k <= NF; k++) o[k] += c * V[k]; } }
  // --- enclosures of zhat and its derivatives on the boxes, second derivatives of W*zhat
  double remk[3] = {0, 0, 0}; { static vector<I> G[5][7]; double rad[5][7];                                // orders: value, y, yy, v, vv, phi, phiphi
    for (int z = 0; z < 5; z++) { for (int q = 0; q < 7; q++) { G[z][q].assign(NF + 1, I()); rad[z][q] = 0; }
      for (auto &t : ZT[z]) { const J &c = cc[t.c]; int b = t.b; for (int k = 0; k <= NF; k++) { G[z][0][k] += c.f * D.C0[b][k]; G[z][1][k] += c.d * D.C0[b][k]; G[z][2][k] += c.e * D.C0[b][k]; G[z][3][k] += c.f * D.C1[b][k]; G[z][4][k] += c.f * D.C2[b][k]; G[z][5][k] += c.f * D.P1[b][k]; G[z][6][k] += c.f * D.P2[b][k]; }
        rad[z][0] += mag(c.f) * D.r0[b]; rad[z][1] += mag(c.d) * D.r0[b]; rad[z][2] += mag(c.e) * D.r0[b]; rad[z][3] += mag(c.f) * D.r1[b]; rad[z][4] += mag(c.f) * D.r2[b]; rad[z][5] += mag(c.f) * D.rp1[b]; rad[z][6] += mag(c.f) * D.rp2[b]; } }
    for (int k = 0; k < NF; k++) { I W, Wy, Wv, Wp; bool f = true; double wl = 1e300, wu = -1e300; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) for (int s = 0; s < 2; s++) { wl = min(wl, Wb[i][j][s][k]); wu = mx(wu, Wb[i][j][s][k]); } W = I(wl, wu);
      for (int p = 0; p < 2; p++) for (int s = 0; s < 2; s++) { I a = (I(Wb[1][p][s][k]) - I(Wb[0][p][s][k])) / hyI, b = (I(Wb[p][1][s][k]) - I(Wb[p][0][s][k])) / hvI, c = (I(Wb[p][s][1][k]) - I(Wb[p][s][0][k])) / hfI; if (f) { Wy = a; Wv = b; Wp = c; f = false; } else { Wy = hull(Wy, a); Wv = hull(Wv, b); Wp = hull(Wp, c); } }
      I B[5][7]; for (int z = 0; z < 5; z++) for (int q = 0; q < 7; q++) B[z][q] = hull(G[z][q][k], G[z][q][k + 1]) + pm(rad[z][q]);
      I kk[5][3]; for (int z = 0; z < 5; z++) { kk[z][0] = I(2.0) * Wy * B[z][1] + W * B[z][2]; kk[z][1] = I(2.0) * Wv * B[z][3] + W * B[z][4]; kk[z][2] = I(2.0) * Wp * B[z][5] + W * B[z][6]; }
      const I hh[3] = {h8y, h8v, h12};
      for (int t = 0; t < 3; t++) { if (lo(B[0][0]) < 0) remk[0] += hi(I(2.0) * wgt * hh[t] * I(mx(hi(kk[0][t]), 0))); if (lo(B[4][0]) < 0) remk[2] += hi(I(2.0) * wgt * hh[t] * I(mx(hi(kk[4][t]), 0)));
        I P = I(0.5) * (kk[1][t] + kk[2][t]), Q = I(0.5) * (kk[1][t] - kk[2][t]), R = I(0.5) * kk[3][t]; double sup = hi(P + sqrtI(I(hi(sq(Q) + sq(R)))));
        I P0 = I(0.5) * (B[1][0] + B[2][0]), Q0 = I(0.5) * (B[1][0] - B[2][0]), R0 = I(0.5) * B[3][0]; if (lo(P0 - sqrtI(I(hi(sq(Q0) + sq(R0))))) < 0) remk[1] += hi(I(2.0) * wgt * hh[t] * I(mx(sup, 0))); } } }
  int fail = 0; val[0] = val[1] = val[2] = 9;
  // --- (Q0), (Q2)
  for (int which = 0; which < 3; which += 2) if (need >> which & 1) { int z = which ? 4 : 0, a = which ? 3 : 0; double g[2][2], m1 = 1e300, m2 = 1e300;
      for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { double s = 0; for (int k = 0; k <= NF; k++) { double n = zc[i][j][z][k].a; s += We[i][j][k] * (n > 0 ? n : 0); } g[i][j] = -(-lo(lc[i][j][a]) + 2 * s); m1 = min(m1, g[i][j]); }      // lower bound of l + N at the corner
      double L = -(-m1 + reml[a] + remk[which]);
      if (which == 0) { I mu1 = I(1.0) + I(Mu), wc = rhoc - I(1.0); double w2lo = lo(sq(wc)), w2hi = hi(sq(wc)), alt = -(-L - lo(mu1 * I(w2lo) / X[1])); 
        if (lo(X[0]) > 1e-3) { double r = hi(mu1 * inv(I(lo(X[0]))) * h8y * I(2.0) * rhoc * (I(2.0) * rhoc - I(1.0))), r3 = hi(mu1 * I(w2hi) * h8v * E[0] * (E[0] + I(1.0)) / (X[0] * sq(X[0])));   // second derivatives of (1+mu) w^2/X
          for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) m2 = min(m2, -(-g[i][j] - lo(mu1 * sq(rho[i] - I(1.0)) / X[j]))); L = mx(alt, -(-m2 + reml[a] + remk[0] + mx(r, 0) + mx(r3, 0))); } else L = alt; }
      val[which] = L; if (!(L >= target)) fail |= 1 << which; }
  // --- (Q1) for all beta
  if (need & 2) { double worst = 1e300; for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) { static vector<double> nP, nQ, nR; nP.resize(NF + 1); nQ.resize(NF + 1); nR.resize(NF + 1); double er = 0, bq = 0, br = 0; const double *We_ = We[i][j].data();
        for (int k = 0; k <= NF; k++) { I P = -(I(0.5) * (zc[i][j][1][k] + zc[i][j][2][k])), Q = -(I(0.5) * (zc[i][j][1][k] - zc[i][j][2][k])), R = -(I(0.5) * zc[i][j][3][k]); nP[k] = hi(P); nQ[k] = .5 * (hi(Q) + lo(Q)); nR[k] = .5 * (hi(R) + lo(R));
          double e = mx(hi(Q - I(nQ[k])), hi(I(nQ[k]) - Q)) + mx(hi(R - I(nR[k])), hi(I(nR[k]) - R)) + (mag(Q) + mag(R)) * trigerr; er = mx(er, e); bq += We_[k] * mag(Q); br += We_[k] * mag(R); }
        I l1 = lc[i][j][1], l2 = lc[i][j][2], A = I(0.5) * (l1 + l2), B = I(0.5) * (l1 - l2); double B2 = hi(sqrtI(sq(I(mag(B)) + I(2.0) * I(bq)) + sq(I(2.0) * I(br)))), rb = hi(sq(PI / I(2.0 * NBETA)) / I(2.0) * I(B2));                       // h^2/8 * 4 sqrt(b^2+c^2)
        for (int t = 0; t <= NBETA; t++) { double c = cb[t], s = sb[t], sum = 0, sum2 = 0; const double *p = nP.data(), *q = nQ.data(), *r = nR.data(); double ms = -s;
          for (int k = 0; k <= NF; k++) { double n = p[k] + q[k] * c + r[k] * s + er, n2 = p[k] + q[k] * c + r[k] * ms + er; sum += We_[k] * (n > 0 ? n : 0); sum2 += We_[k] * (n2 > 0 ? n2 : 0); }
          double L = -(hi(-(A + B * I(c))) + mag(B) * trigerr + sum + sum2 + rb); worst = min(worst, L); } }
    val[1] = -(-worst + mx(reml[1], reml[2]) + remk[1]); if (!(val[1] >= target)) fail |= 2; }
  return fail;
}

static double readnum(FILE *f) { double x; if (fscanf(f, "%lf", &x) != 1) { fprintf(stderr, "certificate: number missing\n"); exit(1); } return x; }
int main(int ac, char **av) {
  if (ac < 5) { fprintf(stderr, "usage: qcheck certificate lower_table EL MU [part nparts target]\n"); return 1; }
  char line[4096]; FILE *f = fopen(av[1], "r"); if (!f) return 1;                                         // comment lines (#), then "y" or "w" (the variable), "DH JM DG PY PJ EY EJ", then the numbers mu, h_i, g_ij, P_ik, e_ik (i = power of the variable, first index)
  long pos; do { pos = ftell(f); if (!fgets(line, sizeof line, f)) return 1; } while (line[0] == '#'); fseek(f, pos, SEEK_SET);
  { char v[8]; if (fscanf(f, "%7s", v) != 1 || (v[0] != 'y' && v[0] != 'w') || v[1]) { fprintf(stderr, "certificate: variable y or w\n"); return 1; } VARW = v[0] == 'w'; }
  if (fscanf(f, "%d %d %d %d %d %d %d", &DH, &JM, &DG, &PY, &PJ, &EY, &EJ) != 7 || DH >= DMAX || JM > JMAX || JM < 1 || DG >= DMAX || PY >= DMAX || PJ >= DMAX || EY >= DMAX || EJ >= DMAX) { fprintf(stderr, "certificate: degrees\n"); return 1; }
  Mu = readnum(f); for (int i = 0; i <= DH; i++) Hc[i] = readnum(f); for (int i = 0; i <= DG; i++) for (int j = 0; j < JM; j++) Gc[i][j] = readnum(f); for (int i = 0; i <= PY; i++) for (int k = 0; k <= PJ; k++) Pc[i][k] = readnum(f); for (int i = 0; i <= EY; i++) for (int k = 0; k <= EJ; k++) Ec[i][k] = readnum(f);
  double dummy; if (fscanf(f, "%lf", &dummy) == 1) { fprintf(stderr, "certificate: too many numbers\n"); return 1; } fclose(f); if (!(Mu >= -1)) return 1;
  f = fopen(av[2], "r"); while (fgets(line, sizeof line, f)) if (line[0] != '#') { double a, b; if (sscanf(line, "%lf %lf", &a, &b) == 2) { Lr.push_back(a); Lv.push_back(b); } } fclose(f);      // lines "rho0 L"
  for (size_t i = 0; i + 1 < Lr.size(); i++) if (!(Lr[i + 1] > Lr[i] + 1e-3) || !(fabs(Lv[i + 1] - Lv[i]) < 90 * (Lr[i + 1] - Lr[i]))) { fprintf(stderr, "table of L\n"); return 1; }
  EL = atof(av[3]); double mu = atof(av[4]); MUST = I(nextafter(mu, 0.), nextafter(mu, 1.));
  int part = ac > 6 ? atoi(av[5]) : 0, nparts = ac > 6 ? atoi(av[6]) : 1; double target = ac > 7 ? atof(av[7]) : 1e-3; setterms();
  fesetround(FE_UPWARD); { volatile double x = 1, y = 1e-30; if (!(x + y > 1) || !(-x + -y >= -1)) { fprintf(stderr, "rounding mode\n"); return 1; } }
  Trig a(NS), b(NF); TS = &a; TF = &b; Trig tb(2 * NBETA); trigerr = 0; for (int t = 0; t <= NBETA; t++) { I C = tb.C(2 * t), Sg = tb.S(2 * t); cb.push_back(.5 * (lo(C) + hi(C))); sb.push_back(.5 * (lo(Sg) + hi(Sg))); trigerr = mx(trigerr, mx(C.b + C.a, Sg.b + Sg.a)); }   // 2 beta_t = pi t/NBETA
  Bk.push_back(I(2.0)); Bk.push_back(PI / I(2.0)); for (int k = 2; k < 60; k++) Bk.push_back(Bk[k - 2] * I((double)k) / I(k + 1.0)); for (int k = 0; k < 60; k++) Bf[k] = hi(Bk[k]); lamtable();
  double lmu = log(mu) - 1e-9, ymax = log(sqrt(3.14159265358979 * 3.14159265358979 / 4 - 1)) + 1e-9;      // checked now: e^lmu < mu_*, e^ymax > M_*
  if (!(hi(exp1(lmu)) < lo(MUST)) || !(lo(sq(exp1(ymax))) > hi(sq(PI) / I(4.0) - I(1.0)))) { fprintf(stderr, "range\n"); return 1; }
  vector<double> yb; yb.push_back(lmu); for (double r : Lr) { double y = log(r); if (y > lmu + 1e-8 && y < ymax - 1e-8) yb.push_back(y); } yb.push_back(ymax);      // cells end at the nodes of L up to rounding: see Q_CHECK.md, Section 4
  FILE *dump = getenv("QDUMP") ? fopen(getenv("QDUMP"), "w") : 0;
  struct YC { double a, b; int need; }; map<double, vector<YC>> cells; const double dv0 = 1. / 32; long cnt[12][2] = {{0}}, total = 0; int bad = 0;
  auto inside = [&](double y1, double y2, double v) { I r1 = exp1(y1), r2 = exp1(y2); return !(lo(exp1(v)) > hi(I(1.0) + I(Xadmiss(r1, r2)))); };                          // the cell with lower end v meets the region
  for (size_t i = 0; i + 1 < yb.size(); i++) { int n = (int)ceil((yb[i + 1] - yb[i]) / .016); for (int k = 0; k < n; k++) { double y1 = yb[i] + (yb[i + 1] - yb[i]) * k / n, y2 = k == n - 1 ? yb[i + 1] : yb[i] + (yb[i + 1] - yb[i]) * (k + 1) / n; if (k == 0) y1 = yb[i];
      for (int j = 0; j < 64 && inside(y1, y2, j * dv0); j++) if (j % nparts == part) cells[j * dv0].push_back({y1, y2, 7}); } }
  double dv = dv0; for (int lev = 0; lev < 7 && !cells.empty(); lev++, dv *= .5) { map<double, vector<YC>> next; static VCell D;
    for (auto &p : cells) { build(D, p.first, p.first + dv); for (auto &y : p.second) { double val[3]; cnt[lev][0]++; total++; int bad_ = test(D, y.a, y.b, y.need, target, val);
        if (dump) fprintf(dump, "%.17g %.17g %.17g %.17g %d %d %.6g %.6g %.6g\n", y.a, y.b, D.v1, D.v2, y.need, bad_, val[0], val[1], val[2]);
        for (int q = 0; q < 3; q++) if ((y.need >> q & 1) && !(bad_ >> q & 1) && val[q] < best[q]) { best[q] = val[q]; bestat[q][0] = exp(y.a); bestat[q][1] = exp(p.first) - 1; }
        if (bad_) { cnt[lev][1]++; if (lev == 6) { bad++; if (bad < 20) printf("NOT PROVED: rho %.5f X %.5f tests %d values %g %g %g\n", exp(y.a), exp(p.first) - 1, bad_, val[0], val[1], val[2]); continue; }
          double ym = .5 * (y.a + y.b); for (int h = 0; h < 2; h++) { double v = p.first + h * .5 * dv; if (inside(y.a, ym, v)) next[v].push_back({y.a, ym, bad_}); if (inside(ym, y.b, v)) next[v].push_back({ym, y.b, bad_}); } } } }
    printf("level %d: dv=1/%g, %ld cells, %ld subdivided\n", lev, 1 / dv, cnt[lev][0], cnt[lev][1]); fflush(stdout); cells.swap(next); }
  if (!cells.empty()) bad++;
  printf("mu_*=%.4g, L = table - %.4g, part %d of %d: %ld cells; %s\n", mu, EL, part, nparts, total, bad ? "FAILED" : "ALL PROVED");
  for (int q = 0; q < 3; q++) printf("Q%d >= %.5f on all cells of this part (smallest value near rho=%.4f, X=%.4f)\n", q, best[q], bestat[q][0], bestat[q][1]);
  return bad ? 3 : 0;
}
