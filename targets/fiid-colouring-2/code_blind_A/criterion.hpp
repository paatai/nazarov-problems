// Curated by Paata Ivanisvili
// The polynomials H_kappa of Theorem 2 and the map G, for a generic number type.
//   T = constants (double or interval),  S = values (T itself, or Dual<T> for directional derivatives).
#pragma once
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <cfenv>

// ---------- intervals: everything runs in rounding mode FE_UPWARD; we store -lo and hi ----------
struct Iv {
  double n, h;                       // n = -lower end, h = upper end
  Iv() : n(0), h(0) {}
  Iv(double x) : n(-x), h(x) {}      // exact double
  Iv(double lo, double hi) : n(-lo), h(hi) {}
  double lo() const { return -n; }
  double hi() const { return h; }
};
inline Iv operator+(const Iv& a, const Iv& b) { Iv r; r.n = a.n + b.n; r.h = a.h + b.h; return r; }
inline Iv operator-(const Iv& a, const Iv& b) { Iv r; r.n = a.n + b.h; r.h = a.h + b.n; return r; }
inline Iv operator*(const Iv& a, const Iv& b) {
  Iv r;
  if (a.n <= 0 && b.n <= 0) { r.n = a.n * (-b.n); r.h = a.h * b.h; return r; }   // both nonnegative
  double al = -a.n, bl = -b.n;
  r.h = std::max(std::max(al * bl, al * b.h), std::max(a.h * bl, a.h * b.h));
  r.n = std::max(std::max(a.n * bl, a.n * b.h), std::max((-a.h) * bl, (-a.h) * b.h));
  return r;
}
inline Iv operator/(const Iv& a, const Iv& b) {      // only for b > 0
  if (!(b.n < 0)) { std::fprintf(stderr, "division by an interval that is not positive\n"); std::exit(2); }
  double bl = -b.n, bh = b.h; Iv r;
  r.h = a.h >= 0 ? a.h / bl : a.h / bh;
  r.n = a.n >= 0 ? a.n / bl : a.n / bh;
  return r;
}
inline Iv clamp0(const Iv& a) { Iv r = a; if (r.n > 0) r.n = 0; if (r.h < 0) r.h = 0; return r; }  // true value known to be >= 0
inline double clamp0(double a) { return a < 0 ? 0 : a; }
inline double ratio(long a, long b, double) { return double(a) / double(b); }
inline Iv ratio(long a, long b, Iv) { return Iv(double(a)) / Iv(double(b)); }
inline double mk(double lo, double hi, double) { return 0.5 * (lo + hi); }
inline Iv mk(double lo, double hi, Iv) { return Iv(lo, hi); }
inline bool zero(double a) { return a == 0; }
inline bool zero(const Iv& a) { return a.n == 0 && a.h == 0; }

// ---------- dual numbers ----------
template <class T> struct Dual { T v, d; Dual() : v(0.0), d(0.0) {} Dual(const T& a) : v(a), d(0.0) {} Dual(const T& a, const T& b) : v(a), d(b) {} };
template <class T> Dual<T> operator+(const Dual<T>& a, const Dual<T>& b) { return Dual<T>(a.v + b.v, a.d + b.d); }
template <class T> Dual<T> operator*(const Dual<T>& a, const Dual<T>& b) { return Dual<T>(a.v * b.v, a.v * b.d + a.d * b.v); }

static double binom(int n, int k) { double r = 1; for (int i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }   // exact here (n <= 10)

template <class T> struct Model {
  int d, J, K;                                   // K = 4J+1 classes: a_n=4(n-1), b_n=4(n-1)+1, c_n=+2, d_n=+3, L=4J
  std::vector<std::vector<T>> pi, qi;            // pi_n(i), 1-pi_n(i)
  std::vector<T> al, ga, be, si, de, ph, om, P;  // om = 1 - phi
  std::vector<T> H1;
  std::vector<std::vector<double>> C;
  std::vector<char> on;                          // classes with H_kappa(1) != 0

  template <class S> S pw(const S& x, int k) const { S r(T(1.0)); for (int i = 0; i < k; i++) r = r * x; return r; }
  // (s+g)^i - s^i written with positive terms
  template <class S> S powdiff(const S& s, const S& g, int i) const {
    S r(T(0.0)), top = s + g;
    for (int k = 0; k < i; k++) r = r + pw(top, k) * pw(s, i - 1 - k);
    return r * g;
  }

  // values of all H_kappa at y; root: generating function B_0(d) of the offspring of a root in F
  template <class S> std::vector<S> eval(const std::vector<S>& y, S* root = nullptr) const {
    std::vector<std::vector<S>> W(J + 1, std::vector<S>(d + 1, S(T(0.0)))), B(J + 1, std::vector<S>(d + 1, S(T(0.0))));
    std::vector<S> H(K, S(T(0.0)));
    W[0][d] = S(T(1.0));
    std::vector<S> e(J + 1), s(J + 1), m(J + 1), z(J + 1);
    for (int n = 1; n <= J; n++) {
      const S &ya = y[4*(n-1)], &yb = y[4*(n-1)+1], &yc = y[4*(n-1)+2], &yd = y[4*(n-1)+3];
      S hh = S(om[n]) + S(ph[n]) * yd, sh = S(si[n]) * hh, da = S(de[n]) * ya;
      e[n] = da + S(be[n]) * yb; s[n] = sh + e[n]; m[n] = sh + da; z[n] = S(al[n]) * yc;
      std::vector<S> pe(d + 1), ps(d + 1); pe[0] = ps[0] = S(T(1.0));
      for (int i = 1; i <= d; i++) { pe[i] = pe[i-1] * e[n]; ps[i] = ps[i-1] * S(si[n]); }
      for (int k = 1; k <= d; k++) for (int i = k; i <= d; i++) if (!zero(qi[n][i]))
        W[n][k] = W[n][k] + W[n-1][i] * S(qi[n][i] * T(C[i-1][k-1])) * ps[k-1] * pe[i-k];
    }
    for (int i = 0; i <= d; i++) B[J][i] = pw(y[4*J], i);
    for (int n = J; n >= 1; n--) {
      std::vector<S> pe(d + 1), ps(d + 1); pe[0] = ps[0] = S(T(1.0));
      for (int i = 1; i <= d; i++) { pe[i] = pe[i-1] * e[n]; ps[i] = ps[i-1] * S(si[n]); }
      for (int i = 0; i <= d; i++) {
        S r(T(0.0));
        if (!zero(pi[n][i])) r = r + S(pi[n][i]) * powdiff(m[n], z[n], i);
        if (!zero(qi[n][i])) {
          S u = powdiff(s[n], S(ga[n]), i);
          for (int k = 0; k <= i; k++) u = u + S(T(C[i][k])) * ps[k] * pe[i-k] * B[n][k];
          r = r + S(qi[n][i]) * u;
        }
        B[n-1][i] = r;
      }
    }
    for (int n = 1; n <= J; n++) {
      S A(T(0.0)), Bb(T(0.0)), Cc(T(0.0)), D(T(0.0));
      for (int i = 1; i <= d; i++) {
        if (!zero(qi[n][i])) A = A + W[n-1][i] * S(qi[n][i]) * powdiff(s[n], S(ga[n]), i - 1);
        if (!zero(pi[n][i])) {
          Bb = Bb + W[n-1][i] * S(pi[n][i]) * powdiff(m[n], z[n], i - 1);
          Cc = Cc + W[n-1][i] * S(pi[n][i]) * pw(m[n] + z[n], i - 1);
        }
        D = D + W[n][i] * B[n][i-1];
      }
      H[4*(n-1)] = A; H[4*(n-1)+1] = Bb; H[4*(n-1)+2] = Cc; H[4*(n-1)+3] = D;
    }
    S l(T(0.0));
    for (int i = 1; i <= d; i++) l = l + W[J][i] * pw(y[4*J], i - 1);
    H[4*J] = l;
    if (root) *root = B[0][d];
    return H;
  }

  // al,ga,be,si,de,P come from constants.py (400-digit interval arithmetic, outward rounded to doubles, hexadecimal);
  // computing them in double intervals is useless, since the normalization l_n = p_{n-1}/P_{n-1} amplifies widths in every round.
  Model(int d_, const std::vector<long>& c1000, const char* file) : d(d_), J((int)c1000.size()), K(4 * (int)c1000.size() + 1) {
    C.assign(d + 1, std::vector<double>(d + 1, 0));
    for (int i = 0; i <= d; i++) for (int k = 0; k <= i; k++) C[i][k] = binom(i, k);
    pi.assign(J + 1, std::vector<T>(d + 1, T(0.0))); qi = pi;
    al.assign(J + 1, T(0.0)); ga = be = si = de = ph = om = P = al;
    P[0] = T(1.0);
    std::FILE* f = std::fopen(file, "r"); if (!f) { std::fprintf(stderr, "cannot open %s\n", file); std::exit(2); }
    for (int n = 1; n <= J; n++) {
      for (int i = 0; i <= d; i++) {
        long k = std::min(1000L, std::max(0L, c1000[n-1] - 1000L * i));
        pi[n][i] = ratio(k, 1000, T()); qi[n][i] = ratio(1000 - k, 1000, T());
      }
      int nn; long cc; double u[12];
      if (std::fscanf(f, "%d %ld", &nn, &cc) != 2 || nn != n || cc != c1000[n-1]) { std::fprintf(stderr, "bad constants file\n"); std::exit(2); }
      for (double& a : u) if (std::fscanf(f, "%la", &a) != 1) { std::fprintf(stderr, "bad constants file\n"); std::exit(2); }
      al[n] = mk(u[0], u[1], T()); ga[n] = mk(u[2], u[3], T()); be[n] = mk(u[4], u[5], T());
      si[n] = mk(u[6], u[7], T()); de[n] = mk(u[8], u[9], T()); P[n] = mk(u[10], u[11], T());
    }
    std::fclose(f);
    for (int n = 1; n <= J; n++) om[n] = T(1.0);     // at y = 1 the numbers phi_n play no role: h_n = 1
    std::vector<T> one(K, T(1.0));
    T rt(0.0); H1 = eval<T>(one, &rt); root1 = rt;
    on.assign(K, 1);
    for (int k = 0; k < K; k++) if (zero(H1[k])) on[k] = 0;
    for (int n = 1; n <= J; n++) { ph[n] = H1[4*(n-1)+3] / P[n]; om[n] = clamp0(T(1.0) - ph[n]); }
  }
  T root1;                                           // B_0(d) at y = 1, the probability that a vertex lies in F
};

// G(x,t); x and t may be intervals (vectors of T)
template <class T> std::vector<T> Gmap(const Model<T>& M, int q, const std::vector<T>& x, const T& omt /* 1-t */) {
  T r = omt * omt * omt;
  std::vector<T> g(M.K, T(0.0));
  for (int j = 2; j <= q; j++) {
    std::vector<T> y(M.K);
    for (int k = 0; k < M.K; k++) y[k] = r * (ratio(q - j, q, T()) + ratio(j, q, T()) * x[k]);
    std::vector<T> H = M.template eval<T>(y);
    T c((j - 1) * binom(q, j));
    for (int k = 0; k < M.K; k++) if (M.on[k]) { T u = c * (H[k] / M.H1[k]); g[k] = (j % 2 == 0) ? g[k] + u : g[k] - u; }
  }
  for (int k = 0; k < M.K; k++) g[k] = omt * g[k];
  return g;
}
// (1-t) r * [directional derivative of G/((1-t) r) in direction v >= 0]; the factor (1-t) r is pulled out
template <class T> std::vector<T> DGv(const Model<T>& M, int q, const std::vector<T>& x, const T& omt, const std::vector<T>& v) {
  T r = omt * omt * omt;
  std::vector<T> g(M.K, T(0.0));
  for (int j = 2; j <= q; j++) {
    std::vector<Dual<T>> y(M.K);
    for (int k = 0; k < M.K; k++) y[k] = Dual<T>(r * (ratio(q - j, q, T()) + ratio(j, q, T()) * x[k]), ratio(j, q, T()) * v[k]);
    std::vector<Dual<T>> H = M.template eval<Dual<T>>(y);
    T c((j - 1) * binom(q, j));
    for (int k = 0; k < M.K; k++) if (M.on[k]) { T u = c * (H[k].d / M.H1[k]); g[k] = (j % 2 == 0) ? g[k] + u : g[k] - u; }
  }
  for (int k = 0; k < M.K; k++) g[k] = clamp0(g[k]) * (omt * r);      // the bracket is a nonnegative expectation
  return g;
}

inline std::vector<long> thresholds(int d) {
  if (d == 7) return {7010,5188,4654,4218,4051,3828,3484,3266,3148,3082,3043,3018,3002,2872,2679,2506,2378,2286,2221,2174,2140,2114,2095,2080,2067,2058,2050,2043,2038,2033,2030,2026,2023,2021,2019,2017,2015,2014,2013,2012,2010,2010,2009,2008,2008,2007,2006,2006,2006,2005,2005,2004,2004,2004,2003,2004,2003,2003,2002,2003,2002,2002,2002,2002,2002,2002,2002,2001,2002,2001,2001,2001,2002,2001,2001,2001,2001,2001,2001,2001,1990,2001,2001,1988,2001,1998,2001,1999,2001,1993,2001,1979,2001,1961,1985,2001,1958,1979,2001,1946};
  if (d == 10) return {10010,7240,6246,5570,5117,4698,4291,4095,4003,3666,3381,3215,3122,3068,3034,3013,2968,2808,2621,2464,2349,2267,2208,2165,2133,2110,2091,2077,2065,2056,2048,2042,2037,2032,2029,2026,2023,2020,2019,2016,2015,2014,2012,2012,2010,2010,2008,2008,2008,2006,2007,2005,2006,2005,2004,2005,2004,2003,2004,2003,2003,2003,2003,2002,2002,2002,2002,2002,2002,2002,2001,2002,2001,2002,2001,2001,2001,2001,2001,2001,2001,2001,2001,2001,2001,1987,2001,2001,1977,2001,1981,2001,1978,2001,1967,1995,2001,1975,1999,2001};
  std::exit(3);
}
