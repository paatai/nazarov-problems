// Curated by Paata Ivanisvili
// Refined direct comparison, n >= 116.  Every function is a template: T=double selects parameters, T=I (outward rounded intervals) proves.
// The numbers (1.1),(1.2),... refer to PROOFS.md, Part R.  Group of dimensions n<=N<=u, cell a/N in [rm,rp], H_f/a in [hm,hp].
#pragma once
#include "ival.hpp"
#include <array>
// binomial coefficients, factorials, phi(t)=(t+2)/2+3/(4t+2), l(t)=t(t+1)^2/phi(t)
static double comb_(int n, int k) {
  double r = 1;
  for (int i = 0; i < k; i++) r = rnd(r * (n - i) / (i + 1));
  return r;
}
template <class T> T fact(int k) {
  T r = C<T>(1);
  for (int i = 2; i <= k; i++) r = r * C<T>(i);
  return r;
}
template <class T> T phi(const T &t) { return (t + C<T>(2)) / C<T>(2) + C<T>(3) / (C<T>(4) * t + C<T>(2)); }
template <class T> T ellt(const T &t) {
  T s = t + C<T>(1);
  return t * s * s / phi(t);
}
// constants of the position, see R.1: L<=A^{1/N}, |S-Id|^2<=d0, Var Q<=v, b_*<=bp, |S|<=alpha, delta, A_2, D_e, |S_ee-1|<=dev, Phi, t<=T0, varpi, m0=(3/4)^{n-1}/L^n, R<=Rmax
template <class T> struct Pos {
  int n, u;
  T nn, uu, L, d0, v, bp, alpha, delta, A2, De, dev, Phi, T0, varpi, m0, Rmax, b1three;
};

// ---- R.2, constant f_0: x^5 exp(3 l(1-x)) >= 1-f_0(1-x) on [0,1] for all l>=k/200
static std::map<int, double> f0f;
static std::map<int, bool> f0a;
template <class T> T f0const(const T &l) {
  int k = (int)std::floor(F(lo(l)) * 200 - 1e-9);
  if (!f0f.count(k)) {
    double lr = k / 200., f = 5 - 3 * lr;
    for (int i = 1; i <= 400; i++) {
      double y = i / 400.;
      f = std::max(f, (1 - std::pow(1 - y, 5) * std::exp(3 * lr * y)) / y);
    }
    f0f[k] = std::ceil(std::max(f + .03, 5 - 3 * lr + .063 * lr) * 1000) / 1000;
  }
  double fk = rnd(f0f[k] * 1000);
  if (IsI<T>::v && !f0a.count(k)) {
    I l_ = C<I>(k, 200), f_ = C<I>(fk, 1000);
    chk(I(5) - I(3) * l_ + I(15) * l_ / I(250) <= f_, "f0 near 0");  // y<=1/250: (1-y)^5 e^{3ly} >= (1-5y)(1+3ly)
    for (double y = .0039;;) {
      double y2 = y * 1.008;
      I a = pt(y), b = pt(y2);
      if ((I(1) - f_ * a).hi < 0) break;
      chk(y2 < .99, "f0 range");
      I va = I(5) * Log(I(1) - a) + I(3) * l_ * a, vb = I(5) * Log(I(1) - b) + I(3) * l_ * b;  // concave in y: minimum at an end point
      double m = std::min(va.lo(), vb.lo());
      chk(Exp(pt(m)) >= I(1) - f_ * a, "f0 grid");
      y = y2;
    }
    f0a[k] = true;
  }
  return C<T>(fk, 1000);
}
// ---- R.2, (2.2): A_2 and D_e by the auxiliary body, minimum over the offset i
template <class T> T A2bound(int n, int u, const T &L, const T &v, const T *Phi, T varpi, T &De) {
  T nn = C<T>(n), uu = C<T>(u), one = C<T>(1);
  T m0 = up(Exp((nn - 1) * Log(C<T>(3, 4)) - nn * Log(L))), m67 = up(Exp((nn - 1) * Log(C<T>(67, 100)) - nn * Log(L)));
  T U = one - C<T>(14, 10) * m67;
  T Ph = Phi ? *Phi : up(v / ellt(C<T>(3, 4)) + C<T>(5, 2) * m0);
  T eps = m0 + C<T>(16, 100) * Ph;
  T best = C<T>(1000);
  De = C<T>(1000);
  for (int i = 0; i <= 4; i++) {
    T l = lo(L * Exp(C<T>(i, u)));
    T lh = up(L * Exp(C<T>(i, n)));
    if (F(lh) > 1.055) break;
    T y = C<T>(3) * (l - one);
    T a = (uu + 2) * Log(one + y / (uu + 2));
    T b1 = C<T>(2) * Log(one + y / (uu + 2)), b2 = C<T>(2) * Log(one + y / (nn + 2));
    T w = lo(ipow(l, 5) * Exp(-(a + hull(b1, b2))));  // lower bound of w4 at l for all N in [n,u]
    T f0 = f0const<T>(l);
    T Fc = up(uu * (uu + 1) / ((uu + 2) * (uu + 3) * U * w));
    T den = one - Fc * eps;
    if (F(lo(den)) < .5) continue;
    T x = up((C<T>(8) * Fc + C<T>(2) * f0 * Exp(C<T>(i - 1)) / ((nn - 1) * l)) / den);
    best = mn(best, x);
    De = mn(De, up(C<T>(6) * Fc + C<T>(3) * f0 * Exp(C<T>(i - 1)) / ((nn - 1) * l) - 1));
  }
  chk(F(best) < 900, "A2");
  return best;
}
// ---- (1.3): number c with U(S/N,S/N)<=c/N for all N>=n if |S-Id|^2<=d0 ; returns c/n
template <class T> T vrc(int n, const T &d0) {
  T nn = C<T>(n), xi = (nn + 3) * (nn + 4) / ((nn + 1) * (nn + 2)) - 1;
  T c = up(((C<T>(1) + C<T>(8) * (nn + d0) / (nn * nn)) / (C<T>(1) + xi) - 1) * nn) * C<T>(1000000001, 1000000000);
  if (!(F(c) > 4.0000001)) c = C<T>(40000001, 10000000);
  c = up(c);
  if (IsI<T>::v) {
    T d = up(d0);
    std::vector<T> p = {C<T>(0) - C<T>(16) * d, C<T>(12) * c - (C<T>(16) + C<T>(24) * d), C<T>(7) * c - (C<T>(14) + C<T>(8) * d), c - 4};
    for (int i = 0; i < 4; i++) {
      T s = C<T>(0);
      for (int j = i; j < 4; j++) s = s + p[j] * C<T>(comb_(j, i)) * ipow(nn, j - i);
      chk(s >= C<T>(0), "nv");
    }
  }
  return up(c / nn);
}
// ---- R.1: iteration of (1.3)-(1.8), start values delta, alpha ; every line uses only bounds which are already proved
template <class T> Pos<T> position(int n, int u, const T &rp, const T &hm, const T &c1, T delta, T alpha, int rounds = 10) {
  Pos<T> P;
  P.n = n;
  P.u = u;
  T nn = P.nn = C<T>(n), one = C<T>(1);
  P.uu = C<T>(u);
  T varpi = P.varpi = up(Exp(-(nn / 2) * Log(one + C<T>(2, n))));
  T xi = (nn + 3) * (nn + 4) / ((nn + 1) * (nn + 2)) - 1;
  T d0 = up(C<T>(25, 4) * delta), vu = vrc(n, d0), v = vu, bp = C<T>(1000), A2, De, dev = C<T>(9, 10), Phi, L, T0;
  bool hasPhi = false, okT = false;  // vu: bound of U(S/N,S/N) for all N>=n, v<=vu: bound of Var Q
  static const int cu[8] = {4, 8, 12, 16, 22, 30, 40, 52};
  // t <= h_K = c/z <= c b sqrt(6 alpha/pi); c1<0 means the bound C = b c <= |c1| is used
  auto t0f = [&]() {
    T q = Sqrt(C<T>(6) * alpha / PiT<T>());
    return F(c1) < 0 ? up((C<T>(0) - c1) * q) : up(c1 * bp * q);
  };
  auto devf = [&]() {  // |S_ee-1| <= dev : S_ee-1 = b E_mu (t^3-1)(X_e^2-1), Cauchy with (t^3-1)^2 <= (111+69t^5)/40 phi(t)(t-1)^2
    T uu = P.uu, c4 = C<T>(6) * (uu + 1) * (uu + 2) / ((uu + 3) * (uu + 4));
    T He = c4 * alpha * alpha - C<T>(2) * alpha + one + v + C<T>(2) * Sqrt((c4 - one) * v) * alpha;
    return up(Sqrt(Phi * (C<T>(111) * bp * bp * De + C<T>(69) * bp * He) / 40));
  };
  for (int it = 0; it < rounds; it++) {
    L = lo(Exp(-rp - delta / nn));
    T best = C<T>(1000);
    for (int q : cu) {
      T c = L * C<T>(250 - q, 250);
      T k0 = (one + c + c * c) / (c * c * c * (one + c));
      T z = varpi * Exp(nn * Log(C<T>(250 - q, 250))) * nn / ((nn - 6) * ipow(c, 6));
      best = mn(best, up(C<T>(8) * alpha * alpha * (k0 * k0 * v + z)));
    }
    d0 = mn(d0, best);
    vu = mn(vu, vrc(n, d0));
    v = mn(v, vu);
    T H2 = up(C<T>(8) * alpha * alpha + d0);
    if (okT) {  // A2 and the entropy route use t<=T0<2.3, which was proved in an earlier round without them
      A2 = A2bound(n, u, L, v, hasPhi ? &Phi : (const T *)nullptr, varpi, De);
      T dl = lo(Exp(C<T>(3) * Log(L) * nn / (nn - 1)));
      T kap = up((dl - one - Log(dl)) / (C<T>(2) * (one - dl) * (one - dl)));
      T C0 = bp * bp * A2 + bp * H2 / 4;
      T den = nn - 1 - C<T>(5) * kap * C0;
      if (F(lo(den)) > 5) {
        T x = up((one - hm) * nn * rp / den);
        Phi = hasPhi ? mn(Phi, x) : x;
        hasPhi = true;
      }
      if (hasPhi) {
        T D0 = bp * ellt(T0) * Phi;
        v = mn(v, up(D0 + C<T>(4) * (one + D0) / (nn * (nn + 4))));
        d0 = mn(d0, up(C<T>(5) * C0 * Phi));
        dev = mn(dev, devf());
        alpha = mn(alpha, up(one + dev));
      }
    }
    best = C<T>(1000);
    T bestu = C<T>(1000);  // b_*-1 <= best (all N of the group), N(b_*-1) <= n bestu (all N>=n, because Var Q<=vu n/N)
    for (int q : cu) {
      T c = L * C<T>(250 - q, 250), x1 = (c + 2) / (C<T>(2) * c * (one + c) * (one + c)),
        x2 = varpi * Exp(nn * Log(C<T>(250 - q, 250))) / ((nn - 1) * c);
      best = mn(best, up(x1 * v + x2));
      bestu = mn(bestu, up(x1 * vu + x2));
    }
    bp = mn(bp, up(one + best));
    chk(C<T>(8) * alpha > nn * xi, "alpha form");
    T al = up(bp * Pow(one + (C<T>(8) * alpha - nn * xi) / (C<T>(2) * nn * (one + xi)) + Sqrt(C<T>(8) * vu) / 2, C<T>(3, 2)));
    alpha = mn(mn(alpha, al), up(one + Sqrt(d0)));
    {
      T dl = lo(Exp(C<T>(3) * Log(L) * nn / (nn - 1)));
      T kap = up((dl - one - Log(dl)) / (C<T>(2) * (one - dl) * (one - dl)));
      delta = mn(delta, mn(up(kap * d0), mn(up(nn * bestu), up(P.uu * best))));
    }
    T0 = t0f();
    if (T0 < C<T>(23, 10)) okT = true;
  }
  L = lo(Exp(-rp - delta / nn));
  T0 = t0f();
  chk(okT && T0 < C<T>(23, 10), "T0");
  T m0 = up(Exp((nn - 1) * Log(C<T>(3, 4)) - nn * Log(L)));
  T x = up(v / ellt(C<T>(3, 4)) + C<T>(5, 2) * m0);
  Phi = hasPhi ? mn(Phi, x) : x;
  A2 = A2bound(n, u, L, v, &Phi, varpi, De);
  dev = mn(dev, devf());
  P.L = L;
  P.d0 = d0;
  P.v = v;
  P.bp = bp;
  P.alpha = alpha;
  P.delta = delta;
  P.A2 = A2;
  P.De = De;
  P.dev = dev;
  P.Phi = Phi;
  P.T0 = T0;
  P.m0 = m0;
  P.Rmax = up(T0 * Sqrt((nn + 2) / nn));
  return P;
}
// ---- R.3 parity constants ; gamma_0 is given in tenths (g10) ; Ke,Ko: upper bounds of the even and odd constant, H=Ke/(1+gamma Ke), Cov<=b1, b_*/E Omega<=q
template <class T> struct Par {
  T Ke, H, Ko, b1, q;
};
static std::map<std::pair<int, int>, double> wvf;
static std::map<std::pair<int, int>, bool> wva;
// (3.2): c_w with (R^3 Omega-1)^2<=c_w R(R^2-1)^2 on [.8,Rmax]
template <class T> T wvar(int g10, const Pos<T> &P) {
  int Rm = (int)std::ceil(F(P.Rmax) * 20 + 1e-9);
  auto key = std::make_pair(g10, Rm);
  double g0 = g10 / 10.;
  if (!wvf.count(key)) {
    double s = 0, R2 = Rm / 20.;
    for (int i = 0; i <= 2000; i++) {
      double R = .8 + (R2 - .8) * i / 2000;
      if (std::fabs(R - 1) < 1e-4) continue;
      double w = R * R * R * std::exp(g0 * (1 - R * R) / 2) - 1;
      s = std::max(s, w * w / (R * (R * R - 1) * (R * R - 1)));
    }
    wvf[key] = std::ceil((s * 1.05 + .003) * 1e5) / 1e5;
  }
  double S = rnd(wvf[key] * 1e5);
  if (IsI<T>::v && !wva.count(key)) {
    I g = C<I>(g10, 10), S_ = C<I>(S, 1e5);
    struct Q {
      double a, b;
      int d;
    };
    std::vector<Q> st;
    int M = 700;
    double a0 = .8, b0 = Rm / 20.;
    a0 = .7999999;
    b0 += 1e-9;
    for (int i = 0; i < M; i++) st.push_back({a0 + (b0 - a0) * i / M, a0 + (b0 - a0) * (i + 1) / M, 0});
    while (!st.empty()) {
      Q z = st.back();
      st.pop_back();
      I R(-z.a, z.b), q = R * R, th = hull(q, I(1));
      I mv = Exp(Log(th) * C<I>(3, 2) + g * (I(1) - th) / 2) * (C<I>(3, 2) / th - g / 2);
      bool ok = (mv * mv / R) <= S_;
      if (!ok && (z.a > 1 || z.b < 1)) {
        I w = (R * R * R * Exp(g * (I(1) - q) / 2) - 1) / (q - 1);
        double m = std::max(std::fabs(w.lo()), std::fabs(w.hi));
        ok = (pt(m) * pt(m) / R) <= S_;
      }
      if (ok) continue;
      if (z.d > 12) throw Fail("wvar");
      double m = .5 * (z.a + z.b);
      st.push_back({z.a, m, z.d + 1});
      st.push_back({m, z.b, z.d + 1});
    }
    wva[key] = true;
  }
  return C<T>(S, 1e5);
}
// (3.1), (3.2)
template <class T> void b1const(int g10, const Pos<T> &P, T &b1, T &q) {
  T n = P.nn, g = C<T>(g10, 10), one = C<T>(1);
  T c = F(P.L) > .8 ? C<T>(7, 10) : C<T>(65, 100);
  chk(c < P.L, "c<L");
  T Om = Exp(g * (one - c * c) / 2);
  chk(one + (g - one) * c * c * c - g * c * c * c * Om < C<T>(0), "Omega lower");
  T err = P.varpi * Exp(n * Log(c / P.L)) * (n / ((n - 1) * c) + (g - one) / 2);
  q = up(one / (one - err));
  T Cg = g10 > 30 ? Exp((g - 3) / 2) * Pow(C<T>(30, g10), C<T>(3, 2)) : one;
  b1 = up(q * Cg);
  if (g10 > 33 && F(P.L) > .82) {
    T cw = wvar<T>(g10, P);
    T e8 = C<T>(8, 10);
    T s = P.varpi * Exp(n * Log(e8 / P.L)) * n / ((n - 1) * e8);
    T cg = Cg - one;
    s = s * (one + cg * cg);
    b1 = mn(b1, up(one + q * Sqrt((cw * P.v + s) * P.De)));
  }
}
// (3.6): one number Ke, tested for every integer N of the group
template <class T> Par<T> parity(int g10, const Pos<T> &P) {
  Par<T> R;
  b1const(g10, P, R.b1, R.q);
  double bf = F(up(R.b1)), gf = g10 / 10. / P.u;
  double a = .5, b = 40;
  auto num = [&](double g, double bb, double H) { return bb * bb * (1 + g * bb - g * H) / (bb + H + g * bb * bb); };
  for (int i = 0; i < 60; i++) {
    double k = (a + b) / 2, H = k / (1 + gf * k);
    if (gf * k * k / (1 + gf * k) - num(gf, bf, H) > 0) b = k;
    else a = k;
  }
  double K = std::ceil(b * (1 + 3e-6) * 1e5) / 1e5;
  T Ke = C<T>(rnd(K * 1e5), 1e5), one = C<T>(1), g = C<T>(g10, 10);
  if (IsI<T>::v) {
    for (int N = P.n; N <= P.u; N++) {
      T ga = g / C<T>(N), H = Ke / (one + ga * Ke), b1 = R.b1;
      chk(ga * Ke * Ke / (one + ga * Ke) > b1 * b1 * (one + ga * b1 - ga * H) / (b1 + H + ga * b1 * b1), "parity");
    }
  }
  T ga = g / P.uu;
  R.Ke = Ke;
  R.H = up(Ke / (one + ga * Ke));
  R.Ko = up((Ke + R.b1) / (one + ga * Ke));
  chk(one - g / P.nn * R.b1 > C<T>(0), "Ko monotone");
  return R;
}
// ---- R.4 radial multiplier u=1+q(R-A)_+^2, A>=max(1,c), u<=R/c for R>=c, and beta<=u^2-kap(u'+(gamma_0R-1/R)u/2)^2 on [1/3,Rmax]
struct Rad {
  double be, A, q;
};
typedef std::array<int, 4> K4;
static std::map<K4, Rad> radf;
static std::map<K4, bool> rada;
template <class T> Rad radial(const T &kap, const T &c, const T &Rmax, int g10) {
  int k = (int)std::ceil(F(up(kap)) * 8000 + 1e-7), ci = (int)std::ceil(F(up(c)) * 200 + 1e-7), Ri = (int)std::ceil(F(up(Rmax)) * 20 + 1e-7);
  K4 key = {k, ci, Ri, g10};
  auto it = radf.find(key);
  if (it == radf.end()) {
    double kf = k / 8000., cf = ci / 200., Rf = Ri / 20., g0 = g10 / 10.;
    Rad best = {-9, 1, 0};
    for (int ia = 0; ia < 13; ia++) {
      double c1 = std::max(1., cf), A = c1 + ia * (std::max(1.08, cf + .06) - c1) / 12;
      A = std::ceil(A * 1000 - 1e-9) / 1000;
      for (int iq = 0; iq < 26; iq++) {
        double q = .15 * iq, s = Rf - A;
        if (s > 0 && A - cf + s - cf * q * s * s < 1e-9) break;
        double m = 9;
        for (int i = 0; i <= 200; i++) {
          double R = 1 / 3. + (Rf - 1 / 3.) * i / 200, x = std::max(R - A, 0.), w = 1 + q * x * x, z = 2 * q * x + (g0 * R - 1 / R) / 2 * w;
          m = std::min(m, w * w - kf * z * z);
          if (m < best.be) break;
        }
        if (m > best.be) best = {m, A, q};
      }
    }
    best.be = std::floor((best.be - .0005) * 1e5) / 1e5;
    radf[key] = best;
    it = radf.find(key);
  }
  Rad r = it->second;
  if (IsI<T>::v && !rada.count(key)) {
    I ka = C<I>(k, 8000), ca = C<I>(ci, 200), Ra = C<I>(Ri, 20), A = C<I>(rnd(r.A * 1000), 1000), q = C<I>(rnd(r.q * 100), 100), g = C<I>(g10, 10),
      be = C<I>(rnd(r.be * 1e5), 1e5), s = Ra - A;
    chk(rnd(r.A * 1000) >= 5.0 * ci && rnd(r.A * 1000) >= 1000, "A>=max(1,c)");
    if (F(s) > 0) chk(A - ca + s - ca * q * s * s >= I(0), "u<=R/c");
    for (I R : {C<I>(1, 3), A}) {
      I z = (g * R - I(1) / R) / 2;
      chk(I(1) - ka * z * z >= be, "beta left");
    }
    chk(g * A - I(1) / A >= I(0), "pos");
    if (F(s) > 0) {
      struct Q {
        double a, b;
        int d;
      };
      std::vector<Q> st;
      double a0 = A.lo(), b0 = Ra.hi;
      int M = 60;
      for (int i = 0; i < M; i++) st.push_back({a0 + (b0 - a0) * i / M, i + 1 == M ? b0 : a0 + (b0 - a0) * (i + 1) / M, 0});
      while (!st.empty()) {
        Q z = st.back();
        st.pop_back();
        I a = pt(z.a), b = pt(z.b);
        I xa = a - A, xb = b - A;
        if (xa.nl > 0) xa.nl = 0;
        I ua = I(1) + q * xa * xa, ub = I(1) + q * xb * xb;
        I y = I(2) * q * xb + (g * b - I(1) / b) / 2 * ub;
        if (ua * ua - ka * y * y >= be) continue;
        if (z.d > 14) throw Fail("radial");
        double m = .5 * (z.a + z.b);
        st.push_back({z.a, m, z.d + 1});
        st.push_back({m, z.b, z.d + 1});
      }
    }
    rada[key] = true;
  }
  return r;
}
// (4.2): e=e_j, g=g_j, be=beta
template <class T> struct SD {
  T e, g, be;
  Rad ar;
  bool ok;
};
template <class T> SD<T> slice_den(int j, const Pos<T> &P, const T &K, int g10, int o) {
  SD<T> r;
  T cmin = lo(P.L * Exp(C<T>(o, P.u))), cmax = up(P.L * Exp(C<T>(o, P.n)));
  r.e = up(C<T>(2) * P.varpi * P.nn * fact<T>(j - 1) * Exp(C<T>(o)) / ((P.nn - 1) * (P.nn - 3) * cmin));
  r.g = up(K * C<T>(j * j) / (cmin * cmin));
  r.ar = radial<T>(up(K / P.nn), cmax, P.Rmax, g10);
  r.be = C<T>(rnd(r.ar.be * 1e5), 1e5);
  r.ok = r.ar.be > .4;
  return r;
}
template <class T> T errj(int j, const Pos<T> &P, const T &K) {  // cut-off at R<1/3 : varpi N^j (1/2+K/(N-3)) 3^(3-N) L^(-N) <= 1e-6, decreasing in N
  if (IsI<T>::v) {
    T x = Log(C<T>(1, 2) + K / (P.nn - 3)) + C<T>(j) * Log(P.nn) + Log(P.varpi) - P.nn * Log(P.L) - (P.nn - 3) * Log(C<T>(3));
    chk(x < Log(C<T>(1, 1000000)), "err");
    chk(C<T>(j, P.n) + Log(C<T>(1, 3) / P.L) < C<T>(0), "err decreasing");
  }
  return C<T>(1, 1000000);
}
template <class T> T slice_val(int j, const T &Ap, const T &mj, const Pos<T> &P, const T &K, int g10, int o, bool &ok) {
  SD<T> s = slice_den(j, P, K, g10, o);
  ok = s.ok;
  if (!ok) return C<T>(1);
  T m = mn(mj, up(P.uu * Ap));
  return up((s.be * m + s.g * (Ap + s.e) + errj(j, P, K)) / (s.be + s.g / P.uu));
}
// ---- (5.2): D_W
typedef std::array<int, 6> K6;
static std::map<K6, double> dwf;
static std::map<K6, bool> dwa;
static double dwsup_(int g10, const Rad &ar, int Rc100, int Rm20, int m, bool prove) {
  K6 key = {g10, (int)rnd(ar.A * 1000), (int)rnd(ar.q * 100), Rc100, Rm20, m};
  double g0 = g10 / 10., p = 2 - 2. / m;
  if (!dwf.count(key)) {
    double s = 0, Rc = Rc100 / 100., Rm = Rm20 / 20.;
    for (int i = 0; i <= 500; i++) {
      double R = Rc + (Rm - Rc) * i / 500;
      if (std::fabs(R - 1) < 1e-6) continue;
      double x = std::max(R - ar.A, 0.), W = (1 + ar.q * x * x) * R * std::sqrt(R) * std::exp(g0 / 4 * (1 - R * R));
      s = std::max(s, (1 - W) * (1 - W) / (R * R * R) / std::pow(std::fabs(R * R - 1), p));
    }
    dwf[key] = std::ceil((s * 1.06 + 2e-4) * 1e6) / 1e6;
  }
  double S = dwf[key];
  if (prove && !dwa.count(key)) {
    I S_ = C<I>(rnd(S * 1e6), 1e6), g = C<I>(g10, 10), A = C<I>(key[1], 1000), q = C<I>(key[2], 100);
    chk(A >= I(1) && g10 <= 80, "dwsup: A>=1, g<=8");
    struct Q {
      double a, b;
      int d;
    };
    std::vector<Q> st;
    double a0 = Rc100 / 100. - 1e-9, b0 = Rm20 / 20. + 1e-9;
    int M = 100;
    for (int i = 0; i < M; i++) st.push_back({a0 + (b0 - a0) * i / M, a0 + (b0 - a0) * (i + 1) / M, 0});
    auto uq = [&](const I &R, I &x) {
      x = R - A;
      double l = std::max(0., x.lo()), h = std::max(0., x.hi);
      x = I(-l, h);
      return I(1) + q * x * x;
    };
    while (!st.empty()) {
      Q z = st.back();
      st.pop_back();
      I R(-z.a, z.b);
      bool ok = false;
      I x;
      if (z.b > .96 && z.a < 1.04) {
        I RR = hull(R, I(1));
        I uu = uq(RR, x);
        I Wp = Exp(Log(RR) * C<I>(3, 2) + g / 4 * (I(1) - RR * RR)) * (I(2) * q * x + uu * (C<I>(3, 2) / RR - g / 2 * RR));
        double w = std::max(std::fabs(Wp.lo()), std::fabs(Wp.hi));
        double dl = std::max(std::fabs(z.a - 1), std::fabs(z.b - 1)) * (1 + 1e-15) + 1e-300;
        I val = pt(w) * pt(w) * Exp(Log(pt(dl)) * C<I>(2, m)) / Exp(Log(R + 1) * C<I>(2 * m - 2, m)) / (R * R * R);
        ok = val <= S_;
      }
      if (!ok && (z.a > 1 || z.b < 1)) {
        I uu = uq(R, x);
        I W = uu * Exp(Log(R) * C<I>(3, 2) + g / 4 * (I(1) - R * R));
        I d = I(1) - W;
        double w = std::max(std::fabs(d.lo()), std::fabs(d.hi));
        I Q1 = R * R - 1;
        I aq = z.a > 1 ? Q1 : -Q1;
        I val = pt(w) * pt(w) / (R * R * R) / Exp(Log(aq) * C<I>(2 * m - 2, m));
        ok = val <= S_;
      }
      if (ok) continue;
      if (z.d > 16) throw Fail("dwsup");
      double mm = .5 * (z.a + z.b);
      st.push_back({z.a, mm, z.d + 1});
      st.push_back({mm, z.b, z.d + 1});
    }
    dwa[key] = true;
  }
  return S;
}
template <class T> T DW(const Pos<T> &P, int g10, const Rad &ar) {
  int Rm = (int)std::ceil(F(up(P.Rmax)) * 20 + 1e-7);
  T best = C<T>(1000);
  for (int Rc : {70, 74, 78, 82, 86, 90}) {
    if (Rc / 100. > F(P.L) * .985) continue;
    for (int m : {3, 4}) {
      double cp = dwsup_(g10, ar, Rc, Rm, m, IsI<T>::v);
      T r = C<T>(Rc, 100);
      T s = P.varpi * Exp(P.nn * Log(r / P.L)) * P.nn / ((P.nn - 1) * r);
      best = mn(best, up(C<T>(rnd(cp * 1e6), 1e6) * Pow(P.v, C<T>(m - 1, m)) * Pow(fact<T>(2 * m), C<T>(1, m)) * P.alpha / 2 + s));
    }
  }
  return best;
}
// ---- R.6 heat dissipation ; base: cell averages of the lower order part of (6.2), top: of x^{(k-2)^2/u}
template <class T> struct HS {
  std::vector<T> base, top;
};
template <class T> HS<T> heat_setup(int k, const T *A, const Pos<T> &P, int cells) {
  int h = k - 1;
  HS<T> r;
  std::vector<T> co, kp, ex;
  T one = C<T>(1);
  for (int i = 0; i < h; i++) {
    double c = comb_(h, i);
    co.push_back(up(A[i]) * C<T>(c * c) * fact<T>(h - i));
    kp.push_back(one + C<T>(4 * i, P.u));
    int e = 2 * i * (i - 1) - k * (k - 2);
    ex.push_back(C<T>(e, e >= 0 ? P.u : P.n) + C<T>(i - h));
    chk(ex.back() < C<T>(0), "exponent");
  }
  // average over the cell [c/cells,(c+1)/cells]: the lower order part is convex in x (x^(-p)-x^(kp-p) with p>0, 0<=kp-p<=1, to a power >=1), so trapezoid; x^e with 0<e<1 is concave, so midpoint
  std::vector<T> val(cells + 1, C<T>(0));
  for (int i = 0; i < h; i++) {
    double p = -F(ex[i]) / (h - i), q = F(kp[i]) - p;
    chk(p > .01 && q < .99 && (q >= 0 || p * (p + 1) > 1.01 * std::fabs(q) * (1 + std::fabs(q))), "convexity");
  }
  chk((k - 2) * (k - 2) < P.n, "concavity");
  for (int c = 1; c < cells; c++) {
    T lx = Log(C<T>(c, cells)), s = C<T>(0);
    for (int i = 0; i < h; i++) s = s + co[i] * Exp(ex[i] * lx) * ipow((one - Exp(kp[i] * lx)) / kp[i], h - i);
    val[c] = s;
  }
  for (int c = 1; c < cells; c++) {
    r.base.push_back(up((val[c] + val[c + 1]) / 2));
    r.top.push_back(up(Exp(C<T>((k - 2) * (k - 2), P.u) * Log(C<T>(2 * c + 1, 2 * cells)))));
  }
  return r;
}
template <class T> void heat(int k, const HS<T> &S, const Pos<T> &P, int cells, const T &tj, const T &om, const T &Bk, const T &rmh, T &Is, T &Fs) {
  // two valid lower bounds for the Fisher integral are compared: subtraction of the linear projection (|M|^2>=om) and of the normal one (>= M_k^2/N)
  T one = C<T>(1), pre = lo((one + C<T>(k - 2, P.u)) * (one + C<T>(k - 2, P.u))), so = F(om) > 0 ? Sqrt(om) : C<T>(0),
    e = -(one + C<T>(2 * k - 4, P.n));
  bool have = false;
  for (int lin = 0; lin < 2; lin++) {
    if (lin && !(F(om) > 0)) continue;
    T I0 = C<T>(0), S2 = C<T>(0), J = C<T>(0);
    for (int c = 1; c < cells; c++) {
      T xl = C<T>(c, cells), x = C<T>(2 * c + 1, 2 * cells),
        d = S.base[c - 1] + S.top[c - 1] * tj;  // x = mean of x over the cell; Cauchy: int 1/D >= (cell)^2/int D
      if (lin) {
        if (k == 4) d = d - x * om;
        else {
          T z = so - (Exp(e * Log(xl)) - one) * Bk;
          if (F(lo(z)) > 0) d = d - x * z * z;
        }
      }
      chk(d > C<T>(0), "cost");
      T y = lo(one / d);
      I0 = I0 + y;
      S2 = S2 + S.top[c - 1] * y * y;
      if (!lin) J = J + x * y * y;
    }
    I0 = I0 / cells;
    S2 = S2 / cells;
    T I1 = lin ? lo(pre * I0) : lo(pre * I0 + C<T>(2) * rmh * (J / cells) / I0), F1 = lo(S2 / I0);
    if (!have || F(I1) > F(Is)) {
      Is = I1;
      Fs = F1;
      have = true;
    }
  }
}
// (6.5): C_k(n)
template <class T> T Ck(int k, int n_) {
  T n = C<T>(n_), r = C<T>(1);
  for (int i = 0; i < k / 2; i++) r = r * C<T>(2 * i + 1) / (n - 1 + 2 * i);
  T d = C<T>(1);
  for (int i = 0; i < k; i++) d = d * (n + 2 * i);
  T l = C<T>(k) * (n + k - 2);
  return up(l * l * r * r * d / (n * n * fact<T>(k)));
}
// ---- R.8 tails ; comparison law (t,B_*) of (8.3) for each N: table cert/cmp.txt, proved by code/cmp_table.py
struct Cmp {
  double t, B;
};
static std::map<int, Cmp> cmpt;
// the functions g of R.8
template <class T> T gker(int k, const T &y, int ker) {
  T one = C<T>(1), z = one + y;
  if (ker == 1) {
    T w = one / ipow(z, 4);
    T s = one - w;
    return ipow(y, 5) * (C<T>(100) + C<T>(83) * y + C<T>(13) * y * y) / (C<T>(100) * ipow(z, 5)) * s * s * s;
  }
  T b = ipow(y, k / 2) * (C<T>(4) + y) / (C<T>(4) * ipow(z, k / 2 - 1));
  if (ker == 2) {
    T s = one - one / ipow(z, 5);
    b = b * s * s * s;
  }
  return b;
}
struct Tail {
  int sl, mx, ker;
};
// Schur bound T of R.8 for one dimension N
template <class T> T tail_T(int k, int N, const Pos<T> &P, const Tail &o) {
  T one = C<T>(1), n = C<T>(N);
  Cmp cm = cmpt.at(N);
  T t = C<T>(cm.t), B0 = C<T>(cm.B);
  T lam = t * Sqrt(n);
  const int M = 115;
  chk(P.b1three <= C<T>(10001, 10000), "b1");
  T J0 = P.Rmax;
  T s1 = o.ker == 1 ? Sqrt(C<T>(26, 10)) + Sqrt(C<T>(84, 10)) : Sqrt(C<T>(3)) + Sqrt(C<T>(k - 2));
  chk(s1 * s1 > C<T>(3) * (one + J0 * J0), "radial comparison");
  if (o.ker == 1) chk(N <= 126, "N0");
  if (o.ker == 2) chk(N <= 155, "N0");
  chk(o.ker == 0 || k == 10, "kernel");
  int b = o.ker ? 17 : k + 1;
  std::vector<T> vals;
  T exc = C<T>(0), prev = C<T>(0);
  for (int i = 1; i <= M; i++) {
    T x1 = C<T>(i, 50), x0 = C<T>(i - 1, 50);
    double dd = rnd(std::min(o.sl * i / 50., (double)o.mx) * 1000);
    T d = C<T>(dd, 1000);
    T l = lo(P.L * Exp(-d / n)), f = Exp(C<T>(3, 2) * (l * l - one)) / l;
    T l2 = one / (l * l);
    T g1 = gker(k, x1 * x1 * l2, o.ker), a = up(f * gker(k, x0 * x0 * l2, o.ker)), z = up(f * g1);
    exc = exc + Exp(-d) * l2 * g1;
    vals.push_back(i == 1 ? a : (F(a) > F(prev) ? a : prev));
    prev = z;
  }
  vals.push_back(prev);
  T s = C<T>(0), bj = C<T>(0);
  for (int j = 0; j < M; j++) {
    T q = up((vals[j + 1] - vals[j]) / (C<T>((j + 1.) * (j + 1.) - (double)j * j, 2500)));
    T nb = F(q) > F(bj) ? q : bj;
    T xj = C<T>(j, 50);
    s = s + up(nb - bj) * Exp(-lam * xj) * (C<T>(2) * xj / lam + C<T>(2) / (lam * lam));
    bj = nb;
  }
  T main = (one + C<T>(2) * P.v) / (t * B0) * (vals[0] + s);
  exc = C<T>(31, 100) * Sqrt(n) / C<T>(50) * C<T>(b) / (n - 1 - b) * exc;
  T R = main + exc;
  if (o.ker == 1) R = R + (C<T>(280) + C<T>(900 * 126, N)) / ipow(C<T>(126), 5);
  if (o.ker == 2) R = R + (C<T>(300) + C<T>(1100 * 155, N)) / ipow(C<T>(155), 5);
  chk(P.Rmax < C<T>(23, 10), "Rmax<2.3");
  chk(C<T>(2) * P.varpi * Sqrt((n + 1) / (C<T>(2) * PiT<T>())) < C<T>(31, 100) * Sqrt(n), "cyl density");
  return up((n - 4) * (n - 6) * C<T>(k * k * comb_(k, k / 2), std::ldexp(1.0, k)) * R);
}
// omega_k and (8.4)
template <class T> T omegak(int k, int n_) {
  T n = C<T>(n_), r = C<T>(1);
  for (int i = 0; i < k / 2; i++) r = r * C<T>(2 * i + 1) / (n - 1 + 2 * i);
  T z = C<T>(k) * (n + k - 2) * r;
  return up(z * z);
}
template <class T> T ent_tail(const T &Tk, const T &om, const T &hp, bool hasa, const T &alo) {
  double best = 1e300;
  int bi = 8;
  for (int i = 8; i < 60; i++) {
    double FF = std::exp((double)i), x = FF - 1, psi = (FF * i - x) / (x * x), dp = 2 * (FF * i - x) / (x * x * x) - i / (x * x),
           v = (dp * F(Tk) + (psi - FF * dp) * F(om)) / (psi * psi);
    if (v < best) {
      best = v;
      bi = i;
    }
  }
  T E = Exp(C<T>(bi)), x = E - 1, psi = (E * bi - x) / (x * x), dp = C<T>(2) * (E * bi - x) / (x * x * x) - C<T>(bi) / (x * x);
  chk(dp > C<T>(0) && psi - E * dp > C<T>(0), "psi");
  T w = up(hp * (dp * Tk + (psi - E * dp) * om) / (psi * psi));
  if (hasa) w = mn(w, up(Tk / alo));
  return w;
}
