// Curated by Paata Ivanisvili
// Theorem 2(b). Rigorous lower bound (interval arithmetic with directed rounding) of the polynomial
//   Phi(tau,eta,A,q) = d int_0^1 f(qu) u^{d-1} du ,  f(R) = C - y + l1(y,r) (1-2AR) + l2(y,r) tau ,  y = tau+R(eta-tau),  r = -4AR(1-R),
// on  tau in [-35/128,1], eta in [-1,1], A in [0,1], q in [0,1],  1-tau^2-eta^2-c^2+2 tau eta c >= 0  (c = 1-2A).
// Method: Taylor expansion at the centre of a box, all coefficients as intervals; bisection. Compile: g++ -O2 -frounding-math -o verify_Cd verify_Cd.cpp
#include <cstdio>
#include <cstdlib>
#include <cfenv>
#include <cmath>
#include <vector>
using namespace std;
struct I { double n, h; };                                  // the interval [-n, h]; rounding mode is upward
static inline I add(I a, I b) { return {a.n+b.n, a.h+b.h}; }
static inline I mul(I a, double c) { return c >= 0 ? I{a.n*c, a.h*c} : I{a.h*(-c), a.n*(-c)}; }   // c exact
static inline double mag(I a) { return a.n > a.h ? a.n : a.h; }
int D[4]; int NP; vector<I> P;                              // dense coefficients of Phi, exponents (tau,eta,A,q)
int G[4] = {3, 3, 3, 1}; vector<I> Q;                       // the Gram determinant
static void shift(const vector<I>&S, const int*E, const double*c, const double*h, vector<I>&T) {
  T = S; int st[4]; st[3] = 1; for (int i = 2; i >= 0; i--) st[i] = st[i+1]*E[i+1]; int n = st[0]*E[0];
  for (int v = 0; v < 4; v++) { if (E[v] == 1) continue; int s = st[v], m = E[v];
    for (int b = 0; b < n; b++) { if ((b/s)%m) continue;
      for (int i = 0; i < m-1; i++) for (int k = m-2; k >= i; k--) T[b+k*s] = add(T[b+k*s], mul(T[b+(k+1)*s], c[v]));
      double w = h[v]; for (int k = 1; k < m; k++) { T[b+k*s] = mul(T[b+k*s], w); if (k < m-1) w = w*h[v]; } } } }   // h is a power of 2 times a small integer: w exact
static double sup(const vector<I>&T, const int*E, bool neg) {    // upper bound of T (neg=false) or of -T (neg=true) on [-1,1]^4
  double s = neg ? T[0].n : T[0].h; int n = E[0]*E[1]*E[2]*E[3];
  for (int i = 1; i < n; i++) { int e = i; bool even = true; for (int v = 3; v >= 0; v--) { if ((e%E[v])&1) even = false; e /= E[v]; }
    if (even) { double u = neg ? T[i].n : T[i].h; if (u > 0) s += u; } else s += mag(T[i]); } return s; }
long cnt = 0, disc = 0, good = 0; int maxd = 0; double worst = -1e9;
int main(int argc, char**argv) {
  fesetround(FE_UPWARD); FILE*f = fopen(argv[1], "r"); double limit = argc > 2 ? atof(argv[2]) : 1e9; int d; if (fscanf(f, "%d %d %d %d %d", &d, D, D+1, D+2, D+3) != 5) return 2; NP = D[0]*D[1]*D[2]*D[3]; P.resize(NP);
  for (int i = 0; i < NP; i++) { double a, b; if (fscanf(f, "%la %la", &a, &b) != 2) return 2; P[i] = {-a, b}; }
  Q.assign(27, I{0, 0}); auto set = [&](int a, int b, int c, double v) { Q[a*9+b*3+c] = {-v, v}; };
  // 1-tau^2-eta^2-(1-2A)^2+2 tau eta (1-2A) = 4A-4A^2-tau^2-eta^2+2 tau eta-4 tau eta A
  set(0,0,1,4); set(0,0,2,-4); set(2,0,0,-1); set(0,2,0,-1); set(1,1,0,2); set(1,1,1,-4);
  struct B { double c[4], h[4]; int dep; }; vector<B> st; st.push_back({{93./256, 0, .5, .5}, {163./256, 1, .5, .5}, 0}); vector<I> T, U;
  while (!st.empty()) { B b = st.back(); st.pop_back(); cnt++; if (cnt > limit) { printf("limit reached, stack %zu\n", st.size()); return 1; } if (b.dep > maxd) maxd = b.dep; if (b.dep > 70) { printf("depth\n"); return 1; }
    shift(Q, G, b.c, b.h, U); if (sup(U, G, false) < 0) { disc++; continue; }
    shift(P, D, b.c, b.h, T); double s = sup(T, D, true); if (s < 0) { good++; if (s > worst) worst = s; continue; }
    // split the variable with the largest contribution of its non-constant terms
    double ct[4] = {0, 0, 0, 0}; for (int i = 1; i < NP; i++) { int e = i; double m = mag(T[i]); for (int v = 3; v >= 0; v--) { if (e%D[v]) ct[v] += m; e /= D[v]; } }
    int v = 0; for (int k = 1; k < 4; k++) if (ct[k] > ct[v]) v = k; B l = b, r = b; l.dep = r.dep = b.dep+1; l.h[v] = r.h[v] = b.h[v]/2; l.c[v] = b.c[v]-b.h[v]/2; r.c[v] = b.c[v]+b.h[v]/2; st.push_back(l); st.push_back(r); }
  printf("d=%d VERIFIED: Phi > 0; boxes %ld (positive %ld, outside of the Gram domain %ld), depth %d, smallest certified lower bound %.2e\n", d, cnt, good, disc, maxd, -worst); return 0; }
