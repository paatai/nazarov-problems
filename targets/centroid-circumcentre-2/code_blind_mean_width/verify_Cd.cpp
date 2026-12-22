// Curated by Paata Ivanisvili
// Theorem 2(b). Rigorous proof (interval arithmetic with directed rounding, bisection) that the polynomial
//   Phi(tau,eta,A,q) = d int_0^1 f(qu) u^{d-1} du ,  f(R) = C - y + l1(y,r) (1-2AR) + l2(y,r) tau ,  y = tau+R(eta-tau),  r = -4AR(1-R),
// is positive on  tau in [-35/128,1], eta in [-1,1], A in [0,1], q in [0,1],  1-tau^2-eta^2-c^2+2 tau eta c >= 0  (c = 1-2A).
// With g = the Gram determinant above, a box is accepted if its Taylor expansions at the centre (coefficients are intervals) show
// g < 0,  or Phi > 0,  or Phi - lam*g > 0 with some constant lam >= 0 (then Phi > 0 where g >= 0). Otherwise it is bisected.
// Compile: g++ -O3 -march=native -frounding-math -fno-trapping-math -o verify_Cd verify_Cd.cpp ;  input: file of make_poly.py ;  options: limit on the number of boxes
#include <cstdio>
#include <cstdlib>
#include <cfenv>
#include <cmath>
#include <cstring>
#include <vector>
using namespace std;
enum { N0 = 4, N1 = 3, N2 = 4, N3 = 6, NP = N0*N1*N2*N3 };
const int E[4] = {N0, N1, N2, N3}, S[4] = {N1*N2*N3, N2*N3, N3, 1};
struct Poly { double n[NP], h[NP]; };                       // coefficient i lies in [-n[i], h[i]]; the rounding mode is upward
static Poly P; static bool ev[NP]; static int ex[NP][4];
static void shift(Poly&T, const double*c, const double*h) {  // T(x) -> T(c+h s); c, h are dyadic with few digits, products of powers of h are exact
  for (int v = 0; v < 4; v++) { const int s = S[v], m = E[v]; const double a = fabs(c[v]); const bool pos = c[v] >= 0;
    for (int b = 0; b < NP; b += s*m) {
      for (int i = 0; i < m-1; i++) for (int k = m-2; k >= i; k--) { double*n0 = T.n+b+k*s, *h0 = T.h+b+k*s; const double*n1 = pos ? n0+s : h0+s, *h1 = pos ? h0+s : n0+s;
        for (int j = 0; j < s; j++) { n0[j] += a*n1[j]; h0[j] += a*h1[j]; } }
      double w = h[v]; for (int k = 1; k < m; k++) { double*n0 = T.n+b+k*s, *h0 = T.h+b+k*s; for (int j = 0; j < s; j++) { n0[j] *= w; h0[j] *= w; } if (k < m-1) w *= h[v]; } } } }
template<int s, int m> static void half(const Poly&T, Poly&L, Poly&R) {   // children of a box: s_v = -1/2+s'/2 and s_v = 1/2+s'/2
  const double p2[6] = {1, .5, .25, .125, .0625, .03125};
  for (int b = 0; b < NP; b += s*m) { double an[m][s], ah[m][s], bn[m][s], bh[m][s];
    for (int k = 0; k < m; k++) for (int j = 0; j < s; j++) { double x = T.n[b+k*s+j]*p2[k], y = T.h[b+k*s+j]*p2[k]; bn[k][j] = x; bh[k][j] = y; if (k&1) { an[k][j] = y; ah[k][j] = x; } else { an[k][j] = x; ah[k][j] = y; } }
    // with t = s'/2 +- 1/2 : coefficients scaled by 2^-k, then shifted by +-1 ; for the left child use the reflection t -> -t
    for (int i = 0; i < m-1; i++) for (int k = m-2; k >= i; k--) for (int j = 0; j < s; j++) { bn[k][j] += bn[k+1][j]; bh[k][j] += bh[k+1][j]; an[k][j] += an[k+1][j]; ah[k][j] += ah[k+1][j]; }
    for (int k = 0; k < m; k++) for (int j = 0; j < s; j++) { int q = b+k*s+j; R.n[q] = bn[k][j]; R.h[q] = bh[k][j]; if (k&1) { L.n[q] = ah[k][j]; L.h[q] = an[k][j]; } else { L.n[q] = an[k][j]; L.h[q] = ah[k][j]; } } } }
static double gram_sup(const double*c, const double*h) {     // upper bound of 4A-4A^2-(tau-eta)^2-4 tau eta A on the box, monotone parts by corners
  double tl = c[0]-h[0], th = c[0]+h[0], el = c[1]-h[1], eh = c[1]+h[1], al = c[2]-h[2], ah = c[2]+h[2];   // exact dyadic numbers
  double dl = tl-eh, dh = th-el, dd = (dl > 0) ? dl : (dh < 0 ? -dh : 0);                                     // dd <= |tau-eta|, exact
  double q[4] = {tl*el, tl*eh, th*el, th*eh}, mn = q[0]; for (int i = 1; i < 4; i++) if (q[i] < mn) mn = q[i]; mn -= 1e-15;
  double u = mn >= 0 ? -mn*al : -mn*ah, ad = (al <= .5 && ah >= .5) ? 0 : (al > .5 ? al-.5 : .5-ah);         // 4A-4A^2 = 1-4(A-1/2)^2
  return 1+4*(-(ad*ad))+1e-15+(-(dd*dd))+1e-15+4*u+1e-15; }
static int GI[11];                                            // positions of 1, tau, eta, A, tau^2, eta^2, A^2, tau eta, tau A, eta A, tau eta A
static void gram_taylor(const double*c, const double*h, double*n, double*H) {   // g(c+h s) = 4A-4A^2-(tau-eta)^2-4 tau eta A, coefficients in [-n,H], rounding upward
  double t = c[0], e = c[1], a = c[2], x = h[0], y = h[1], z = h[2];
  // up(v) and -down(v) of each coefficient: both sums are rounded upward
  double te = t*e, teN = -t*e, d = t-e;                       // te >= t e, teN >= -t e ; d is exact (dyadic numbers)
  H[0] = 4*a+(-4*a)*a+(-d)*d+4*a*teN+1e-15; n[0] = (-4*a)+4*a*a+d*d+4*a*te+1e-15;
  double q = 4*e*a, qN = -4*e*a; H[1] = x*((-2*d)+qN)+1e-15; n[1] = x*(2*d+q)+1e-15;
  q = 4*t*a; qN = -4*t*a; H[2] = y*(2*d+qN)+1e-15; n[2] = y*((-2*d)+q)+1e-15;
  H[3] = z*(4+(-8*a)+4*teN)+1e-15; n[3] = z*((-4)+8*a+4*te)+1e-15;
  H[4] = (-x)*x; n[4] = x*x; H[5] = (-y)*y; n[5] = y*y; H[6] = (-4*z)*z; n[6] = 4*z*z;
  H[7] = x*y*(2+(-4*a))+1e-15; n[7] = x*y*((-2)+4*a)+1e-15; H[8] = (-4*x)*z*e+1e-15; n[8] = 4*x*z*e+1e-15; H[9] = (-4*y)*z*t+1e-15; n[9] = 4*y*z*t+1e-15; H[10] = (-4*x)*y*z+1e-15; n[10] = 4*x*y*z+1e-15; }
int main(int argc, char**argv) { double mult = 0; { int g[11][3] = {{0,0,0},{1,0,0},{0,1,0},{0,0,1},{2,0,0},{0,2,0},{0,0,2},{1,1,0},{1,0,1},{0,1,1},{1,1,1}}; for (int j = 0; j < 11; j++) GI[j] = g[j][0]*S[0]+g[j][1]*S[1]+g[j][2]*S[2]; }
  FILE*f = fopen(argv[1], "r"); double limit = argc > 2 ? atof(argv[2]) : 1e10, tests = 0; bool selftest = argc > 3; int d, e0, e1, e2, e3; if (!f || fscanf(f, "%d %d %d %d %d", &d, &e0, &e1, &e2, &e3) != 5 || e0 != N0 || e1 != N1 || e2 != N2 || e3 != N3) return 2;
  for (int i = 0; i < NP; i++) { double a, b; if (fscanf(f, "%la %la", &a, &b) != 2) return 2; P.n[i] = -a; P.h[i] = b; int e = i; ev[i] = true; for (int v = 0; v < 4; v++) { ex[i][v] = e/S[v]; e %= S[v]; if (ex[i][v]&1) ev[i] = false; } }
  fesetround(FE_UPWARD); struct B { double c[4], h[4]; int dep; Poly T; }; vector<B> st(80); int top = 0; double c0[4] = {93./256, 0, .5, .5}, h0[4] = {163./256, 1, .5, .5}; memcpy(st[0].c, c0, 32); memcpy(st[0].h, h0, 32); st[0].dep = 0; st[0].T = P; shift(st[0].T, c0, h0); top = 1;
  double cnt = 0, disc = 0, good = 0, worst = -1e9, vol = 0; int maxd = 0; static B b;
  while (top) { b = st[--top]; cnt++; if (b.dep > maxd) maxd = b.dep; if (cnt > limit || b.dep > 70) { printf("d=%d stopped: boxes %.0f depth %d, done part of the volume %.5f; box c=(%.4f %.4f %.4f %.4f)\n", d, cnt, b.dep, vol, b.c[0], b.c[1], b.c[2], b.c[3]); return 1; }
    if (selftest && fmod(cnt, 997) == 0) {                     // comparison of the recursion with a direct evaluation (floating point)
      double z[4], x[4], A1 = 0, A2 = 0, g1 = 0, gn[11], gh[11]; for (int v = 0; v < 4; v++) { z[v] = 2*(rand()/(double)RAND_MAX)-1; x[v] = b.c[v]+b.h[v]*z[v]; }
      for (int i = 0; i < NP; i++) { double m1 = 1, m2 = 1; for (int v = 0; v < 4; v++) { m1 *= pow(z[v], ex[i][v]); m2 *= pow(x[v], ex[i][v]); } A1 += .5*(b.T.h[i]-b.T.n[i])*m1; A2 += .5*(P.h[i]-P.n[i])*m2; }
      gram_taylor(b.c, b.h, gn, gh); for (int j = 0; j < 11; j++) { double m = 1; for (int v = 0; v < 4; v++) m *= pow(z[v], ex[GI[j]][v]); g1 += .5*(gh[j]-gn[j])*m; if (gh[j]+gn[j] < 0) { puts("empty coefficient"); return 3; } }
      double g2 = 4*x[2]-4*x[2]*x[2]-(x[0]-x[1])*(x[0]-x[1])-4*x[0]*x[1]*x[2]; tests++; if (fabs(A1-A2) > 1e-10 || fabs(g1-g2) > 1e-12) { printf("self-test failed: %g %g\n", A1-A2, g1-g2); return 3; } }
    double gn[11], gh[11]; gram_taylor(b.c, b.h, gn, gh); double sg = gh[0]; for (int j = 1; j < 11; j++) sg += (j >= 4 && j <= 6) ? (gh[j] > 0 ? gh[j] : 0) : (gn[j] > gh[j] ? gn[j] : gh[j]);
    if (sg < 0 || gram_sup(b.c, b.h) < 0) { disc++; vol += ldexp(1., -b.dep); continue; }
    const Poly&T = b.T; double s = T.n[0]; for (int i = 1; i < NP; i++) { double u = T.n[i], w = ev[i] ? 0. : T.h[i]; s += u > w ? u : w; }
    if (s < 0) { good++; vol += ldexp(1., -b.dep); if (s > worst) worst = s; continue; }
    double am[11]; bool adj = false;
    // third test: Phi - lam*g > 0 on the box with a constant lam >= 0; since g >= 0 on the domain, Phi > 0 there
    { double num = 0, den = 1e-300; for (int j = 1; j < 4; j++) { double p = .5*(T.h[GI[j]]-T.n[GI[j]]), g = .5*(gh[j]-gn[j]); num += p*g; den += g*g; }
      double base = s; bool ok = false; double lam = num/den; adj = false; if (lam > 0) { double z = s; for (int j = 0; j < 11; j++) { int i = GI[j]; double w0 = i == 0 ? T.n[0] : (ev[i] ? (T.n[i] > 0 ? T.n[i] : 0) : (T.n[i] > T.h[i] ? T.n[i] : T.h[i]));
          double nn = T.n[i]+lam*gh[j], hh = T.h[i]+lam*gn[j]; am[j] = nn > hh ? nn : hh; double w1 = i == 0 ? nn : (ev[i] ? (nn > 0 ? nn : 0) : (nn > hh ? nn : hh)); z += w1+(-w0); } z += 1e-12; if (z < 0) ok = true; base = z; adj = z < s; }
      if (ok) { mult++; vol += ldexp(1., -b.dep); if (base > worst) worst = base; continue; } }
    double ct[4] = {0, 0, 0, 0}; for (int i = 1; i < NP; i++) { double m = T.n[i] > T.h[i] ? T.n[i] : T.h[i]; for (int v = 0; v < 4; v++) ct[v] += ex[i][v] ? m : 0.; }
    double vg = 0; for (int j = 1; j < 11; j++) vg += gn[j] > gh[j] ? gn[j] : gh[j];
    if (-gh[0] > .6*vg) { for (int v = 0; v < 4; v++) ct[v] = 0; for (int j = 1; j < 11; j++) { double m = gn[j] > gh[j] ? gn[j] : gh[j]; for (int v = 0; v < 4; v++) if (ex[GI[j]][v]) ct[v] += m; } }   // centre far outside of the domain: split for the exclusion test
    else if (adj) for (int j = 1; j < 11; j++) { int i = GI[j]; double m = am[j]-(T.n[i] > T.h[i] ? T.n[i] : T.h[i]); for (int v = 0; v < 4; v++) if (ex[i][v]) ct[v] += m; }
    int v = 0; for (int k = 1; k < 4; k++) if (ct[k] > ct[v]) v = k; B&l = st[top], &r = st[top+1]; top += 2; memcpy(l.c, b.c, 64); memcpy(r.c, b.c, 64); l.dep = r.dep = b.dep+1; l.h[v] = r.h[v] = b.h[v]/2; l.c[v] = b.c[v]-l.h[v]; r.c[v] = b.c[v]+l.h[v];
    if (v == 0) half<N1*N2*N3, N0>(T, l.T, r.T); else if (v == 1) half<N2*N3, N1>(T, l.T, r.T); else if (v == 2) half<N3, N2>(T, l.T, r.T); else half<1, N3>(T, l.T, r.T); }
  printf("%s d=%d VERIFIED: Phi > 0. Boxes %.0f (positive %.0f, positive with multiplier %.0f, outside of the Gram domain %.0f), depth %d, smallest certified lower bound %.1e, self-tests %.0f\n", argc > 1 ? strrchr(argv[1], '/')+1 : "", d, cnt, good, mult, disc, maxd, -worst, tests); return 0; }
