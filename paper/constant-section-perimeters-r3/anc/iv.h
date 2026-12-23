// Curated by Paata Ivanisvili
// Interval arithmetic in double precision.  The interval [lo,hi] is stored as (n,h) = (-lo,hi), and the rounding mode must be FE_UPWARD.
// Then both end points of a+b, a-b, a*b, a/b are obtained by rounding upwards.  The operations +,-,*,/ and sqrt are IEEE operations, so the
// enclosures are rigorous.  log, sin and cos are taken from the C library in rounding to nearest (documented error below 1 ulp) and
// are widened by 4 ulp on both sides.
#pragma once
#include <algorithm>
#include <cfenv>
#include <cfloat>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#pragma STDC FENV_ACCESS ON

struct I {
  double n, h;
  I() : n(0), h(0) {}
  I(double a) : n(-a), h(a) {}
  I(double lo, double hi) : n(-lo), h(hi) {}
  double lo() const { return -n; }
  double hi() const { return h; }
};
inline I mk(double n, double h) { I r; r.n = n; r.h = h; return r; }

inline I operator+(const I &a, const I &b) { return mk(a.n + b.n, a.h + b.h); }
inline I operator-(const I &a) { return mk(a.h, a.n); }
inline I operator-(const I &a, const I &b) { return mk(a.n + b.h, a.h + b.n); }
inline double max4(double a, double b, double c, double d) { return std::max(std::max(a, b), std::max(c, d)); }
inline I operator*(const I &a, const I &b) {
  double an = a.n, ah = a.h, bn = b.n, bh = b.h;                    // a = [-an,ah], b = [-bn,bh]
  if (an <= 0 && bn <= 0) return mk((-an) * bn, ah * bh);           // both intervals are in [0,oo)
  double up = max4(an * bn, ah * bh, (-an) * bh, ah * (-bn));       // largest product of end points
  double dn = max4((-an) * bn, (-ah) * bh, an * bh, ah * bn);       // minus the smallest product
  return mk(dn, up);
}
inline I operator*(double c, const I &b) { return c >= 0 ? mk(c * b.n, c * b.h) : mk((-c) * b.h, (-c) * b.n); }
inline I &operator+=(I &a, const I &b) { a = a + b; return a; }
inline I &operator-=(I &a, const I &b) { a = a - b; return a; }
inline I inv(const I &b) {
  if (b.n >= 0 && b.h >= 0) { fprintf(stderr, "division by an interval that contains 0\n"); abort(); }
  double lo = -b.n;
  return mk((-1.0) / b.h, 1.0 / lo);                                // 1/b = [1/hi,1/lo], b of one sign
}
inline I operator/(const I &a, const I &b) { return a * inv(b); }
inline I sqr(const I &a) {
  double m = std::max(a.n, a.h);
  if (a.n > 0 && a.h > 0) return mk(0, m * m);                      // 0 is an inner point
  double l = std::min(std::fabs(a.n), std::fabs(a.h));
  m = std::max(std::fabs(a.n), std::fabs(a.h));
  return mk((-l) * l, m * m);
}
inline I sqrti(const I &a) {
  double lo = -a.n;
  if (lo < 0) lo = 0;
  double s = std::sqrt(lo);
  s = s > 0 ? std::nextafter(s, 0.0) : 0;
  return mk(-s, std::sqrt(a.h));
}
inline I hull(const I &a, const I &b) { return mk(std::max(a.n, b.n), std::max(a.h, b.h)); }
inline double mag(const I &a) { return std::max(std::fabs(a.n), std::fabs(a.h)); }
inline I pmi(double h) { return mk(h, h); }                         // [-h,h]

// library functions
template <class F> inline double nearest(F f, double x) {
  std::fesetround(FE_TONEAREST);
  volatile double y = f(x);
  std::fesetround(FE_UPWARD);
  return y;
}
inline double upw(double y) { for (int i = 0; i < 4; i++) y = std::nextafter(y, DBL_MAX); return y; }
inline double dnw(double y) { for (int i = 0; i < 4; i++) y = std::nextafter(y, -DBL_MAX); return y; }
inline double d_log(double x) { return std::log(x); }
inline double d_sin(double x) { return std::sin(x); }
inline double d_cos(double x) { return std::cos(x); }
inline double logU(double x) { return upw(nearest(d_log, x)); }
inline double logD(double x) { return x > 0 ? dnw(nearest(d_log, x)) : -INFINITY; }
inline I logi(const I &a) { return I(logD(a.lo()), logU(a.hi())); }
inline I cosi(const I &a) {                                         // arguments in [0,3.1415926], cos is decreasing there
  if (a.lo() < 0 || a.hi() > 3.1415926) abort();
  return I(std::max(-1.0, dnw(nearest(d_cos, a.hi()))), std::min(1.0, upw(nearest(d_cos, a.lo()))));
}
inline I sini(const I &a) {                                         // arguments in [0,3.1415926]
  if (a.lo() < 0 || a.hi() > 3.1415926) abort();
  double s0 = nearest(d_sin, a.lo()), s1 = nearest(d_sin, a.hi()), l = std::min(s0, s1), u = std::max(s0, s1);
  if (a.lo() < 1.5707964 && a.hi() > 1.5707963) u = 1.0;
  return I(std::max(0.0, dnw(l)), std::min(1.0, upw(u)));
}
const I PI(3.141592653589793115998, 3.141592653589793560088);       // two neighbouring doubles
