// Own interval arithmetic: IEEE double endpoints, every operation is done in
// round-to-nearest and then pushed outward by one ulp (nextafter).
// + - * / sqrt are correctly rounded by IEEE 754, so this is rigorous.
// log, exp, Phi (normal distribution function) are own series with explicit
// remainder bounds; libm is used only to guess starting points that are then verified.
#pragma once
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <limits>

static const double INF = std::numeric_limits<double>::infinity();
static inline double dn(double a) { return std::nextafter(a, -INF); }
static inline double up(double a) { return std::nextafter(a, INF); }
static inline void die(const char* s) { fprintf(stderr, "FATAL: %s\n", s); std::abort(); }

struct iv {
    double lo, hi;
    iv() : lo(0), hi(0) {}
    iv(double a) : lo(a), hi(a) { if (!(a == a)) die("nan"); }
    iv(double a, double b) : lo(a), hi(b) { if (!(a <= b)) die("bad interval"); }
};
static inline iv operator+(iv a, iv b) { return iv(dn(a.lo + b.lo), up(a.hi + b.hi)); }
static inline iv operator-(iv a, iv b) { return iv(dn(a.lo - b.hi), up(a.hi - b.lo)); }
static inline iv operator-(iv a) { return iv(-a.hi, -a.lo); }
static inline iv operator*(iv a, iv b) {
    double p = a.lo * b.lo, q = a.lo * b.hi, r = a.hi * b.lo, s = a.hi * b.hi;
    return iv(dn(std::min(std::min(p, q), std::min(r, s))), up(std::max(std::max(p, q), std::max(r, s))));
}
static inline iv operator/(iv a, iv b) {
    if (b.lo <= 0 && b.hi >= 0) die("division by an interval containing 0");
    double p = a.lo / b.lo, q = a.lo / b.hi, r = a.hi / b.lo, s = a.hi / b.hi;
    return iv(dn(std::min(std::min(p, q), std::min(r, s))), up(std::max(std::max(p, q), std::max(r, s))));
}
static inline iv sqr(iv a) {
    double m = std::max(std::fabs(a.lo), std::fabs(a.hi));
    double l = (a.lo <= 0 && a.hi >= 0) ? 0.0 : std::min(std::fabs(a.lo), std::fabs(a.hi));
    return iv(std::max(0.0, dn(l * l)), up(m * m));
}
static inline iv isqrt(iv a) {
    if (a.hi < 0) die("sqrt of negative");
    double l = a.lo <= 0 ? 0.0 : std::max(0.0, dn(std::sqrt(a.lo)));
    return iv(l, up(std::sqrt(a.hi)));
}
static inline iv hull(iv a, iv b) { return iv(std::min(a.lo, b.lo), std::max(a.hi, b.hi)); }
static inline iv imin(iv a, iv b) { return iv(std::min(a.lo, b.lo), std::min(a.hi, b.hi)); }
static inline iv imax(iv a, iv b) { return iv(std::max(a.lo, b.lo), std::max(a.hi, b.hi)); }
static inline double mag(iv a) { return std::max(std::fabs(a.lo), std::fabs(a.hi)); }

// 2*atanh(s) for |s| <= 0.35
static iv two_atanh(iv s) {
    if (mag(s) > 0.35) die("atanh range");
    const int K = 24;
    iv s2 = sqr(s), p = s, sum = s;
    for (int k = 1; k <= K; k++) { p = p * s2; sum = sum + p / iv(2.0 * k + 1); }
    // tail: sum_{k>K} |s|^{2k+1}/(2k+1) <= |s|^{2K+3}/((2K+3)(1-s^2))
    iv t = iv(mag(p)) * iv(s2.hi) / (iv(2.0 * K + 3) * (iv(1.0) - iv(s2.hi)));
    return iv(2.0) * (sum + iv(-t.hi, t.hi));
}
static iv LN2, SQ2, PI_, INVSQ2PI;

static iv log_pt(double x) {
    if (!(x > 0)) die("log of nonpositive");
    int e; double m = std::frexp(x, &e);
    if (m < 0.70710678) { m *= 2; e--; }
    iv s = (iv(m) - iv(1.0)) / (iv(m) + iv(1.0));
    return two_atanh(s) + iv((double)e) * LN2;
}
static iv ilog(iv a) { if (!(a.lo > 0)) die("log"); return iv(log_pt(a.lo).lo, log_pt(a.hi).hi); }

static iv exp_pt(double x) {
    if (std::fabs(x) > 600) die("exp range");
    double k = std::floor(x / 0.6931471805599453 + 0.5);
    iv r = iv(x) - iv(k) * LN2;          // |r| <= 0.35
    if (mag(r) > 0.36) die("exp reduction");
    const int N = 18;
    iv p(1.0), sum(1.0);
    for (int n = 1; n <= N; n++) { p = p * r / iv((double)n); sum = sum + p; }
    // tail <= 2 |r|^{N+1}/(N+1)!
    iv t = iv(2.0) * iv(mag(p)) * iv(mag(r)) / iv((double)(N + 1));
    sum = sum + iv(-t.hi, t.hi);
    double s = std::ldexp(1.0, (int)k);  // exact
    return sum * iv(s);
}
static iv iexp(iv a) { return iv(exp_pt(a.lo).lo, exp_pt(a.hi).hi); }

// Phi(t) = 1/2 + phi(t) * sum_{n>=0} t^{2n+1}/(2n+1)!!   (all terms of one sign)
static iv Phi_pt(double t) {
    double a = std::fabs(t);
    if (a > 7.5) die("Phi range");
    iv A(a), A2 = sqr(A), p = A, sum = A;
    int n = 0;
    while (true) {
        n++;
        p = p * A2 / iv(2.0 * n + 1);
        sum = sum + p;
        if (n > 2000) die("Phi series");
        // ratio of the following terms <= a^2/(2n+3); stop if <= 1/2 and the term is tiny
        if (A2.hi <= 0.5 * (2.0 * n + 3) && p.hi < 1e-22) break;
    }
    // tail <= p * (1/2 + 1/4 + ...) = p
    sum = sum + iv(0.0, up(p.hi));
    iv ph = INVSQ2PI * iexp(iv(-0.5) * A2);
    iv v = ph * sum;
    iv r = t >= 0 ? iv(0.5) + v : iv(0.5) - v;
    return iv(std::max(r.lo, 0.0), std::min(r.hi, 1.0));
}

// quantile: rigorous enclosure of Phi^{-1}(q), q an interval inside (0,1)
static iv Phi_inv(iv q, double guess = NAN) {
    if (!(q.lo > 0 && q.hi < 1)) die("quantile argument");
    double m = 0.5 * (q.lo + q.hi), t = guess == guess ? guess : 0.0;
    for (int it = 0; it < 60; it++) {     // non-rigorous Newton iteration (libm)
        double F = 0.5 * std::erfc(-t / 1.4142135623730951), f = std::exp(-t * t / 2) * 0.3989422804014327;
        double d = (F - m) / f;
        d = std::max(-0.5, std::min(0.5, d));
        t -= d;
        if (std::fabs(d) < 1e-15 * (1 + std::fabs(t))) break;
    }
    double de = 4e-16 / (std::exp(-t * t / 2) * 0.3989) + 4e-16, l, h;
    for (l = t - de;; de *= 2, l = t - de) if (Phi_pt(l).hi < q.lo) break;   // rigorous
    de = 4e-16 / (std::exp(-t * t / 2) * 0.3989) + 4e-16;
    for (h = t + de;; de *= 2, h = t + de) if (Phi_pt(h).lo > q.hi) break;   // rigorous
    return iv(l, h);
}

static void iv_init() {
    // ln 2 = 2 atanh(1/3); sqrt 2; pi = 16 atan(1/5) - 4 atan(1/239) (Machin)
    LN2 = two_atanh(iv(1.0) / iv(3.0));
    SQ2 = isqrt(iv(2.0));
    auto atan_inv = [](double n) {
        iv x = iv(1.0) / iv(n), x2 = sqr(x), p = x, s = x; const int K = 14;
        for (int k = 1; k <= K; k++) { p = p * x2; iv u = p / iv(2.0 * k + 1); s = (k & 1) ? s - u : s + u; }
        iv t = p * x2 / iv(2.0 * K + 3);  // alternating series
        return s + iv(-t.hi, t.hi);
    };
    PI_ = iv(16.0) * atan_inv(5) - iv(4.0) * atan_inv(239);
    INVSQ2PI = iv(1.0) / isqrt(iv(2.0) * PI_);
}
