// Curated by Paata Ivanisvili
// Proposition 6.1 of the paper: the inequalities (6.3) on the set { 0.577 <= rho <= M0, 0 <= x <= x_max(rho) }, x = |grad log rho|, for the multipliers in
// certificate.txt and the planar bounds in tables.txt (written by gen_tables.py from lower_table.txt and mu_table.txt).
// usage: verify_point certificate.txt tables.txt nodes.txt [first interval] [last interval]
//        verify_point certificate.txt tables.txt nodes.txt test rho x        prints the certified bounds at one point
#include "iv.h"
#include <cstring>
#include <string>
#include <vector>
using namespace std;

const int N = 64, NH = N / 2, NF = 2 * NH;    // nodes psi_j = j pi/N, 0<=j<N;   phi_i = i pi/(2N), 0<=i<=NF, on [0,pi/2]
I COS[2 * N + 1], SIN[2 * N + 1];             // cos, sin of k pi/N
I CF[4 * N], SF[4 * N];                       // cos, sin of k pi/(2N)
double errN = 0;                              // bound for ||(g-p_N)'||_{L^2(0,pi)} and |<g>-<p_N>|, Section 6, step 1

// ---------------------------------------------------------------- automatic differentiation: value, d_rho, d_x, d_psi, d_psi d_rho, d_psi d_x
struct J {
  I v, r, x, p, pr, px;
  J() {}
  J(const I &a) : v(a) {}
  J(double a) : v(a) {}
};
inline J operator+(const J &a, const J &b) { J c; c.v = a.v + b.v; c.r = a.r + b.r; c.x = a.x + b.x; c.p = a.p + b.p; c.pr = a.pr + b.pr; c.px = a.px + b.px; return c; }
inline J operator-(const J &a, const J &b) { J c; c.v = a.v - b.v; c.r = a.r - b.r; c.x = a.x - b.x; c.p = a.p - b.p; c.pr = a.pr - b.pr; c.px = a.px - b.px; return c; }
inline J operator-(const J &a) { return J(0.0) - a; }
inline J operator*(const J &a, const J &b) {
  J c;
  c.v = a.v * b.v;
  c.r = a.v * b.r + a.r * b.v;
  c.x = a.v * b.x + a.x * b.v;
  c.p = a.v * b.p + a.p * b.v;
  c.pr = a.v * b.pr + a.pr * b.v + a.p * b.r + a.r * b.p;
  c.px = a.v * b.px + a.px * b.v + a.p * b.x + a.x * b.p;
  return c;
}
inline J operator*(double t, const J &a) { J b; b.v = t * a.v; b.r = t * a.r; b.x = t * a.x; b.p = t * a.p; b.pr = t * a.pr; b.px = t * a.px; return b; }
inline J chain(const J &a, const I &f, const I &f1, const I &f2) {  // f(a) from f, f', f'' at a
  J c; c.v = f; c.r = f1 * a.r; c.x = f1 * a.x; c.p = f1 * a.p; c.pr = f1 * a.pr + f2 * (a.p * a.r); c.px = f1 * a.px + f2 * (a.p * a.x); return c;
}
inline J inv(const J &a) { I i = inv(a.v), i2 = i * i; return chain(a, i, -i2, 2.0 * (i2 * i)); }
inline J root(const J &a) { I s = sqrti(a.v), i = inv(s); return chain(a, s, 0.5 * i, (-0.25) * (i * i * i)); }
inline I root(const I &a) { return sqrti(a); }
inline J sq(const J &a) { J c = a * a; c.v = sqr(a.v); return c; }
inline I sq(const I &a) { return sqr(a); }

// ---------------------------------------------------------------- the multipliers: polynomials in T = rho-1
const int M1[2] = {1, 3}, M2[3] = {0, 1, 3};
double t0 = 0, c2 = 0;
vector<double> h1[2], h2[3][2], F, Dd, Dq, Phi[3], Th[3];           // h_m ; h_{mj} ; F ; nu_d ; nu_q ; Phi_j ; Theta_j
vector<I> U0, W0;                                                   // u_0(T), w_0(T)
vector<double> der(const vector<double> &a) {                       // exact: the coefficients are multiples of 2^-22 of absolute value below 4
  vector<double> b;
  for (size_t k = 1; k < a.size(); k++) b.push_back(k * a[k]);
  if (b.empty()) b.push_back(0);
  return b;
}
vector<I> der(const vector<I> &a) { vector<I> b; for (size_t k = 1; k < a.size(); k++) b.push_back((double)k * a[k]); return b; }
template <class S, class A> S poly(const vector<A> &a, const S &T) { S s = S(I(a.back())); for (int k = (int)a.size() - 2; k >= 0; k--) s = s * T + S(I(a[k])); return s; }
void make_u0_w0() {                                                 // w_0 = (rho T - 2FT - nu_d T^2)/2 ,  u_0 = w_0 + 2FT - nu_q T^2/2
  size_t d = max(max(F.size() + 1, max(Dd.size(), Dq.size()) + 2), (size_t)3);
  W0.assign(d, I(0.0)); U0.assign(d, I(0.0));
  W0[1] += I(.5); W0[2] += I(.5);
  for (size_t k = 0; k < F.size(); k++) W0[k + 1] -= I(F[k]);
  for (size_t k = 0; k < Dd.size(); k++) W0[k + 2] -= I(.5 * Dd[k]);
  for (size_t k = 0; k < d; k++) U0[k] = W0[k];
  for (size_t k = 0; k < F.size(); k++) U0[k + 1] += I(2 * F[k]);
  for (size_t k = 0; k < Dq.size(); k++) U0[k + 2] -= I(.5 * Dq[k]);
}
void readcert(const char *fn) {                                     // lines "name integer": the coefficient is integer/2^22
  FILE *f = fopen(fn, "r");
  if (!f) { fprintf(stderr, "no certificate\n"); exit(1); }
  for (auto *a : {&h1[0], &h1[1], &F, &Dd, &Dq, &Phi[0], &Phi[1], &Phi[2], &Th[0], &Th[1], &Th[2]}) a->assign(1, 0.);
  for (auto &a : h2) for (auto &b : a) b.assign(1, 0.);
  char line[256], nm[64];
  long n;
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '#' || sscanf(line, "%63s %ld", nm, &n) != 2) continue;
    if (labs(n) >= (1L << 24)) { fprintf(stderr, "coefficient too large\n"); exit(1); }
    double v = n / 4194304.0;                                       // exact
    int a, b, k;
    auto put = [&](vector<double> &p) { if ((int)p.size() <= k) p.resize(k + 1, 0.); p[k] = v; };
    if (!strcmp(nm, "c2")) c2 = v;
    else if (!strcmp(nm, "t0")) t0 = v;
    else if (sscanf(nm, "h1_%d", &k) == 1 && nm[2] == '_') put(h1[0]);
    else if (sscanf(nm, "h3_%d", &k) == 1 && nm[2] == '_') put(h1[1]);
    else if (nm[0] == 'h' && sscanf(nm, "h%1d%1d_%d", &a, &b, &k) == 3 && (a == 0 || a == 1 || a == 3) && (b == 1 || b == 2)) put(h2[a == 3 ? 2 : a][b - 1]);
    else if (sscanf(nm, "F_%d", &k) == 1) put(F);
    else if (sscanf(nm, "nud_%d", &k) == 1) put(Dd);
    else if (sscanf(nm, "nuq_%d", &k) == 1) put(Dq);
    else if (sscanf(nm, "phi%d_%d", &a, &k) == 2 && a >= 1 && a <= 3) put(Phi[a - 1]);
    else if (sscanf(nm, "th%d_%d", &a, &k) == 2 && a >= 1 && a <= 3) put(Th[a - 1]);
    else { fprintf(stderr, "unknown name %s\n", nm); exit(1); }
  }
  fclose(f);
}

// ---------------------------------------------------------------- the functions g_0, g_11, g_12, g_22, g_d of (4.5)
template <class S> void kernels(const S &rho, const S &x, const S &C, const S &Sn, S g[5]) {
  S T = rho - S(1.0), X = sq(x), C2 = sq(C), S2 = sq(Sn), SC = Sn * C, a2 = X * C2, one(1.0);
  S s2 = one + a2, s = root(s2), i = inv(s), i2 = inv(s2), i3 = i * i2, i1s = inv(one + s);                 // i = 1/s, i3 = 1/s^3, i1s = 1/(1+s)
  S k1 = C2 * i * i1s, k3 = C2 * (one + s + s2) * i3 * i1s;                                                // kappa_1, kappa_3
  S g0 = -(rho * (S2 * (S(2.0) + 3.0 * a2) * i + 2.0 * C2)) + c2 * (rho * C2 * i1s);
  S al = rho * (k3 - S2 * i3), be = (-2.0) * (rho * SC * (i + i3)), ga(0.0), gd = -(rho * k3);
  for (int q = 0; q < 2; q++) {                                                                            // h_1, h_3
    int m = M1[q];
    S h = poly<S>(h1[q], T), hy = rho * poly<S>(der(h1[q]), T);                                            // hy = h' = d/dy
    const S &km = m == 1 ? k1 : k3, &im = m == 1 ? i : i3;
    g0 = g0 - hy * (a2 * km) - h * (s2 * km + (double)m * (C2 * im));
    al = al + h * (km + (double)m * (C2 * im * i2));
  }
  for (int q = 0; q < 3; q++) for (int j = 1; j <= 2; j++) {                                               // h_{mj}
    int m = M2[q];
    S h = poly<S>(h2[q][j - 1], T), hy = rho * poly<S>(der(h2[q][j - 1]), T);
    S B = j == 1 ? S2 : X * sq(S2), E = j == 1 ? one : X * S2;                                             // X^(j-1) S^(2j), X^(j-1) S^(2j-2)
    S im = m == 0 ? one : m == 1 ? i : i3, s2m = m == 0 ? s2 : m == 1 ? s : i;                             // s^-m, s^(2-m)
    g0 = g0 + B * (hy * (a2 * im) + h * (s2m + (double)(2 * j - m) * (a2 * im)));
    S dd = m == 0 ? one : im * (one - (double)m * (a2 * i2));                                              // s^-m - m a^2 s^(-m-2)
    al = al - h * (B * dd);
    be = be + (2.0 * j) * (h * (SC * (E * im)));
  }
  S F1 = rho * poly<S>(der(F), T), F2 = rho * (poly<S>(der(F), T) + rho * poly<S>(der(der(F)), T));        // F', F''
  g0 = g0 + (F2 + 3.0 * F1) * (X * (S2 * C2)) - F1 * C2;
  be = be + 4.0 * (F1 * SC);
  ga = F1 * C2;
  g[0] = g0;
  g[1] = al * C2 - be * SC + ga * S2;
  g[2] = al * SC + 0.5 * (be * (C2 - S2)) - ga * SC;
  g[3] = al * S2 + be * SC + ga * C2;
  g[4] = gd;
}
// ---------------------------------------------------------------- the functions l_0, l_11, l_22, l_d of (4.6)
template <class S> void locals(const S &rho, const S &x, S l[4]) {
  S T = rho - S(1.0), X = sq(x), one(1.0), oX = one + X, r = root(oX), io = inv(oX), ir = inv(r), f = poly<S>(F, T);
  S P[3] = {X * io, sq(X * io), X * ir * inv(one + r)};                                                    // P_1, P_2, P_3
  S PX[3] = {sq(io), 2.0 * (X * (io * sq(io))), 0.5 * (ir * io)};                                          // their derivatives in X
  S Po[3] = {io, X * sq(io), ir * inv(one + r)};                                                           // P_j/X
  S u = poly<S>(U0, T), uy = rho * poly<S>(der(U0), T), w = poly<S>(W0, T), wy = rho * poly<S>(der(W0), T);
  S a = uy + u, b(0.0), cX(0.0);                                                                           // Phi_y+Phi, (Phi-u_0)/X, Phi_X
  S th = 2.0 * w + wy, tb(0.0), tX(0.0);                                                                   // 2 Theta+Theta_y, (Theta-w_0)/X, Theta_X
  for (int j = 0; j < 3; j++) {
    S h = poly<S>(Phi[j], T), hy = rho * poly<S>(der(Phi[j]), T);
    a = a + (h + hy) * P[j]; b = b + h * Po[j]; cX = cX + h * PX[j];
    h = poly<S>(Th[j], T); hy = rho * poly<S>(der(Th[j]), T);
    th = th + (2.0 * h + hy) * P[j]; tb = tb + h * Po[j]; tX = tX + h * PX[j];
  }
  l[0] = a + 2.0 * (oX * cX) + 2.0 * b - f * (2.0 * rho - one);
  l[1] = -(2.0 * cX) - b + tb;
  l[2] = (2.0 * T + rho) * f + th + 2.0 * (oX * tX) - b + tb;
  l[3] = (-2.0) * (tb + tX);
}

// ---------------------------------------------------------------- the planar bounds: delta = A^+ - l on an interval of rho
struct Bin { double r0, r1, c, ell, s, mu, xm; vector<double> LD; };                                       // LD[k] <= log D(mu, k da)
vector<Bin> bins;
double da;
void readtab(const char *fn) {
  FILE *f = fopen(fn, "r");
  int nb, nk;
  if (!f || fscanf(f, "%d %d %lf", &nb, &nk, &da) != 3) { fprintf(stderr, "no tables\n"); exit(1); }
  bins.resize(nb);
  for (auto &b : bins) {
    if (fscanf(f, "%lf %lf %lf %lf %lf %lf %lf", &b.r0, &b.r1, &b.c, &b.ell, &b.s, &b.mu, &b.xm) != 7) exit(1);
    b.LD.resize(nk);
    for (auto &v : b.LD) if (fscanf(f, "%lf", &v) != 1) exit(1);
  }
  fclose(f);
}
// upper bound of delta = mu pi - 2 rho log D(mu,a) - l - k (rho-c) for r0<=rho<=r1, a>=amin (D increases with a)
double delta(const Bin &b, double r0, double r1, double amin) {
  int k = (int)floor(amin / da * (1 - 1e-12));
  k = min(max(k, 0), (int)b.LD.size() - 1);
  double best = 0;
  for (double q : {r0, r1}) best = max(best, (b.mu * PI - 2.0 * (I(q) * I(b.LD[k])) - I(b.ell) - I(b.s) * (I(q) - I(b.c))).hi());
  return best;
}

// ---------------------------------------------------------------- one rectangle
const int NW = 33;                                                                                         // directions omega_o = o pi/64, 0<=o<=32
I CW2[NW], SW2[NW], S2W[NW];                                                                               // cos^2, sin^2, sin(2 omega_o)
double gridloss;                                                                                           // >= 1-cos(pi/64)
struct Res { double l0, q, d; };                                                                           // lower bounds for the left sides of (6.3)
Res rectangle(const Bin &b, double r0, double r1, double x0, double x1) {
  double rc = .5 * (r0 + r1), xc = .5 * (x0 + x1), hr = max(r1 - rc, rc - r0), hx = max(x1 - xc, xc - x0);
  I Rc(rc), Xc(xc), HR = pmi(hr), HX = pmi(hx);
  // step 1: the functions g at the centre, at the nodes psi_j (g_12 is odd under psi -> pi-psi, the others are even)
  static I g[5][N], P[5][NF + 1];
  I gg[5], mean[5];
  double P2[5];
  for (int j = 0; j <= NH; j++) {
    kernels<I>(Rc, Xc, COS[j], SIN[j], gg);
    for (int k = 0; k < 5; k++) { g[k][j] = gg[k]; if (j > 0 && j < NH) g[k][N - j] = k == 2 ? -gg[k] : gg[k]; }
  }
  // discrete Fourier coefficients co[m] of |D| p_N ; P = |D| p_N at the nodes phi_i ; P2 >= sup |P''|
  for (int k = 0; k < 5; k++) {
    I co[NH], s0(0.0), m2(0.0);
    for (int j = 0; j < N; j++) s0 += g[k][j];
    mean[k] = (1.0 / N) * s0;
    for (int m = 1; m < NH; m++) {
      I s(0.0);
      if (k != 2) {
        s = g[k][0] + (m % 2 ? -g[k][NH] : g[k][NH]);
        for (int j = 1; j < NH; j++) s += 2.0 * (g[k][j] * COS[(2 * m * j) % (2 * N)]);
      } else
        for (int j = 1; j < NH; j++) s += 2.0 * (g[k][j] * SIN[(2 * m * j) % (2 * N)]);
      co[m] = (4.0 * m / N) * s;
      m2 += (4.0 * m * m) * I(0.0, mag(co[m]));
    }
    P2[k] = m2.hi();
    for (int i = 0; i <= NF; i++) {
      I s(0.0);
      for (int m = 1; m < NH; m++) s += co[m] * (k != 2 ? CF[(2 * m * i) % (4 * N)] : SF[(2 * m * i) % (4 * N)]);
      P[k][i] = s;
    }
  }
  // step 3: derivatives of g on the rectangle times [psi_j,psi_{j+1}] ; E >= || d_psi (g-p_N) ||_2 on (0,pi) for all points of the rectangle
  J R, XX;
  R.v = I(r0, r1); R.r = I(1.0); XX.v = I(x0, x1); XX.x = I(1.0);
  I T = R.v - I(1.0), dm_r[5], dm_x[5], E[5], w = (1.0 / N) * PI;
  for (int j = 0; j < NH; j++) {
    J C, S, G[5];
    C.v = hull(COS[j], COS[j + 1]); S.v = hull(SIN[j], SIN[j + 1]); C.p = -S.v; S.p = C.v;
    kernels<J>(R, XX, C, S, G);
    for (int k = 0; k < 5; k++) {
      if (k != 2) { dm_r[k] += G[k].r; dm_x[k] += G[k].x; }
      E[k] += sqr(I(hr) * I(mag(G[k].pr)) + I(hx) * I(mag(G[k].px)));
    }
  }
  for (int k = 0; k < 5; k++) { dm_r[k] = (1.0 / NH) * dm_r[k]; dm_x[k] = (1.0 / NH) * dm_x[k]; E[k] = sqrti(2.0 * (w * E[k])) + I(0.0, errN); }
  // step 2: upper bounds of delta on [phi_i,phi_{i+1}] and of ||delta||_2 on (0,pi) ; everything is symmetric about pi/2
  I wf = 0.5 * w, n2(0.0), i2pi = inv(2.0 * PI), w12 = inv(I(12.0)) * sqr(wf);
  double dl[NF];
  for (int i = 0; i < NF; i++) {
    dl[i] = delta(b, r0, r1, max((I(x0) * I(max(CF[i + 1].lo(), 0.0))).lo(), 0.0));
    n2 += sqr(I(dl[i]));
  }
  I nd = sqrti(2.0 * (wf * n2));
  // upper bound of (1/2pi) int_0^pi (|D|g)^- delta ; Pv, Pm: values of |D|p_N at phi_i and at pi-phi_i
  auto neg = [&](const I *Pv, const I *Pm, double p2, const I &Ek) -> double {
    I s(0.0);
    for (int i = 0; i < NF; i++) {
      I a = I(max(0.0, Pv[i].n)) + I(max(0.0, Pv[i + 1].n)) + I(max(0.0, Pm[i].n)) + I(max(0.0, Pm[i + 1].n));
      s += I(dl[i]) * (0.5 * a + 2.0 * (w12 * I(p2)));
    }
    return (i2pi * (wf * s + Ek * nd)).hi();
  };
  // local parts l + T <g>, mean value form
  I lc[4], ml[4], merr = pmi(errN), Tc = Rc - I(1.0);
  J L[4];
  const int kk[4] = {0, 1, 3, 4};
  locals<I>(Rc, Xc, lc); locals<J>(R, XX, L);
  for (int q = 0; q < 4; q++) {
    int k = kk[q];
    I mc = mean[k] + merr;
    I dr = L[q].r + mc + dm_r[k] * HR + dm_x[k] * HX + T * dm_r[k], dx = L[q].x + T * dm_x[k];
    ml[q] = lc[q] + Tc * mc + dr * HR + dx * HX;
  }
  // the terms nu_* T^2/X (step 5: for x0=0 the numbers nu_* must be >= 0)
  double T2 = T.lo() <= 0 && T.hi() >= 0 ? 0.0 : sqr(T).lo();
  I X1 = sqr(I(x1)), iX = X1.hi() > 0 ? I(T2) / X1 : I(0.0);
  I d_d = poly<I>(Dd, T), d_q = poly<I>(Dq, T), d_0 = I(c2) - d_d - d_q;
  auto quot = [&](const I &d) -> double {
    if (d.lo() >= 0) return (I(d.lo()) * iX).lo();
    return x0 > 0 ? (d.lo() * (sqr(I(mag(T))) / sqr(I(x0)))).lo() : -INFINITY;
  };
  Res r;
  r.l0 = (I(quot(d_0)) + ml[0] - I(neg(P[0], P[0], P2[0], E[0]))).lo();
  r.d = (I(quot(d_d)) + ml[3] - I(neg(P[4], P[4], P2[4], E[4]))).lo();
  // step 4: the quadratic form L_1 in the directions omega_o ; between them it loses at most |b| gridloss
  double qmin = INFINITY;
  I Pv[NF + 1], Pm[NF + 1];
  for (int o = 0; o < NW; o++) {
    for (int i = 0; i <= NF; i++) { I e = CW2[o] * P[1][i] + SW2[o] * P[3][i], d = S2W[o] * P[2][i]; Pv[i] = e + d; Pm[i] = e - d; }
    double p2 = (CW2[o] * I(P2[1]) + SW2[o] * I(P2[3]) + S2W[o] * I(P2[2])).hi();
    I Ek = CW2[o] * E[1] + SW2[o] * E[3] + S2W[o] * E[2];
    qmin = min(qmin, (CW2[o] * ml[1] + SW2[o] * ml[2] - I(neg(Pv, Pm, p2, Ek))).lo());
  }
  // |b| <= |L_11-L_22|/2 + |L_12| for every admissible A
  I s(0.0);
  for (int i = 0; i < NF; i++) {
    double a = 0;
    for (int e = 0; e < 2; e++) a = max(a, (I(mag(0.5 * (P[1][i + e] - P[3][i + e]))) + I(mag(P[2][i + e]))).hi());
    s += I(dl[i]) * (I(a) + w12 * (1.5 * (I(P2[1]) + I(P2[3]) + 2.0 * I(P2[2]))));
  }
  double bmax = (0.5 * I(mag(ml[1] - ml[2])) + i2pi * (2.0 * (wf * s) + (E[1] + E[2] + E[3]) * nd)).hi();
  double qd = quot(d_q);
  r.q = (I(qmin) - I(bmax) * I(gridloss) + 0.5 * I(qd)).lo();
  return r;
}

long nrect = 0, nfail = 0;
int maxdepth = 0;
double min0 = 1e9, minq = 1e9, mind = 1e9;
bool rec(const Bin &b, double r0, double r1, double x0, double x1, int depth) {
  Res r = rectangle(b, r0, r1, x0, x1);
  nrect++;
  maxdepth = max(maxdepth, depth);
  if (r.l0 > t0 && r.q > 0 && r.d > 0) { min0 = min(min0, r.l0); minq = min(minq, r.q); mind = min(mind, r.d); return true; }
  if (depth >= 9) {
    if (nfail++ < 20) printf("NOT PROVED: rho [%.6f,%.6f] x [%.6f,%.6f]  %.5f %.5f %.5f\n", r0, r1, x0, x1, r.l0, r.q, r.d);
    return false;
  }
  double rm = .5 * (r0 + r1), xm = .5 * (x0 + x1);
  if ((r1 - r0) * 1.6 > x1 - x0) { bool ok = rec(b, r0, rm, x0, x1, depth + 1); return rec(b, rm, r1, x0, x1, depth + 1) && ok; }
  bool ok = rec(b, r0, r1, x0, xm, depth + 1);
  return rec(b, r0, r1, xm, x1, depth + 1) && ok;
}

int main(int ac, char **av) {
  if (ac < 4) return 1;
  readcert(av[1]);
  readtab(av[2]);
  FILE *f = fopen(av[3], "r");
  if (!f) return 1;
  double a, b, c, d;
  for (int k = 0; k <= 2 * N; k++) { if (fscanf(f, "%lf %lf %lf %lf", &a, &b, &c, &d) != 4) return 1; COS[k] = I(a, b); SIN[k] = I(c, d); }
  for (int k = 0; k < 4 * N; k++) { if (fscanf(f, "%lf %lf %lf %lf", &a, &b, &c, &d) != 4) return 1; CF[k] = I(a, b); SF[k] = I(c, d); }
  if (fscanf(f, "%lf", &errN) != 1) return 1;
  fclose(f);
  fesetround(FE_UPWARD);
  make_u0_w0();
  gridloss = (I(1.0) - COS[1]).hi();                                                                       // COS[1] = cos(pi/64)
  for (int o = 0; o < NW; o++) { I co = o == NW - 1 ? I(0.0) : COS[o], si = SIN[o]; CW2[o] = sqr(co); SW2[o] = sqr(si); S2W[o] = 2.0 * (si * co); }
  if (ac > 6 && !strcmp(av[4], "test")) {
    fesetround(FE_TONEAREST);
    double r = atof(av[5]), x = atof(av[6]);
    fesetround(FE_UPWARD);
    for (auto &q : bins) if (q.r0 <= r && r <= q.r1) { Res s = rectangle(q, r, r, x, x); printf("%.6f %.6f %.6f\n", s.l0, s.q, s.d); break; }
    return 0;
  }
  int i0 = ac > 4 ? atoi(av[4]) : 0, i1 = ac > 5 ? atoi(av[5]) : (int)bins.size() - 1;
  bool all = true;
  for (int i = i0; i <= i1; i++) {
    const Bin &q = bins[i];
    int nx = max(1, (int)ceil(q.xm / .04));
    bool ok = true;
    long n0 = nrect;
    for (int k = 0; k < nx; k++) ok = rec(q, q.r0, q.r1, q.xm * k / nx, k == nx - 1 ? q.xm : q.xm * (k + 1) / nx, 0) && ok;
    all = all && ok;
    if (!ok || i % 10 == 0 || i == i1) printf("interval %d rho [%.5f,%.5f] x_max %.4f %s, rectangles %ld\n", i, q.r0, q.r1, q.xm, ok ? "ok" : "NOT VERIFIED", nrect - n0), fflush(stdout);
  }
  printf("%s: intervals %d-%d of 0-%d, rectangles %ld, depth %d, failures %ld; smallest bounds: L_0/X %.5f  L_1/X %.5f  L_2/X %.5f\n", all ? "VERIFIED" : "NOT VERIFIED", i0, i1,
         (int)bins.size() - 1, nrect, maxdepth, nfail, min0, minq, mind);
  return all ? 0 : 1;
}
