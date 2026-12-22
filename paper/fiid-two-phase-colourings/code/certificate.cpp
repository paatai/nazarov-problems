// Curated by Paata Ivanisvili
//
// Verification of the hypotheses (a) and (b) of the finite criterion (Lemma 5.2 of the paper).
//
//   compile:  g++ -O2 -ffp-contract=off -o certificate certificate.cpp
//   check:    certificate d q thresholds_file enclosures_file grid_file
//   search:   certificate d q thresholds_file enclosures_file -search new_grid_file
//
// thresholds_file:  J and the integers 1000*theta_1, ..., 1000*theta_J
// enclosures_file:  lower and upper bounds of the numbers of the first phase, written by phase1.py
// grid_file:        t_0=0 < t_1 < ... < t_K=1
//
// Arithmetic. Every claimed inequality is checked with intervals [lo,hi] of double precision numbers. Each operation is done
// in rounding to nearest, and then the bound is moved to the next double precision number in the outward direction. Numbers
// that are computed without error control (type "double" only) serve as candidates; nothing is assumed about them.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;
typedef vector<double> Vec;

[[noreturn]] static void fail(const char *s) { fprintf(stderr, "%s\n", s); exit(1); }

// ------------------------------------------------------------ intervals
static inline double up(double x) { return nextafter(x, INFINITY); }
static inline double down(double x) { return nextafter(x, -INFINITY); }
struct Iv {
  double lo, hi;
  Iv(double x = 0) : lo(x), hi(x) {}
  Iv(double a, double b) : lo(a), hi(b) {}
};
// If a sum of two double precision numbers is rounded to 0, then it is equal to 0.
static inline Iv operator+(Iv a, Iv b) {
  double l = down(a.lo + b.lo), h = a.hi + b.hi;
  if (a.lo >= 0 && b.lo >= 0 && l < 0) l = 0;
  return Iv(l, h == 0 ? 0 : up(h));
}
static inline Iv operator-(Iv a, Iv b) { return Iv(down(a.lo - b.hi), up(a.hi - b.lo)); }
// Products and quotients are only used for intervals of nonnegative numbers.
static inline Iv operator*(Iv a, Iv b) {
  if (a.lo < 0 || b.lo < 0) fail("negative factor");
  return Iv(max(0.0, down(a.lo * b.lo)), (a.hi == 0 || b.hi == 0) ? 0 : up(a.hi * b.hi));
}
static inline Iv operator/(Iv a, Iv b) {
  if (a.lo < 0 || b.lo <= 0) fail("bad division");
  return Iv(max(0.0, down(a.lo / b.hi)), a.hi == 0 ? 0 : up(a.hi / b.lo));
}
static inline Iv nonneg(Iv a) { return Iv(max(a.lo, 0.0), a.hi); }  // for numbers that are known to be nonnegative
static inline double nonneg(double a) { return a; }

// ------------------------------------------------------------ a + b*epsilon with epsilon^2 = 0 (directional derivatives)
template <class T> struct Dual {
  T a, b;
  Dual(double x = 0) : a(x), b(0.0) {}
  Dual(T x, T y) : a(x), b(y) {}
};
template <class T> Dual<T> operator+(Dual<T> x, Dual<T> y) { return Dual<T>(x.a + y.a, x.b + y.b); }
template <class T> Dual<T> operator*(Dual<T> x, Dual<T> y) { return Dual<T>(x.a * y.a, x.a * y.b + x.b * y.a); }
template <class S> struct Const { template <class T> static S make(const T &x) { return x; } };
template <class T> struct Const<Dual<T>> { static Dual<T> make(const T &x) { return Dual<T>(x, T(0.0)); } };

// ------------------------------------------------------------ data
static int d, q, J, N;             // N = 4J+1 types; index 4(n-1)+0,1,2,3 for r_n, b_n, c_n, s_n and index 4J for e
static double binom[24][24];
static vector<int> theta;          // thresholds in thousandths
static vector<char> absent;        // types of probability zero; they do not occur, and their components are not used
template <class T> struct Numbers {
  vector<vector<T>> pi, co, p;     // pi[n][i] = pi_n(i), co = 1-pi, p[n][i] = p_n(i)
  vector<T> al, ga, be, de, si, P; // alpha_n, gamma_n, beta_n, delta_n, sigma_n, P_n
  vector<T> phi, H1;               // phi_n, H_kappa(1)
};
static int thousandths(int c, int i) { return min(1000, max(0, c - 1000 * i)); }  // 1000*pi_n(i)
static void skip_header(FILE *f) {
  int c = fgetc(f);
  if (c == '#') { while (c != '\n' && c != EOF) c = fgetc(f); } else ungetc(c, f);
}
static double read_number(FILE *f) {
  char b[64];
  if (fscanf(f, "%63s", b) != 1) fail("file too short");
  return strtod(b, 0);
}
static void read_enclosures(const char *name, Numbers<Iv> &A) {
  FILE *f = fopen(name, "r");
  if (!f) fail("no file with enclosures");
  skip_header(f);
  auto next = [&]() {
    double l = read_number(f), h = read_number(f);
    if (!(0 <= l && l <= h)) fail("bad enclosure");
    return Iv(l, h);
  };
  A.pi.assign(J + 1, vector<Iv>(d + 1)); A.co = A.p = A.pi;
  A.al.assign(J + 1, Iv()); A.ga = A.be = A.de = A.si = A.al; A.P.assign(J + 1, Iv(1.0));
  A.p[0][d] = Iv(1.0);
  for (int n = 1; n <= J; n++) {
    for (int i = 0; i <= d; i++) {
      int z = thousandths(theta[n], i);
      A.pi[n][i] = Iv((double)z) / Iv(1000.0); A.co[n][i] = Iv((double)(1000 - z)) / Iv(1000.0);
    }
    A.al[n] = next(); A.ga[n] = next(); A.be[n] = next(); A.de[n] = next(); A.si[n] = next(); A.P[n] = next();
    for (int i = 1; i <= d; i++) A.p[n][i] = next();
  }
  fclose(f);
}
static void midpoints(const Numbers<Iv> &A, Numbers<double> &B) {
  auto m1 = [](const vector<Iv> &x) { Vec y; for (Iv z : x) y.push_back((z.lo + z.hi) / 2); return y; };
  auto m2 = [&](const vector<vector<Iv>> &x) { vector<Vec> y; for (auto &z : x) y.push_back(m1(z)); return y; };
  B.pi = m2(A.pi); B.co = m2(A.co); B.p = m2(A.p); B.al = m1(A.al); B.ga = m1(A.ga); B.be = m1(A.be);
  B.de = m1(A.de); B.si = m1(A.si); B.P = m1(A.P);
}

// ------------------------------------------------------------ the polynomials H_kappa
template <class S> static vector<S> powers(S x, int n) {
  vector<S> r(n + 1, S(1.0));
  for (int i = 1; i <= n; i++) r[i] = r[i - 1] * x;
  return r;
}
// (y+z)^m - y^m = z * sum_{i<m} (y+z)^i y^{m-1-i}; the first two arguments are the powers of y+z and of y
template <class S> static S difference(const vector<S> &yz, const vector<S> &y, S z, int m) {
  S r(0.0);
  for (int i = 0; i < m; i++) r = r + yz[i] * y[m - 1 - i];
  return z * r;
}
// H[kappa] = H_kappa(y). If "first" is true, then y=1 and all h_n are 1 (the numbers phi_n are not known yet).
template <class T, class S> static void polynomials(const Numbers<T> &A, const vector<S> &y, vector<S> &H, bool first) {
  auto K = [&](const T &x) { return Const<S>::make(x); };
  H.assign(N, S(0.0));
  vector<vector<S>> W(J + 1, vector<S>(d + 1, S(0.0))), B(J + 1, vector<S>(d + 1, S(0.0)));
  vector<S> e(J + 1), h(J + 1);
  W[0][d] = S(1.0);
  for (int n = 1; n <= J; n++) {
    int c = 4 * (n - 1);
    h[n] = first ? S(1.0) : K(nonneg(T(1.0) - A.phi[n])) + K(A.phi[n]) * y[c + 3];
    e[n] = K(A.de[n]) * y[c] + K(A.be[n]) * y[c + 1];
    vector<S> ps = powers(K(A.si[n]), d), pe = powers(e[n], d);
    for (int i = 1; i <= d; i++)
      if (thousandths(theta[n], i) < 1000)
        for (int k = 1; k <= i; k++)
          W[n][k] = W[n][k] + W[n - 1][i] * K(A.co[n][i] * T(binom[i - 1][k - 1])) * ps[k - 1] * pe[i - k];
  }
  vector<S> pl = powers(y[4 * J], d);
  for (int i = 0; i <= d; i++) B[J][i] = pl[i];
  for (int i = 1; i <= d; i++) H[4 * J] = H[4 * J] + W[J][i] * pl[i - 1];
  for (int n = J; n >= 1; n--) {
    int c = 4 * (n - 1);
    for (int i = 1; i <= d; i++) H[c + 3] = H[c + 3] + W[n][i] * B[n][i - 1];                     // s_n
    S f = K(A.si[n]) * h[n] + e[n], m = K(A.si[n]) * h[n] + K(A.de[n]) * y[c], z = K(A.al[n]) * y[c + 2], g = K(A.ga[n]);
    vector<S> pf = powers(f, d), pfg = powers(f + g, d), pm = powers(m, d), pmz = powers(m + z, d);
    vector<S> ps = powers(K(A.si[n]), d), pe = powers(e[n], d);
    for (int i = 0; i <= d; i++) {
      int th = thousandths(theta[n], i);
      S t(0.0);
      if (th < 1000) {
        S s = difference(pfg, pf, g, i);
        for (int k = 0; k <= i; k++) s = s + K(T(binom[i][k])) * ps[k] * pe[i - k] * B[n][k];
        t = t + K(A.co[n][i]) * s;
        if (i >= 1) H[c] = H[c] + W[n - 1][i] * K(A.co[n][i]) * difference(pfg, pf, g, i - 1);     // r_n
      }
      if (th > 0) {
        t = t + K(A.pi[n][i]) * difference(pmz, pm, z, i);
        if (i >= 1) {
          H[c + 1] = H[c + 1] + W[n - 1][i] * K(A.pi[n][i]) * difference(pmz, pm, z, i - 1);       // b_n
          H[c + 2] = H[c + 2] + W[n - 1][i] * K(A.pi[n][i]) * pmz[i - 1];                          // c_n
        }
      }
      B[n - 1][i] = t;
    }
  }
}
template <class T> static void normalize(Numbers<T> &A) {
  A.phi.assign(J + 1, T(0.0));
  vector<T> y(N, T(1.0));
  polynomials<T, T>(A, y, A.H1, true);
  for (int n = 1; n <= J; n++) A.phi[n] = A.H1[4 * (n - 1) + 3] / A.P[n];
}

// G = plus - minus, where plus is the sum over the even and minus the sum over the odd j; s stands for 1-t
template <class T, class S> static void evaluate(const Numbers<T> &A, const vector<S> &x, T s, vector<S> &plus, vector<S> &minus) {
  auto K = [&](const T &u) { return Const<S>::make(u); };
  plus.assign(N, S(0.0)); minus.assign(N, S(0.0));
  T r = s * s * s;
  for (int j = 2; j <= q; j++) {
    vector<S> y(N), H;
    T c1 = T((double)(q - j)) / T((double)q) * r, c2 = T((double)j) / T((double)q) * r;
    for (int i = 0; i < N; i++) y[i] = K(c1) + K(c2) * x[i];
    polynomials<T, S>(A, y, H, false);
    T c = T((j - 1) * binom[q][j]) * s;
    for (int i = 0; i < N; i++)
      if (!absent[i]) {
        S v = K(c / A.H1[i]) * H[i];
        if (j % 2 == 0) plus[i] = plus[i] + v; else minus[i] = minus[i] + v;
      }
  }
}

int main(int argc, char **argv) {
  if (argc < 6) fail("usage: certificate d q thresholds_file enclosures_file (grid_file | -search new_grid_file)");
  d = atoi(argv[1]); q = atoi(argv[2]);
  bool search = !strcmp(argv[5], "-search");
  FILE *f = fopen(argv[3], "r");
  if (!f) fail("no file with thresholds");
  skip_header(f);
  if (fscanf(f, "%d", &J) != 1) fail("thresholds");
  theta.assign(J + 1, 0);
  for (int n = 1; n <= J; n++) if (fscanf(f, "%d", &theta[n]) != 1) fail("thresholds");
  fclose(f);
  Vec grid(1, 0.0);
  if (!search) {
    f = fopen(argv[5], "r");
    if (!f) fail("no file with the grid");
    skip_header(f);
    grid.clear();
    double z;
    while (fscanf(f, "%lf", &z) == 1) grid.push_back(z);
    fclose(f);
    if (grid.size() < 2 || grid[0] != 0 || grid.back() != 1) fail("bad grid");
    for (size_t i = 1; i < grid.size(); i++) if (!(grid[i - 1] < grid[i])) fail("bad grid");
  }
  for (int i = 0; i < 24; i++) {
    binom[i][0] = 1;
    for (int j = 1; j <= i; j++) binom[i][j] = binom[i - 1][j - 1] + (j <= i - 1 ? binom[i - 1][j] : 0);
  }
  N = 4 * J + 1;
  Numbers<Iv> A; Numbers<double> A0;
  read_enclosures(argv[4], A); midpoints(A, A0); normalize(A); normalize(A0);
  absent.assign(N, 0);
  int missing = 0; double width = 0, smallest = 1;
  for (int i = 0; i < N; i++) {
    if (A.H1[i].hi == 0) { absent[i] = 1; missing++; continue; }
    if (!(A.H1[i].lo > 0)) fail("it is not decided whether a type has positive probability");
    width = max(width, (A.H1[i].hi - A.H1[i].lo) / A.H1[i].lo); smallest = min(smallest, A.H1[i].lo);
  }
  puts("Curated by Paata Ivanisvili");
  printf("d=%d q=%d J=%d: %d types, %d of them with probability zero; smallest other value H_kappa(1): %.2e, relative width at most %.1e\n",
         d, q, J, N, missing, smallest, width);

  // ---------- candidates, without error control
  typedef Dual<double> Dd; typedef Dual<Iv> Di;
  auto fixed_point = [&](Vec &x, double t) {        // iterates x -> G(x,t)
    Vec a, b;
    for (int it = 0; it < 6000; it++) {
      evaluate<double, double>(A0, x, 1 - t, a, b);
      double e = 0;
      for (int i = 0; i < N; i++) { double z = a[i] - b[i]; e = max(e, fabs(z - x[i])); x[i] = z; }
      if (e < 1e-13) break;
    }
  };
  auto weights = [&](const Vec &x, double t, Vec &v) {  // iterates v -> 1 + M(x,t)v
    for (int it = 0; it < 6000; it++) {
      vector<Dd> X(N), a, b;
      for (int i = 0; i < N; i++) X[i] = Dd(x[i], v[i]);
      evaluate<double, Dd>(A0, X, 1 - t, a, b);
      double e = 0;
      for (int i = 0; i < N; i++) { double z = 1 + a[i].b - b[i].b; e = max(e, fabs(z - v[i]) / z); v[i] = z; }
      if (e < 1e-4) break;
    }
  };

  // ---------- the check; in the k-th step x, v, top (= bar x_k) belong to t_k, and x1, v1, low (= underline x_{k+1}), hat (= bar x_{k+1}) to t_{k+1}
  const double EPS = 1e-7, ETA = 0.995;
  Vec x(N, 1.0), v(N, 1.0), top(N, 1.0);
  double t = 0, step = 1e-4, worst = 0, where = 0, vmax = 0;
  int k = 0; bool last = false;
  weights(x, 0, v);
  while (!last) {
    for (int i = 0; i < N; i++) if (!(v[i] > 0)) fail("weights must be positive");
    double t1 = search ? min(1.0, t + step) : grid[k + 1];
    last = (t1 >= 1);
    Vec x1 = x, v1 = v, low(N, 0.0), hat(N, 1.0);
    if (!last) {
      fixed_point(x1, t1); weights(x1, t1, v1);
      for (int i = 0; i < N; i++) { low[i] = max(0.0, x1[i] - EPS * v1[i]); hat[i] = min(1.0, x1[i] + EPS * v1[i]); }
    }
    bool ok = true;
    for (int i = 0; i < N; i++) if (!absent[i] && !(low[i] <= top[i] && low[i] <= hat[i])) ok = false;
    double eta = 0;
    if (ok) {  // (a): M(z,s)v <= ETA*v for low <= z <= top and t <= s <= t1
      vector<Di> X(N), a, b;
      for (int i = 0; i < N; i++) X[i] = absent[i] ? Di(Iv(0.0), Iv(0.0)) : Di(Iv(low[i], top[i]), Iv(v[i]));
      evaluate<Iv, Di>(A, X, Iv(last ? 0.0 : down(1 - t1), up(1 - t)), a, b);
      for (int i = 0; i < N; i++) if (!absent[i]) eta = max(eta, up(up(a[i].b.hi - b[i].b.lo) / v[i]));
      ok = (eta <= ETA);
    }
    if (ok && !last) {  // (b): G(low,t1) >= low and G(hat,t1) <= hat
      vector<Iv> Y(N), a, b;
      Iv s(down(1 - t1), up(1 - t1));
      for (int i = 0; i < N; i++) Y[i] = Iv(low[i]);
      evaluate<Iv, Iv>(A, Y, s, a, b);
      for (int i = 0; i < N; i++) if (!absent[i] && !(down(a[i].lo - b[i].hi) >= low[i])) ok = false;
      for (int i = 0; i < N; i++) Y[i] = Iv(hat[i]);
      evaluate<Iv, Iv>(A, Y, s, a, b);
      for (int i = 0; i < N; i++) if (!absent[i] && !(up(a[i].hi - b[i].lo) <= hat[i])) ok = false;
    }
    if (!ok) {
      if (!search || (step *= 0.6) < 1e-9) { printf("NOT VERIFIED at t=%.8f\n", t); return 1; }
      last = false;
      continue;
    }
    if (eta > worst) { worst = eta; where = t; }
    vmax = max(vmax, *max_element(v.begin(), v.end()));
    k++;
    if (k % 20 == 0 || last) {
      printf("  interval %3d: [%.6f,%.6f]  eta %.5f  largest component of v %.1f  component r_1 of the box [%.5f,%.5f]\n",
             k, t, t1, eta, *max_element(v.begin(), v.end()), low[0], top[0]);
      fflush(stdout);
    }
    if (search) grid.push_back(t1);
    t = t1; x = x1; v = v1; step *= 1.25;
    top = hat;
  }
  printf("VERIFIED: (a) and (b) hold for %d intervals that cover [0,1]; largest eta %.6f (at t=%.6f); largest component of the v_k: %.1f\n",
         k, worst, where, vmax);
  if (search) {
    f = fopen(argv[6], "w");
    fprintf(f, "# Curated by Paata Ivanisvili\n");
    for (double z : grid) fprintf(f, "%.17g\n", z);
    fclose(f);
  }
  return 0;
}
