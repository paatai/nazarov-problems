// Curated by Paata Ivanisvili
// Dynamic check of Sections 7 and 8 for a tree with n = 2 (three forks), in double-double arithmetic (about 32 digits).
// Parameters: G = 3, mu = 24, lengths L_j as in Section 5.  By symmetry the root fork has lambda = 0, the right child
// fork has lambda = mu_v, the left one has -mu_v.  The program finds mu_v* for which the lower separatrix of the saddle
// at the right child fork ends at a, the width of the window of such mu_v, and compares the arrival heights of the
// ascending curves with formula (7.1).
#include <quadmath.h>
#include <cstdio>
#include <cmath>
#include <vector>
struct R { double h, l; R(double a = 0, double b = 0) : h(a), l(b) {} };
static inline R qts(double a, double b) { double s = a + b; return R(s, b - (s - a)); }
static inline R operator+(R a, R b) {
  double s = a.h + b.h, v = s - a.h, e = (a.h - (s - v)) + (b.h - v);
  double t = a.l + b.l, w = t - a.l, f = (a.l - (t - w)) + (b.l - w);
  e += t; R q = qts(s, e); q.l += f; return qts(q.h, q.l);
}
static inline R operator-(R a) { return R(-a.h, -a.l); }
static inline R operator-(R a, R b) { return a + (-b); }
static inline R operator*(R a, R b) { double p = a.h * b.h, e = std::fma(a.h, b.h, -p); e += a.h * b.l + a.l * b.h; return qts(p, e); }
static inline R operator/(R a, R b) {
  double q1 = a.h / b.h; R r = a - b * R(q1); double q2 = r.h / b.h; r = r - b * R(q2); double q3 = r.h / b.h;
  R q = qts(q1, q2); return q + R(q3);
}
static inline bool operator<(R a, R b) { return a.h < b.h || (a.h == b.h && a.l < b.l); }
static inline bool operator>(R a, R b) { return b < a; }
static inline __float128 toq(R a) { return (__float128)a.h + a.l; }
static inline R fromq(__float128 q) { double h = (double)q; return R(h, (double)(q - h)); }
static inline R expR(R a) { return fromq(expq(toq(a))); }
static inline R sqrtR(R a) { return fromq(sqrtq(toq(a))); }
static inline R logR(R a) { return fromq(logq(toq(a))); }
struct C { R x, y; };
static inline C operator+(C a, C b) { return {a.x + b.x, a.y + b.y}; }
static inline C operator-(C a, C b) { return {a.x - b.x, a.y - b.y}; }
static inline C operator*(C a, C b) { return {a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x}; }
static inline C operator*(R s, C b) { return {s * b.x, s * b.y}; }
static inline C conj(C a) { return {a.x, -a.y}; }
static inline R nrm2(C a) { return a.x * a.x + a.y * a.y; }
static inline C inv(C a) { R n = nrm2(a); return {a.x / n, -(a.y / n)}; }
static inline C cis(R t) { __float128 s, c; sincosq(toq(t), &s, &c); return {fromq(c), fromq(s)}; }

struct Edge { int j; C w, tau; C logc; int parent, sign; R lam; };
struct Tree {
  int n; R g[8], l[8], L[8], p[8], D[8];
  std::vector<Edge> e;
  Tree(int n_, double G, double mu, std::vector<R> lams) : n(n_) {
    R s = 0, f[8];
    for (int j = 0; j <= n + 1; j++) {
      R fm = j >= 2 ? f[j - 2] : R(0);
      g[j] = R(G) * fromq(powq(2, (__float128)j / 10)); L[j] = fm + R(mu) * fromq(powq(2, 3 * (__float128)j / 10)); f[j] = fm + L[j];
      l[j] = L[j] - g[j]; p[j] = l[j] - g[j]; s = s + g[j] * l[j] + R(3) * g[j] * g[j]; D[j] = s;
    }
    size_t k = 0;
    e.push_back({n, {0, 0}, {1, 0}, {-D[n], 0}, -1, 0, lams[k++]});
    for (size_t i = 0; i < e.size(); i++) {
      Edge E = e[i]; int j = E.j; if (j == 0) continue;
      for (int sg = 1; sg >= -1; sg -= 2) {
        C t2 = E.tau * C{0, R(sg)}; C sh = L[j] * E.tau; C w2 = E.w + sh;
        R ph = -((E.w * conj(sh)).y);
        C lc = E.logc + C{g[j] * l[j] + R(3) * g[j] * g[j] + R(sg) * E.lam, R(-2 * sg) * g[j] * g[j - 1] + ph};
        R lam = (j - 1 >= 1) ? lams[k++] : R(0);
        e.push_back({j - 1, w2, t2, lc, (int)i, sg, lam});
      }
    }
  }
  // Mills ratio M(w) = Phi(-w)/phi(w), Re w > 0: continued fraction (modified Lentz), series for small |w|
  static C mills(C w) {
    if (nrm2(w).h < 9) { // Phi(-w) = 1/2 - phi(0) sum (-1)^k w^{2k+1}/(2^k k! (2k+1)); M = Phi(-w)/phi(w)
      C w2 = w * w, t = w, S = w; for (int k = 1; k < 120; k++) { t = R(-0.5) / R(k) * (t * w2); S = S + (R(1) / R(2 * k + 1)) * t; }
      static const R s2pi = sqrtR(R(2) * fromq(M_PIq));
      C P = C{R(0.5) * s2pi, 0} - S; C e2 = R(0.5) * w2; return P * (expR(e2.x) * cis(e2.y));
    }
    C f = w, c = w, d{0, 0};
    for (int k = 1; k < 3000; k++) { d = inv(w + R(k) * d); c = w + R(k) * inv(c); C del = c * d; f = f * del; if (nrm2(del - C{1, 0}).h < 1e-62) break; }
    return inv(f);
  }
  // U = log|F|_flat, G1 = F'/F - conj z, G2 = (F'/F)'
  void eval(C z, R &U, C &G1, C &G2) const {
    static const double L2PI = 0.5 * std::log(2 * M_PI); static const R isq = R(1) / sqrtR(R(2) * fromq(M_PIq)); (void)L2PI;
    int m = e.size(); C ze[64], lb[64]; double best = -1e300;
    double ex[64][3]; int has[64][3];
    for (int i = 0; i < m; i++) {
      const Edge &E = e[i]; int j = E.j; C q = conj(E.tau) * (z - E.w); ze[i] = q;
      lb[i] = {E.logc.x + g[j] * q.x - q.y * q.y, E.logc.y + (z * conj(E.w)).y + q.x * q.y + g[j] * q.y};
      double x = q.x.h, y = q.y.h, hi = l[j].h, lo = -3 * g[j + 1].h, b = lb[i].x.h;
      has[i][0] = x > lo && x < hi; ex[i][0] = b;
      has[i][1] = 1; ex[i][1] = b - ((hi - x) * (hi - x) - y * y) / 2;
      has[i][2] = 1; ex[i][2] = b - ((x - lo) * (x - lo) - y * y) / 2;
      for (int k = 0; k < 3; k++) if (has[i][k] && ex[i][k] > best) best = ex[i][k];
    }
    C S0{0, 0}, S1{0, 0}, S2{0, 0};
    for (int i = 0; i < m; i++) {
      const Edge &E = e[i]; int j = E.j; C q = ze[i], ct = conj(E.tau), ct2 = ct * ct;
      C q0 = C{g[j], R(2) * q.y}, q02 = q0 * q0 + C{1, 0}; // D = d/dzeta - conj zeta on A^0
      C T0{0, 0}, T1{0, 0}, T2{0, 0}; bool any = false;
      if (has[i][0] && ex[i][0] > best - 100) { C t = expR(lb[i].x - R(best)) * cis(lb[i].y); T0 = T0 + t; T1 = T1 + t * q0; T2 = T2 + t * q02; any = true; }
      for (int k = 1; k < 3; k++) {
        if (ex[i][k] < best - 100) continue;
        any = true;
        C v = k == 1 ? q - C{l[j], 0} : q + C{R(3) * g[j + 1], 0}; // term 1: Phi(l-zeta), derivative -phi(v); term 2: -Phi(-3g-zeta), derivative +phi(v)
        C hv = R(0.5) * (v * v); C t = isq * (expR(lb[i].x - R(best) - hv.x) * cis(lb[i].y - hv.y)); // A^0 phi(v)
        double sg = k == 1 ? -1 : 1; bool pos = v.x.h > 0;
        // value: k=1: v<0: 1 - Phi(v) = 1 - phi M(-v);  v>0: Phi(-v) = phi M(v).   k=2: v>0: -Phi(-v) = -phi M(v); v<0: Phi(v) = phi M(-v)
        C M = mills(pos ? v : R(-1) * v); double sv = k == 1 ? (pos ? 1 : -1) : (pos ? -1 : 1);
        C val = R(sv) * (t * M), d1 = R(sg) * t, d2 = R(-sg) * (v * t);
        T0 = T0 + val; T1 = T1 + q0 * val + d1; T2 = T2 + q02 * val + R(2) * (q0 * d1) + d2;
      }
      if (!any) continue;
      if (j == n) { R ip = R(1) / p[n]; C f = ip * q; C n0 = f * T0, n1 = f * T1 + ip * T0, n2 = f * T2 + (R(2) * ip) * T1; T0 = n0; T1 = n1; T2 = n2; }
      S0 = S0 + T0; S1 = S1 + ct * T1; S2 = S2 + ct2 * T2;
    }
    C i0 = inv(S0); G1 = S1 * i0; G2 = S2 * i0 - G1 * G1; U = R(best) + logR(nrm2(S0)) * R(0.5);
  }
};

// one RK4 step for z' = sg * grad U, time step chosen from |grad U| and |D^2 U|; returns the time step
static double STEP = 0.12;
static R rk(const Tree &T, C &z, int sg, const R *fixed, double *speed) { // the step is computed in full precision (no jumps)
  R U; C G, A; T.eval(z, U, G, A); C k1 = R(sg) * conj(G);
  R v = sqrtR(nrm2(G)), a = sqrtR(nrm2(A)) + R(1); if (speed) *speed = v.h;
  R d = fixed ? *fixed : R(1) / (v / R(STEP) + a / R(0.3)), d2 = d * R(0.5);
  T.eval(z + d2 * k1, U, G, A); C k2 = R(sg) * conj(G);
  T.eval(z + d2 * k2, U, G, A); C k3 = R(sg) * conj(G);
  T.eval(z + d * k3, U, G, A); C k4 = R(sg) * conj(G);
  z = z + (d / R(6)) * (k1 + R(2) * k2 + R(2) * k3 + k4);
  return d;
}
static C newton(const Tree &T, C z) {
  for (int it = 0; it < 60; it++) {
    R U; C G, A; T.eval(z, U, G, A); // solve G + A d - conj d = 0
    C d = (R(-1) / (nrm2(A) - R(1))) * (conj(A) * G + conj(G)); z = z + d; if (nrm2(d).h < 1e-60) break;
  }
  return z;
}

int main() {
  const double G = 3, mu0 = 24;
  auto make = [&](R mu) { return Tree(2, G, mu0, {R(0), mu, -mu}); };
  Tree T0 = make(0);
  printf("g = %.4f %.4f %.4f, L = %.2f %.2f %.2f, T1 = %.3f, T2 = %.3f\n", T0.g[0].h, T0.g[1].h, T0.g[2].h, T0.L[0].h, T0.L[1].h, T0.L[2].h, T0.l[1].h / T0.g[1].h, T0.l[2].h / T0.g[2].h);
  C sroot = newton(T0, C{T0.p[2] + R(1.45) / T0.g[2], 0});
  printf("root saddle at %.6f %+.1e i, box coordinate %.4f\n", sroot.x.h, sroot.y.h, ((sroot.x - T0.p[2]) * T0.g[2]).h);
  auto classify = [&](R mu, bool verbose) { // 0: ends at a; +1: passes the root fork on its right side; -1: on the left, not to a
    Tree T = make(mu); const Edge &E = T.e[1]; C s = newton(T, E.w + E.tau * C{T.p[1] + R(1.45) / T.g[1], 0});
    R U; C G1, A; T.eval(s, U, G1, A); // Hessian = -I + [[a,b],[b,-a]]
    R a = A.x, b = -A.y, r = sqrtR(a * a + b * b); C v = (a.h > 0) ? C{-b, a + r} : C{r - a, -b}; v = (R(1) / sqrtR(nrm2(v))) * v;
    if ((conj(v) * (E.tau * C{-1, 0})).x.h < 0) v = R(-1) * v;
    if (verbose) { C om = T.g[1] * (conj(E.tau) * (s - E.w) - C{T.p[1], 0}); printf("  mu = %.6e: saddle at box coordinate %.5f %+.5f i, expanding eigenvalue/g^2 = %.3f\n", mu.h, om.x.h, om.y.h, ((r - R(1)) / (T.g[1] * T.g[1])).h); }
    C z = s + R(1e-16) * v; int cl = 9; long k; double near = 1e9;
    for (k = 0; k < 200000; k++) {
      double sp; rk(T, z, -1, nullptr, &sp); near = std::min(near, std::sqrt(nrm2(z - sroot).h));
      if (sp > 300) break;
      if (z.y.h < -30 || z.x.h < -30 || z.x.h > 130 || z.y.h > 80) break;
    }
    if (nrm2(z).h < 0.1) cl = 0; else if (z.y.h > 3) cl = z.x.h > T.L[2].h ? 1 : -1; else cl = z.x.h > T.p[2].h + 0.3 ? 1 : -1;
    if (verbose) printf("    its lower separatrix ends near z = %.4f %+.4f i (class %d, %ld steps, smallest distance to the root saddle %.2e)\n", z.x.h, z.y.h, cl, k, near);
    fflush(stdout); return cl;
  };
  R lo = -0.02, hi = 0.02; int cl = classify(lo, true), ch = classify(hi, true); (void)ch;
  R mid = 0; int c = 9, it;
  for (it = 0; it < 110; it++) { mid = (lo + hi) * R(0.5); c = classify(mid, false); if (c == 0) break; if (c == cl) lo = mid; else hi = mid; }
  char buf[80]; quadmath_snprintf(buf, sizeof buf, "%.30Qe", toq(mid));
  printf("after %d bisections: mu* = %s, class %d\n", it, buf, c); fflush(stdout);
  if (c != 0) return 0;
  classify(mid, true);
  R A0 = lo, A1 = mid, B0 = mid, B1 = hi;
  for (int i = 0; i < 14; i++) { R m = (A0 + A1) * R(0.5); if (classify(m, false) == 0) A1 = m; else A0 = m; m = (B0 + B1) * R(0.5); if (classify(m, false) == 0) B0 = m; else B1 = m; }
  double width = ((B0 + B1) * R(0.5) - (A0 + A1) * R(0.5)).h; printf("width of the window of mu: %.4e = exp(%.3f);  -2(T1+T2) = %.3f\n", width, std::log(width), -2 * (T0.l[1].h / T0.g[1].h + T0.l[2].h / T0.g[2].h)); fflush(stdout);
  Tree T = make(mid); C zz{1e-3, 0};
  for (int i = 0; i < 60; i++) { R U; C g1, a2; T.eval(zz, U, g1, a2); C d = inv(g1 + conj(zz)); zz = zz - d; if (nrm2(d).h < 1e-58) break; }
  printf("zero a at %.3e %+.3e i\n", zz.x.h, zz.y.h);
  // arrival times t(theta) at the box of the right child fork; by (7.1) the heights of arrival fill an interval of length
  // (about) int e^{-2 t(theta)} d theta, and the height of the separatrix changes with mu_v at the rate y'(0) of Proposition 3
  const int NT = 48; const Edge &E = T.e[1]; R target = T.p[1] - R(3) / T.g[1]; double I = 0;
  for (int k = 0; k < NT; k++) {
    double th = M_PI * (k + 0.5) / NT, rho0 = 1e-4, t = rho0 * rho0 / 2, tt = -1; C z = zz + R(rho0) * cis(R(th));
    for (long i = 0; i < 200000; i++) {
      C zp = z; double tp = t; t += rk(T, z, 1, nullptr, nullptr).h; C ze = conj(E.tau) * (z - E.w);
      if (ze.x > target && std::fabs(ze.y.h) < 1 && z.y.h > 5) { C zq = conj(E.tau) * (zp - E.w); double f = ((target - zq.x) / (ze.x - zq.x)).h; tt = tp + f * (t - tp); break; }
      if (z.y.h < -20 || z.x.h > 130) break;
    }
    if (tt < 0) { printf("theta/pi = %.4f: does not arrive\n", th / M_PI); continue; }
    I += std::exp(-2 * tt) * M_PI / NT; if (k % 6 == 0 || k == NT - 1) printf("theta/pi = %.4f  arrival time %.4f\n", th / M_PI, tt);
  }
  double r = std::pow(2., -0.1), xs = 1.4; for (int i = 0; i < 100; i++) { double K = 1 + std::exp(3 * xs) * (8 * std::cos(r * xs) - 2 * r * std::sin(r * xs)), Kp = std::exp(3 * xs) * ((24 - 2 * r * r) * std::cos(r * xs) - 14 * r * std::sin(r * xs)); xs -= K / Kp; }
  double Ex = std::exp(3 * xs) * std::cos(r * xs), slope = (1 + 8 * Ex) / (r * (1 + 2 * Ex));
  // the actual rate d(height)/d mu_v of the lower separatrix at the section, for the finite slope g_1
  auto height = [&](R mu) {
    Tree T = make(mu); const Edge &E = T.e[1]; C s = newton(T, E.w + E.tau * C{T.p[1] + R(1.45) / T.g[1], 0});
    R U; C G1, A; T.eval(s, U, G1, A); R a = A.x, b = -A.y, q = sqrtR(a * a + b * b); C v = (a.h > 0) ? C{-b, a + q} : C{q - a, -b}; v = (R(1) / sqrtR(nrm2(v))) * v;
    if ((conj(v) * (E.tau * C{-1, 0})).x.h < 0) v = R(-1) * v;
    C z = s + R(1e-13) * v, zp = z; for (int k = 0; k < 100000; k++) { zp = z; rk(T, z, -1, nullptr, nullptr); if ((conj(E.tau) * (z - E.w)).x < target) break; }
    z = zp; for (int k = 0; k < 40; k++) { R rem = (conj(E.tau) * (z - E.w)).x - target; if (std::fabs(rem.h) < 1e-28) break; R U1; C g1, a2; T.eval(z, U1, g1, a2); R dt = rem / (conj(E.tau) * conj(g1)).x; if (dt.h > 0) rk(T, z, -1, &dt, nullptr); else { R md = -dt; rk(T, z, 1, &md, nullptr); } }
    return T.g[1] * (conj(E.tau) * (z - E.w)).y; };
  R h1 = height(R(1e-4)), h0 = height(R(-1e-4)); double eff = std::fabs(((h1 - h0) / R(2e-4)).h);
  printf("int_0^pi e^{-2t} dtheta = %.4e; |y'(0)| = %.4f for g = infinity, %.4f for the actual slope g_1\n", I, slope, eff);
  printf("predicted width of the window %.4e (with the actual rate); measured/predicted = %.4f\n", I / eff, width / (I / eff));
  return 0;
}
