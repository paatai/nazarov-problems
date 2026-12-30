// Curated by Paata Ivanisvili
// Outward rounded interval arithmetic in double precision (rounding mode FE_UPWARD during the whole program, compile with -frounding-math).
// An interval is stored as (nl,hi) and means [-nl,hi].  exp and log are computed by argument reduction and Taylor/atanh series with explicit remainders,
// using only the interval operations +,-,*,/ (no libm function is trusted, except sqrt which is correctly rounded by IEEE 754).
#pragma once
#include <cmath>
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <algorithm>
#include <string>
#include <stdexcept>
#include <cstring>
inline double rnd(double x) { return std::floor(x + 0.5); }  // nearest integer, independent of the rounding mode
struct Fail : std::runtime_error {
  using std::runtime_error::runtime_error;
};
struct I {
  double nl, hi;
  I() : nl(0), hi(0) {}
  I(int a) : nl(-(double)a), hi(a) {}
  I(double n, double h) : nl(n), hi(h) {}
  double lo() const { return -nl; }
};
inline I pt(double x) { return I(-x, x); }
inline I operator+(const I &a, const I &b) { return I(a.nl + b.nl, a.hi + b.hi); }
inline I operator-(const I &a, const I &b) { return I(a.nl + b.hi, a.hi + b.nl); }
inline I operator-(const I &a) { return I(a.hi, a.nl); }
inline I operator*(const I &a, const I &b) {
  double al = -a.nl, bl = -b.nl;
  if (al >= 0 && bl >= 0) return I(a.nl * bl, a.hi * b.hi);
  double h = std::max(std::max(al * bl, al * b.hi), std::max(a.hi * bl, a.hi * b.hi));
  double n = std::max(std::max(a.nl * bl, a.nl * b.hi), std::max((-a.hi) * bl, (-a.hi) * b.hi));
  return I(n, h);
}
inline I inv(const I &b) {
  double bl = -b.nl;
  if (!(bl > 0 || b.hi < 0)) throw Fail("division by interval containing 0");
  return I((-1.0) / b.hi, 1.0 / bl);
}
inline I operator/(const I &a, const I &b) { return a * inv(b); }
inline I operator+(const I &a, int b) { return a + I(b); }
inline I operator+(int a, const I &b) { return I(a) + b; }
inline I operator-(const I &a, int b) { return a - I(b); }
inline I operator-(int a, const I &b) { return I(a) - b; }
inline I operator*(const I &a, int b) { return a * I(b); }
inline I operator*(int a, const I &b) { return I(a) * b; }
inline I operator/(const I &a, int b) { return a / I(b); }
inline I operator/(int a, const I &b) { return I(a) / b; }
inline bool operator<(const I &a, const I &b) { return a.hi < -b.nl; }
inline bool operator>(const I &a, const I &b) { return b < a; }
inline bool operator<=(const I &a, const I &b) { return a.hi <= -b.nl; }
inline bool operator>=(const I &a, const I &b) { return b <= a; }
inline I hull(const I &a, const I &b) { return I(std::max(a.nl, b.nl), std::max(a.hi, b.hi)); }
// the constant a/b for exactly representable a and b>0
template <class T> T C(double a, double b = 1);
template <> inline double C<double>(double a, double b) { return a / b; }
template <> inline I C<I>(double a, double b) { return I((-a) / b, a / b); }
// F: midpoint (a double, only used for choices) ; up, lo: the degenerate interval at the upper, lower end ; top: the upper end as a double
inline double F(double x) { return x; }
inline double F(const I &x) { return 0.5 * (x.hi - x.nl); }
inline double up(double x) { return x; }
inline double lo(double x) { return x; }
inline I up(const I &x) { return I(-x.hi, x.hi); }
inline I lo(const I &x) { return I(x.nl, -x.nl); }
inline double top(double x) { return x; }
inline double top(const I &x) { return x.hi; }
inline double Sqrt(double x) { return std::sqrt(x); }
inline I Sqrt(const I &x) {
  double l = -x.nl;
  if (l < 0) {
    if (l > -1e-300) l = 0;
    else throw Fail("sqrt of negative");
  }
  volatile double h = std::sqrt((double)x.hi), s = std::sqrt(l);
  double s2 = s > 0 ? std::nextafter((double)s, -1.0) : 0.0;
  return I(-s2, h);
}
// ln 2 enclosure
inline I LN2() { return I(-0.693147180559945286, 0.693147180559945398); }  // 0.69314718055994530941...
inline double Exp(double x) { return std::exp(x); }
inline I exp_pt(double x) {
  if (x < -700) return I(0, 1.0e-300);
  if (x > 700) throw Fail("exp overflow");
  double k = std::floor(x / 0.6931471805599453 + 0.5);
  I r = pt(x) - pt(k) * LN2();  // |r|<=.36
  I s = I(1), t = I(1);
  for (int j = 1; j <= 17; j++) {
    t = t * r / I(j);
    s = s + t;
  }
  // remainder: |r|^18/18! * 1/(1-|r|/19) <= .4^18/18!*1.03 < 1.2e-23
  s = s + I(1.2e-23, 1.2e-23);
  double p = std::ldexp(1.0, (int)k);
  return I(s.nl * p, s.hi * p);
}
inline I Exp(const I &x) {
  I a = exp_pt(-x.nl), b = (-x.nl == x.hi) ? a : exp_pt(x.hi);
  return I(a.nl, b.hi);
}
inline double Log(double x) { return std::log(x); }
inline I log_pt(double x) {
  if (!(x > 0)) throw Fail("log of nonpositive");
  int e;
  double m = std::frexp(x, &e);
  if (m < 0.7071) {
    m *= 2;
    e -= 1;
  }  // m in [.707,1.4142]
  I z = (pt(m) - I(1)) / (pt(m) + I(1));
  I z2 = z * z;
  I s = I(0), p = z;  // |z|<=.1716
  for (int j = 0; j <= 11; j++) {
    s = s + p / I(2 * j + 1);
    p = p * z2;
  }
  // remainder sum_{j>=12} |z|^(2j+1)/(2j+1) <= .1716^25/25/(1-.03) < 4e-21
  s = s + I(4e-21, 4e-21);
  return I(2) * s + I(e) * LN2();
}
inline I Log(const I &x) {
  I a = log_pt(-x.nl), b = (-x.nl == x.hi) ? a : log_pt(x.hi);
  return I(a.nl, b.hi);
}
template <class T> T Pow(const T &x, const T &a) { return Exp(Log(x) * a); }
template <class T> T ipow(T x, int n) {
  T r = C<T>(1);
  if (n < 0) {
    x = C<T>(1) / x;
    n = -n;
  }
  while (n) {
    if (n & 1) r = r * x;
    x = x * x;
    n >>= 1;
  }
  return r;
}
template <class T> T PiT();
template <> inline double PiT<double>() { return M_PI; }
template <> inline I PiT<I>() { return I(-3.14159265358979311, 3.14159265358979356); }  // 3.14159265358979323846
inline double hull(double a, double b) { return std::max(a, b); }  // (only used by the search, T=double)
// the smaller one of two upper bounds (both are valid, so any choice is valid)
template <class T> T mn(const T &a, const T &b) { return F(up(a)) <= F(up(b)) ? a : b; }
// every side condition of a proof goes through chk
inline bool chk(bool c, const char *m) {
  if (!c) throw Fail(m);
  return true;
}
template <class T> struct IsI {
  static const bool v = false;
};
template <> struct IsI<I> {
  static const bool v = true;
};
// run-time test that the rounding mode is upward and that the elementary functions enclose known values (13 digits)
inline void self_test() {
  volatile double a = 1, b = 3;
  double u = a / b, d = -((-a) / b);
  chk(d < u && u - d < 1e-16, "self test: rounding mode");
  auto in = [](const I &x, double l, double h) { return C<I>(l, 1e13) < x && x < C<I>(h, 1e13) && x.hi + x.nl < 1e-13; };
  chk(in(Exp(I(1)), 27182818284590.0, 27182818284591.0), "self test: exp");
  chk(in(Log(I(10)), 23025850929940.0, 23025850929941.0), "self test: log");
  chk(in(Sqrt(I(2)), 14142135623730.0, 14142135623731.0), "self test: sqrt");
  chk(in(Exp(-I(5)) * Exp(I(5)), 9999999999999.0, 10000000000001.0), "self test: exp(-x)exp(x)");
}
