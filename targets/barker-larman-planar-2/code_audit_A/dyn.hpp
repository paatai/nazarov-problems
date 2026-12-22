// Curated by Paata Ivanisvili
// Hostile audit A, N116: own library in quadruple precision (113 bit).
// Kinetic functions, linearising series, decreasing curves, windows, corrections.
#pragma once
#include <quadmath.h>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <string>
#include <cmath>
using std::vector;
typedef __float128 R;
static R del, kap, lam;                 // delta, kappa, lambda = exp(-kappa)
static const int M = 80;                // order of the power series
inline std::string S(R x, int d = 6) { char b[128], f[16]; snprintf(f, 16, "%%.%dQe", d); quadmath_snprintf(b, 128, f, x); return b; }

// General kinetic function K_+(t) = (1/cK) tan(cK t)/(1 - TK tan(cK t)), K_-(t) = -K_+(-t), K_+''(0) = 2 cK TK.
// cK = 1/2, TK = 1 is the case of the claim (disc of radius sqrt 2, N = 4); cK = 2/N, TK = tan(pi p/N) is the disc of radius sec(pi p/N).
static R cK = 0.5Q, TK = 1;
inline R Kf(int s, R t) { R a = tanq(cK * t); return s > 0 ? a / (cK * (1 - TK * a)) : a / (cK * (1 + TK * a)); }   // K_s
inline R kf(int s, R q) { R b = cK * q; return s > 0 ? atanq(b / (1 + TK * b)) / cK : atanq(b / (1 - TK * b)) / cK; }  // k_s
inline R phi0(R y) { return del * del * sinq(4 * y); }

struct Series {                          // coefficients of calY_s
  int s; R c[M + 1];
  void build(int sgn) {
    s = sgn; for (int k = 0; k <= M; k++) c[k] = 0; c[1] = 1;
    vector<R> lp(M + 2); lp[0] = 1; for (int k = 1; k <= M + 1; k++) lp[k] = lp[k - 1] * lam;
    auto Kser = [&](const vector<R>& D) {      // series of K_s(D)
      vector<R> T(M + 1, 0), P(M + 1, 0), Q(M + 1, 0); P[0] = 1;
      for (int k = 1; k <= M; k++) {
        R a = 0; for (int j = 1; j <= k; j++) a += j * (cK * D[j]) * P[k - j];
        T[k] = a / k; R b = 0; for (int j = 1; j < k; j++) b += T[j] * T[k - j]; P[k] = b;
      }
      for (int k = 1; k <= M; k++) { R a = T[k] / cK; for (int j = 1; j < k; j++) a += s * TK * T[j] * Q[k - j]; Q[k] = a; }
      return Q; };
    for (int it = 0; it < M; it++) {
      vector<R> D1(M + 1, 0), D0(M + 1, 0), Z(M + 1, 0), Sn(M + 1, 0), Cs(M + 1, 0); Cs[0] = 1;
      for (int k = 1; k <= M; k++) { D1[k] = -lp[k] * (1 - lp[k]) * c[k]; D0[k] = -(1 - lp[k]) * c[k]; Z[k] = 4 * lp[k] * c[k]; }
      vector<R> A = Kser(D1), B = Kser(D0);
      for (int k = 1; k <= M; k++) {
        R a = 0, b = 0; for (int j = 1; j <= k; j++) { a += j * Z[j] * Cs[k - j]; b -= j * Z[j] * Sn[k - j]; }
        Sn[k] = a / k; Cs[k] = b / k; }
      for (int k = 2; k <= M; k++) {
        R rhs = -((A[k] - D1[k]) - (B[k] - D0[k])) + del * del * (Sn[k] - Z[k]);
        c[k] = rhs / ((1 - lp[k - 1]) * (1 - lp[k + 1])); }
    }
  }
  static int top(R z) { double t = fabs((double)z); if (t < 1e-300) return 2; int k = (int)(-83.0 / log(t)) + 2; return k > M || k < 0 ? M : (k < 2 ? 2 : k); }   // |z|^k < 1e-36
  R val(R z) const { R a = 0; for (int k = top(z); k >= 1; k--) a = (a + c[k]) * z; return a; }
  R der(R z) const { R a = 0; for (int k = top(z) < M ? top(z) + 1 : M; k >= 1; k--) a = a * z + k * c[k]; return a; }
  R inv(R y) const { R z = y - c[2] * y * y; for (int i = 0; i < 12; i++) { R d = (val(z) - y) / der(z); z -= d; if (fabsq(d) < 1e-33Q * fabsq(z)) break; } return z; }
};
static Series SY[2];                     // SY[0] : type +,  SY[1] : type -
inline const Series& ser(int s) { return s > 0 ? SY[0] : SY[1]; }
inline void init(R d) {
  del = d; kap = 2 * asinhq(d); lam = expq(-kap); SY[0].build(+1); SY[1].build(-1); }

// time coordinates
inline R Yx(int s, R x) { return ser(s).val(expq(-kap * x)); }
inline R dYx(int s, R x) { R z = expq(-kap * x); return -kap * z * ser(s).der(z); }
inline R pos(int s, R y) { return -logq(ser(s).inv(y)) / kap; }
inline R Wx(int s, R x) { return Kf(s, Yx(s, x) - Yx(s, x - 1)); }
inline R psi(int s, R x) { return pos(-s, Yx(s, x)); }          // Y_s(x) = Y_{-s}(psi(x))
inline R a1(int s, R x) { return psi(s, x + 1) - psi(s, x) - 1; }

// piecewise Chebyshev functions
struct Fun {
  R a = 0, b = 0; int P = 0, m = 0; vector<R> c;
  static Fun build(R a, R b, int P, int m, const std::function<R(R)>& f) {
    Fun F; F.a = a; F.b = b; F.P = P; F.m = m; F.c.assign(P * m, 0); R h = (b - a) / P;
    vector<R> v(m);
    for (int p = 0; p < P; p++) {
      for (int i = 0; i < m; i++) v[i] = f(a + h * p + h / 2 * (1 + cosq(M_PIq * (i + 0.5Q) / m)));
      for (int k = 0; k < m; k++) { R s = 0; for (int i = 0; i < m; i++) s += v[i] * cosq(M_PIq * k * (i + 0.5Q) / m); F.c[p * m + k] = s * (k ? 2 : 1) / m; } }
    return F; }
  R operator()(R x) const {
    R h = (b - a) / P; int p = (int)floorq((x - a) / h); if (p < 0) p = 0; if (p >= P) p = P - 1;
    R t = 2 * (x - a - h * p) / h - 1, b1 = 0, b2 = 0; const R* q = &c[p * m];
    for (int k = m - 1; k >= 1; k--) { R n = 2 * t * b1 - b2 + q[k]; b2 = b1; b1 = n; }
    return t * b1 - b2 + q[0]; }
  Fun integral() const {                 // vanishes at a
    Fun F = *this; F.m = m + 1; F.c.assign(P * F.m, 0); R h = (b - a) / P, acc = 0;
    for (int p = 0; p < P; p++) {
      const R* q = &c[p * m]; R* o = &F.c[p * F.m];
      auto g = [&](int k) -> R { return k < m ? q[k] : (R)0; };
      for (int k = 1; k <= m; k++) o[k] = ((k == 1 ? 2 * g(0) : g(k - 1)) - g(k + 1)) / (2 * k) * h / 2;
      R left = 0; for (int k = 1; k <= m; k++) left += (k % 2 ? -o[k] : o[k]);
      o[0] = acc - left; R right = 0; for (int k = 0; k <= m; k++) right += o[k]; acc = right; }
    return F; }
  R sup() const { R s = 0; for (int i = 0; i <= 40 * P; i++) { R v = fabsq((*this)(a + (b - a) * i / (40 * P))); if (v > s) s = v; } return s; }
};

// partition of unity : chi(t) = Theta(t)-Theta(t-1), Theta a smooth step on [-w,w]
static R stepw = 0.2Q;
inline R Theta(R t) { if (t <= -stepw) return 0; if (t >= stepw) return 1; R u = (t + stepw) / (2 * stepw); R e = 1 / u - 1 / (1 - u); if (e > 11000) return 0; if (e < -11000) return 1; return 1 / (1 + expq(e)); }
inline R chi(R t) { return Theta(t) - Theta(t - 1); }

// one correction: bhat'(s) = chi(s-D-X-off) (E(s-D)+cE)/a1(s-1); D must be an integer (E is 1-periodic to first order); off = 1 in the claim
static R off = 1;
struct Bump {
  R X, D, cE, lo, hi; Fun E, inva; int s;
  void make(int sgn, R X_, R D_, const Fun& E_) {
    s = sgn; X = X_; D = D_; E = E_; lo = X + D + off - stepw; hi = X + D + off + 1 + stepw;
    inva = Fun::build(lo, hi, 2, 40, [&](R t) { return 1 / a1(s, t - 1); });
    int N = 3000; R n0 = 0, n1 = 0, h = (hi - lo) / N;      // trapezoidal rule, smooth compactly supported integrand
    for (int i = 1; i < N; i++) { R t = lo + h * i, c = chi(t - D - X - off) * inva(t); n0 += c * E(t - D); n1 += c; }
    cE = -n0 / n1; }
  R operator()(R t) const { if (t <= lo || t >= hi) return 0; return chi(t - D - X - off) * (E(t - D) + cE) * inva(t); }
};

// one side of the fixed point: arriving curves have type s, leaving curves type -s
struct Side {
  int s; vector<Bump> B;
  R bp(R t) const { R a = 0; for (auto& b : B) a += b(t); return a; }
  R lo() const { R a = 1e30Q; for (auto& b : B) if (b.lo < a) a = b.lo; return a; }
  R hi() const { R a = -1e30Q; for (auto& b : B) if (b.hi > a) a = b.hi; return a; }
  R wt(R t) const { R v = Wx(-s, t), b = bp(t); return b == 0 ? v : v + b / dYx(-s, t); }  // leaving curve w~ at Y~(t)
  R Ninv(R t) const { return Yx(-s, t) - kf(-s, wt(t)); }                                   // N^{-1}(Y~(t))
  bool touched(R sp) const { for (auto& b : B) if (sp > b.lo - 1.5Q && sp < b.hi + 0.5Q) return true; return false; }
  // time coordinate (type -s) of N(y), y = Y~(sp)
  R Npos(R sp, R y) const {
    R t0 = sp + 1, g0 = Ninv(t0) - y; if (g0 == 0) return t0;
    R t1 = t0 - g0 / dYx(-s, sp), g1 = Ninv(t1) - y;
    for (int i = 0; i < 40 && g1 != 0 && g1 != g0; i++) { R t2 = t1 - g1 * (t1 - t0) / (g1 - g0); t0 = t1; g0 = g1; t1 = t2; g1 = Ninv(t1) - y; if (fabsq(t1 - t0) < 3e-33Q * fabsq(t1)) break; }
    return t1; }
  R phi(R y) const {                     // phi = w~(N(y)) - w~(y)
    if (B.empty()) return phi0(y);
    if (y > 0.25Q) return phi0(y);
    R sp = pos(-s, y); if (!touched(sp)) return phi0(y);
    R t = Npos(sp, y); return Kf(-s, Yx(-s, t) - y) - wt(sp); }
};

// arriving curve: starts on the leaving curve of (pi/2,0) of type s for phi0, parameter xi (zeta = e^{kappa xi})
struct Pt { R y, q; };
inline Pt leave(int s, R xi) { R z = expq(kap * xi), v = ser(s).val(z), v1 = ser(s).val(lam * z); return { M_PI_2q - v, Kf(s, v1 - v) }; }
inline void step(const Side& A, Pt& p) { p.q += A.phi(p.y); p.y += kf(A.s, p.q); }
inline Pt orbit(const Side& A, R xi, int n) { Pt p = leave(A.s, xi); for (int i = 0; i < n; i++) step(A, p); return p; }
static R xibase() { return logq(0.2Q) / kap; }
// parameter xi in (base-1, base] and n with position = x
inline Pt arrive(const Side& A, R x, R* rdev = nullptr) {
  int n = (int)ceilq(x - xibase()); R xi = x - n; R e = 0; Pt p;
  for (int i = 0; i < 60; i++) { p = orbit(A, xi, n); R e1 = pos(A.s, p.y) - x; xi -= e1; if (fabsq(e1) < 2e-31Q) break; if (i > 6 && fabsq(e1) >= fabsq(e)) break; e = e1; }
  if (rdev) *rdev = p.q - Wx(A.s, pos(A.s, p.y)); return p; }
// density E'(x) = r(x) Y'(x) of the arriving curve
inline R Eprime(const Side& A, R x) { R r; arrive(A, x, &r); return r * dYx(A.s, x); }

// a family of orbits with fixed labels xi (Chebyshev nodes of P panels of [xa,xa+len]); advanced step by step
struct Track {
  R xa, len; int P, m, n = 0; vector<R> xi; vector<Pt> p; Fun shift, Ex; R X = 0, X1 = 0, supEp = 0, supE = 0;
  void start(int s, R xa_, R len_, int P_, int m_) {
    xa = xa_; len = len_; P = P_; m = m_; n = 0; xi.clear(); p.clear(); R h = len / P;
    for (int a = 0; a < P; a++) for (int i = 0; i < m; i++) { R t = xa + h * a + h / 2 * (1 + cosq(M_PIq * (i + 0.5Q) / m)); xi.push_back(t); p.push_back(leave(s, t)); } }
  void advance(const Side& A, int k) { for (int j = 0; j < k; j++) { for (auto& q : p) step(A, q); n++; } }
  static Fun fit(R a, R len, int P, int m, const vector<R>& v) {
    size_t idx = 0; return Fun::build(a, a + len, P, m, [&](R) { return v[idx++]; }); }
  // position shift, potential E as a function of the position x
  void measure(int s) {
    size_t N = p.size(); vector<R> sh(N), ed(N); supEp = 0;
    for (size_t i = 0; i < N; i++) { R x = pos(s, p[i].y); sh[i] = x - xi[i] - n; }
    shift = fit(xa, len, P, m, sh);
    // E(x) = int r dY(x) : integrate in y-increments through d/dxi of the position; derivative of shift from the Chebyshev fit
    for (size_t i = 0; i < N; i++) {
      R x = xi[i] + n + sh[i], r = p[i].q - Wx(s, x), h = 1e-10Q;
      R ds = (shift(xi[i] + (xi[i] + h < xa + len ? h : 0)) - shift(xi[i] - (xi[i] - h > xa ? h : 0))) / ((xi[i] + h < xa + len ? h : 0) + (xi[i] - h > xa ? h : 0));
      R e1 = r * dYx(s, x); if (fabsq(e1) > supEp) supEp = fabsq(e1); ed[i] = e1 * (1 + ds); }
    Fun Exi = fit(xa, len, P, m, ed).integral(); X = xa + n + shift(xa); X1 = xa + len + n + shift(xa + len - 1e-25Q);
    Ex = Fun::build(X, X1, P, m, [&](R x) { R t = x - n - shift(xa + len / 2); for (int i = 0; i < 30; i++) { R t1 = x - n - shift(t); R d = t1 - t; t = t1; if (fabsq(d) < 1e-32Q) break; } return Exi(t); });
    R lo = 1e30Q, hi = -1e30Q; for (int i = 0; i <= 600; i++) { R v = Ex(X + (X1 - X) * i / 600); if (v < lo) lo = v; if (v > hi) hi = v; } supE = (hi - lo) / 2; }
};
