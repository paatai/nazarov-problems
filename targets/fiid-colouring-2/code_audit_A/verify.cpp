// Curated by Paata Ivanisvili
// Audit A, program 2: rigorous verification of condition (C) of Theorem 2, written from the text (formulas (3.1)-(3.4), (4.1)).
// All quantities are sums and products of nonnegative numbers.  They are evaluated twice: with the rounding mode "up" and upper bounds of all data,
// and with the rounding mode "down" and lower bounds of all data.  The scheme does not use Lemma 8:
//   * upper bound of the largest solution x(t): start from an upper bound at an earlier time and iterate x -> min(x, G^up(x,t)); every iterate is >= x(t),
//     because G is nondecreasing in x and nonincreasing in t;
//   * lower bound: a vector z with G^low(z,t) >= z satisfies z <= x(t);
//   * for s in [t_k,t_{k+1}] the vector x(s) lies in the box [z_{k+1}, xbar_k]; T(v) is an upper bound of M(x,s)v for all x in the box and all these s;
//     v is computed as an approximate solution of v = 1+T(v), and T(v)_kappa < v_kappa is verified for all classes.
// The last interval is [t_{K-1},1] with lower bound 0.  Grid points are dyadic with at most 40 binary digits, so 1-t is exact.
// Compile: g++ -O2 -frounding-math -fno-fast-math -ffp-contract=off -msse2 -mfpmath=sse -o verify verify.cpp ;  usage: verify parameterfile [hmax target]
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; typedef vector<double> V;
const int JM = 100, DM = 10; int d, q, J, NC; double bin[DM+2][DM+2];
struct Par { double al[JM+1], be[JM+1], ga[JM+1], de[JM+1], si[JM+1], phi[JM+1], psi[JM+1], P0[JM+1], P1[JM+1], pi[JM+1][DM+1], co[JM+1][DM+1]; } R[2];   // R[0] lower, R[1] upper bounds
bool fb[JM+1]; int ia[JM+1], ib[JM+1], ic[JM+1], id_[JM+1], iL; V Hone[2];
struct D2 { double v, e; };                                  // value and derivative in one direction, both >= 0
static inline D2 operator+(D2 a, D2 b) { return {a.v+b.v, a.e+b.e}; }
static inline D2 operator*(D2 a, D2 b) { return {a.v*b.v, a.v*b.e+a.e*b.v}; }
static inline D2 operator*(double c, D2 a) { return {c*a.v, c*a.e}; }
// (a+c)^m - a^m = c * sum_{l<m} (a+c)^l a^{m-1-l}; pa, pb = powers of a and of b (an enclosure of a+c)
static inline D2 diffpow(const D2* pa, const D2* pb, D2 c, int m) { D2 s = {0, 0}; for (int l = 0; l < m; l++) s = s+pb[l]*pa[m-1-l]; return c*s; }
static void powers(D2 a, D2* p, int m) { p[0] = {1, 0}; for (int i = 1; i <= m; i++) p[i] = p[i-1]*a; }
// H_kappa(y) and its derivative in the direction w; mode 0: lower bounds (rounding down), 1: upper bounds (rounding up)
__attribute__((noinline)) void evalH(int mode, const V& y, const V& w, vector<D2>& H) {
  fesetround(mode ? FE_UPWARD : FE_DOWNWARD); const Par& r = R[mode]; static D2 W[JM+1][DM+1], B[JM+1][DM+1]; D2 e[JM+1], S[JM+1], M[JM+1], Zc[JM+1];
  auto Y = [&](int k) { return D2{y[k], w[k]}; };
  for (int n = 1; n <= J; n++) {
    D2 ya = Y(ia[n]), yb = fb[n] ? Y(ib[n]) : D2{0, 0}; D2 h = D2{r.psi[n], 0}+r.phi[n]*Y(id_[n]);
    e[n] = r.de[n]*ya+r.be[n]*yb; S[n] = r.si[n]*h+e[n]; M[n] = r.si[n]*h+r.de[n]*ya; Zc[n] = r.al[n]*Y(ic[n]); }
  for (int i = 0; i <= d; i++) W[0][i] = {i == d ? 1.0 : 0.0, 0};
  D2 pe[DM+1], ps[DM+1], pt[DM+1], pm[DM+1], pz[DM+1], pl[DM+1]; double sg[DM+1];
  for (int n = 1; n <= J; n++) { powers(e[n], pe, d); sg[0] = 1; for (int k = 1; k <= d; k++) sg[k] = sg[k-1]*r.si[n];
    W[n][0] = {0, 0}; for (int k = 1; k <= d; k++) { D2 s = {0, 0}; for (int i = k; i <= d; i++) s = s+(bin[i-1][k-1]*sg[k-1]*r.co[n][i])*(W[n-1][i]*pe[i-k]); W[n][k] = s; } }
  powers(Y(iL), pl, d); for (int i = 0; i <= d; i++) B[J][i] = pl[i];
  D2 s0 = {0, 0}; for (int i = 1; i <= d; i++) s0 = s0+W[J][i]*pl[i-1]; H[iL] = s0;
  for (int n = J; n >= 1; n--) { D2 g = {r.ga[n], 0};
    powers(S[n], ps, d); powers(S[n]+g, pt, d); powers(M[n], pm, d); powers(M[n]+Zc[n], pz, d); powers(e[n], pe, d); sg[0] = 1; for (int k = 1; k <= d; k++) sg[k] = sg[k-1]*r.si[n];
    D2 ha = {0, 0}, hb = {0, 0}, hc = {0, 0}, hd = {0, 0};
    for (int i = 1; i <= d; i++) { ha = ha+r.co[n][i]*(W[n-1][i]*diffpow(ps, pt, g, i-1)); hb = hb+r.pi[n][i]*(W[n-1][i]*diffpow(pm, pz, Zc[n], i-1)); hc = hc+r.pi[n][i]*(W[n-1][i]*pz[i-1]); hd = hd+W[n][i]*B[n][i-1]; }
    H[ia[n]] = ha; if (fb[n]) H[ib[n]] = hb; H[ic[n]] = hc; H[id_[n]] = hd;
    // pi_n(0) = 1, since c_n >= 1
    for (int i = 0; i <= d; i++) { D2 s = {0, 0}; for (int k = 0; k <= i; k++) s = s+(bin[i][k]*sg[k])*(pe[i-k]*B[n][k]);
      double pr = i ? r.pi[n][i] : 1.0, cr = i ? r.co[n][i] : 0.0; B[n-1][i] = pr*diffpow(pm, pz, Zc[n], i)+cr*(diffpow(ps, pt, g, i)+s); } } }
double cj[5];                // (j-1) binom(q,j)
struct Th { double om, th; };                                 // 1-t and (1-t)^3, rounded in the current mode
__attribute__((noinline)) Th theta(int mode, double t) { fesetround(mode ? FE_UPWARD : FE_DOWNWARD); volatile double o = 1-t; double a = o*o; return {o, a*o}; }
__attribute__((noinline)) void argy(int mode, double th, int j, const V& x, const V& v, V& y, V& w) { fesetround(mode ? FE_UPWARD : FE_DOWNWARD); double u = (double)(q-j)/q, c = (double)j/q;
  for (int k = 0; k < NC; k++) { y[k] = th*(u+c*x[k]); w[k] = th*c*v[k]; } }
// bound of G(x,t) from above (up = 1) or from below (up = 0) for a vector x of doubles, t dyadic
void Gb(int up, const V& x, double t, V& out) { static V y(NC), w(NC), z0(NC, 0.0); static vector<D2> H(NC); V pos(NC, 0.0), neg(NC, 0.0);
  for (int j = 2; j <= q; j++) { int mode = (j%2 == 0) ? up : 1-up; Th T = theta(mode, t); argy(mode, T.th, j, x, z0, y, w); evalH(mode, y, w, H);
    fesetround(mode ? FE_UPWARD : FE_DOWNWARD); V& A = (j%2 == 0) ? pos : neg; for (int k = 0; k < NC; k++) A[k] = A[k]+cj[j]*T.om*(H[k].v/Hone[1-mode][k]); }
  fesetround(up ? FE_UPWARD : FE_DOWNWARD); for (int k = 0; k < NC; k++) { volatile double n = neg[k]; out[k] = pos[k]-n; } }
// upper bound of M(x,s) v for lo <= x <= hi, ta <= s <= tb
void Tb(const V& lo, const V& hi, double ta, double tb, const V& v, V& out) { static V y(NC), w(NC); static vector<D2> H(NC); V pos(NC, 0.0), neg(NC, 0.0);
  for (int j = 2; j <= q; j++) { int mode = (j%2 == 0) ? 1 : 0; Th T = theta(mode, mode ? ta : tb); argy(mode, T.th, j, mode ? hi : lo, v, y, w); evalH(mode, y, w, H);
    fesetround(mode ? FE_UPWARD : FE_DOWNWARD); V& A = mode ? pos : neg; for (int k = 0; k < NC; k++) A[k] = A[k]+cj[j]*T.om*(H[k].e/Hone[1-mode][k]); }
  fesetround(FE_UPWARD); for (int k = 0; k < NC; k++) { volatile double n = neg[k]; out[k] = pos[k]-n; } }
int main(int argc, char** argv) {
  FILE* f = fopen(argv[1], "r"); bool test = argc > 3 && string(argv[2]) == "test"; double hmax = argc > 2 && !test ? atof(argv[2]) : 1.0/64, target = argc > 3 && !test ? atof(argv[3]) : 0.99; if (!f || fscanf(f, "%d %d %d", &d, &q, &J) != 3 || J != JM || d > DM || q > 4) return 1;
  for (int n = 1; n <= J; n++) { int fl; if (fscanf(f, "%d", &fl) != 1) return 1; fb[n] = fl; double* L[2][9]; for (int m = 0; m < 2; m++) { Par& r = R[m]; double* a[9] = {&r.al[n], &r.be[n], &r.ga[n], &r.de[n], &r.si[n], &r.phi[n], &r.psi[n], &r.P0[n], &r.P1[n]}; for (int k = 0; k < 9; k++) L[m][k] = a[k]; }
    for (int k = 0; k < 9; k++) if (fscanf(f, "%la %la", L[0][k], L[1][k]) != 2) return 1;
    for (int i = 1; i <= d; i++) if (fscanf(f, "%la %la %la %la", &R[0].pi[n][i], &R[1].pi[n][i], &R[0].co[n][i], &R[1].co[n][i]) != 4) return 1; }
  for (int n = 0; n <= DM+1; n++) { bin[n][0] = 1; for (int k = 1; k <= n; k++) bin[n][k] = bin[n-1][k-1]+(k < n ? bin[n-1][k] : 0); }
  NC = 0; for (int n = 1; n <= J; n++) { ia[n] = NC++; ib[n] = fb[n] ? NC++ : -1; ic[n] = NC++; id_[n] = NC++; } iL = NC++;
  for (int j = 2; j <= q; j++) cj[j] = (j-1)*bin[q][j];
  // H_kappa(1) = P_{n-1} delta_n, P_{n-1} beta_n, P_{n-1} alpha_n, P_n phi_n, P_J; compared with the values of the polynomials at y = 1
  for (int m = 0; m < 2; m++) { fesetround(m ? FE_UPWARD : FE_DOWNWARD); Par& r = R[m]; Hone[m].assign(NC, 0.0); for (int n = 1; n <= J; n++) { Hone[m][ia[n]] = r.P0[n]*r.de[n]; if (fb[n]) Hone[m][ib[n]] = r.P0[n]*r.be[n]; Hone[m][ic[n]] = r.P0[n]*r.al[n]; Hone[m][id_[n]] = r.P1[n]*r.phi[n]; } Hone[m][iL] = r.P1[J]; }
  { V one(NC, 1.0), z(NC, 0.0); vector<D2> a(NC), b(NC); evalH(0, one, z, a); evalH(1, one, z, b); double w = 0; for (int k = 0; k < NC; k++) { if (!(a[k].v <= Hone[1][k] && b[k].v >= Hone[0][k] && Hone[0][k] > 0)) { printf("inconsistent data, class %d\n", k); return 1; } w = max(w, (b[k].v-a[k].v)/a[k].v); }
    printf("d = %d, q = %d, J = %d: %d classes; H(1) from the polynomials and from phase 1 agree, relative width %.1e\n", d, q, J, NC, w); }
  if (argc > 3 && string(argv[2]) == "test") { FILE* h = fopen(argv[3], "r"); double t, ta, tb; V X(NC), L(NC), Hh(NC), vv(NC), a(NC), b(NC), c(NC); fesetround(FE_TONEAREST); auto rd = [&](double& z) { if (fscanf(h, "%lf", &z) != 1) exit(1); };
    rd(t); rd(ta); rd(tb); for (V* u : {&X, &L, &Hh, &vv}) for (double& z : *u) rd(z); Gb(0, X, t, a); Gb(1, X, t, b); Tb(L, Hh, ta, tb, vv, c); fesetround(FE_TONEAREST); for (int k = 0; k < NC; k++) printf("%.17g %.17g %.17g\n", a[k], b[k], c[k]); return 0; }
  V xb(NC, 1.0), xn(NC), lo(NC), v(NC, 1.0), tv(NC), g(NC), xm(NC); double t = 0, h = 1.0/1024, worst = 0, vmax = 0, rmax = 0, trmax = 0; int K = 0; long its = 0; const double U = ldexp(1.0, -40);
  while (t < 1) {
    double tn = t+h; bool last = false; if (tn >= 1) { tn = 1; last = true; }
    V xnext(NC, 0.0);
    if (!last) { xnext = xb; for (int it = 0; it < 200000; it++) { Gb(1, xnext, tn, g); its++; double ch = 0; for (int k = 0; k < NC; k++) if (g[k] < xnext[k]) { ch = max(ch, (xnext[k]-g[k])/v[k]); xnext[k] = g[k]; } if (ch < 1e-13) break; }
      // lower bound: xnext - eps v, verified
      double eps = 1e-10; bool ok = false; while (!ok && eps < 1e-2) { fesetround(FE_TONEAREST); for (int k = 0; k < NC; k++) lo[k] = max(0.0, xnext[k]-eps*v[k]); Gb(0, lo, tn, g); ok = true; for (int k = 0; k < NC; k++) if (!(g[k] >= lo[k])) { ok = false; break; } if (!ok) eps *= 4; }
      if (!ok) { h /= 2; if (h < U) { printf("FAILED: no lower bound at t = %.12f\n", tn); return 2; } continue; }
    } else fill(lo.begin(), lo.end(), 0.0);
    // v ~ 1 + T v on the box [lo, xb] x [t, tn]
    V vv = v; double rr = 0; for (int it = 0; it < 3000; it++) { Tb(lo, xb, t, tn, vv, tv); fesetround(FE_TONEAREST); double ch = 0, m = 0; for (int k = 0; k < NC; k++) { double z = 1+tv[k]; ch = max(ch, fabs(z-vv[k])/z); m = max(m, z); vv[k] = z; } if (ch < 1e-6) break; if (m > 1e5) break; }
    Tb(lo, xb, t, tn, vv, tv); fesetround(FE_UPWARD); bool ok = true; for (int k = 0; k < NC; k++) { rr = max(rr, tv[k]/vv[k]); if (!(tv[k] < vv[k]) || !(vv[k] > 0)) ok = false; }
    if (!ok || rr > target) { h = ldexp(1.0, ilogb(h)-1); if (h < U) { printf("FAILED at t = %.12f: ratio %.6f\n", t, rr); return 2; } continue; }
    worst = max(worst, rr); for (int k = 0; k < NC; k++) vmax = max(vmax, vv[k]); K++;
    // approximate spectral radius of M(x(t),t) itself (information only): power iteration at the point xb, t
    { V u(NC, 1.0); double lam = 0; for (int it = 0; it < 400; it++) { Tb(xb, xb, t, t, u, tv); fesetround(FE_TONEAREST); lam = 0; for (int k = 0; k < NC; k++) lam = max(lam, tv[k]); for (int k = 0; k < NC; k++) u[k] = max(tv[k]/lam, 1e-12); } if (lam > rmax) { rmax = lam; trmax = t; } }
    if (K%20 == 1 || last) printf("  k = %4d  [%.9f, %.9f]  max x <= %.6f  ratio %.6f\n", K, t, tn, *max_element(xb.begin(), xb.end()), rr);
    fflush(stdout); xb = xnext; v = vv; t = tn; if (rr < target-0.006 && h < hmax) h *= 2;
  }
  printf("VERIFIED: condition (C) for all t in [0,1): %d intervals, largest ratio (Tv)/v = %.6f, largest component of v = %.1f, %ld iterations of G; spectral radius along the solution about %.4f (near t = %.3f)\n", K, worst, vmax, its, rmax, trmax);
  return 0; }
