// Curated by Paata Ivanisvili
// Paper audit 1: second proof of the table of Proposition 5.3, by another reduction (convex arcs with vertices on the circle |V| = R = max rho and at most two more
// vertices) and in ball arithmetic (Arb, 128 bits; maxima over sums of doubles with upward rounding).  This is the program
// targets/central-section-perimeters-3/code_check_PL1/pl_refine.cpp with rho >= 0.577 and with ../anc/lower_table.txt as target; the proof of the reduction is in
// targets/central-section-perimeters-3/check_planar_lower_1.md, Sections 2 and 3.  Only cells that meet a box of the file `boxin' are treated; cells that are not
// accepted are written to `boxout', and a finer run treats them.  See run_own_lower.sh.
// ./own_lower 0 dphi drho dbeta part nparts verbose rho_min rho_max b1 dR boxin|- boxout
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <string>
#include <algorithm>
#include <flint/flint.h>
#include <flint/arb.h>
#pragma STDC FENV_ACCESS ON
using std::vector; using std::max; using std::min;
static const slong PR = 128;
struct A { arb_t v; A() { arb_init(v); } A(double d) { arb_init(v); arb_set_d(v, d); } A(const A &o) { arb_init(v); arb_set(v, o.v); } ~A() { arb_clear(v); }
  A &operator=(const A &o) { arb_set(v, o.v); return *this; } };
static A operator+(const A &a, const A &b) { A r; arb_add(r.v, a.v, b.v, PR); return r; }
static A operator-(const A &a, const A &b) { A r; arb_sub(r.v, a.v, b.v, PR); return r; }
static A operator-(const A &a) { A r; arb_neg(r.v, a.v); return r; }
static A operator*(const A &a, const A &b) { A r; arb_mul(r.v, a.v, b.v, PR); return r; }
static A operator/(const A &a, const A &b) { A r; arb_div(r.v, a.v, b.v, PR); return r; }
static A Sin(const A &a) { A r; arb_sin(r.v, a.v, PR); return r; }
static A Cos(const A &a) { A r; arb_cos(r.v, a.v, PR); return r; }
static A Log(const A &a) { A r; arb_log(r.v, a.v, PR); return r; }
static A Sqrt(const A &a) { A r; arb_sqrtpos(r.v, a.v, PR); return r; }
static A Pi() { A r; arb_const_pi(r.v, PR); return r; }
static A Hull(const A &a, const A &b) { A r; arb_union(r.v, a.v, b.v, PR); return r; }
static double up(const A &a) { if (!arb_is_finite(a.v)) return INFINITY; arf_t t; arf_init(t); arb_get_ubound_arf(t, a.v, PR); double d = arf_get_d(t, ARF_RND_CEIL); arf_clear(t); return d; }
static double lo(const A &a) { if (!arb_is_finite(a.v)) return -INFINITY; arf_t t; arf_init(t); arb_get_lbound_arf(t, a.v, PR); double d = arf_get_d(t, ARF_RND_FLOOR); arf_clear(t); return d; }
static bool provedLess(const A &a, const A &b) { return arb_lt(a.v, b.v) != 0; }
static double fin(double x) { if (!std::isfinite(x)) { printf("non-finite table entry\n"); exit(1); } return x; }          // every table entry that can enter a maximum is finite
struct V2 { A z, s; };
static A cross(const V2 &a, const V2 &b) { return a.s*b.z-a.z*b.s; }                       // positive if b has the larger angle
static A dist(const V2 &a, const V2 &b) { A x = a.z-b.z, y = a.s-b.s; return Sqrt(x*x+y*y); }
// lower bound of  int_0^1 du/((1-u)x+u y)  for x, y > 0:  log(y/x)/(y-x), or 2/(x+y) (Jensen) if this is better or the quotient is useless
static A invLogMean(const A &x, const A &y) { A j = A(2)/(x+y), d = y-x; if (arb_contains_zero(d.v)) return j; A q = Log(y/x)/d; if (!arb_is_finite(q.v)) return j; return lo(q) > lo(j) ? q : j; }
static A edgeI(const V2 &a, const V2 &b) {                                                  // I(a,b), for the lower bound; sign of the product is respected
  A c = cross(a, b); if (arb_is_nonnegative(c.v)) return c*invLogMean(a.z, b.z);
  A d = b.z-a.z; A q = arb_contains_zero(d.v) ? Hull(A(1)/a.z, A(1)/b.z) : Log(b.z/a.z)/d; return c*q; }

static const double MU = 0.577; static double B1 = 1e-4;
static A PI, HPI, MSTAR; static int N; static vector<A> ph, sn, cs; static vector<double> dl;   // nodes ph[0..N], dl[i] = upper bound of ph[i+1]-ph[i]
static double dmaxUp;
static A phl(int p) { return ph[p > 0 ? p-1 : 0]; } static A phr(int p) { return ph[p < N ? p+1 : N]; }
static V2 pt(const A &x, const A &r) { return V2{x*Sin(r), x*Cos(r)}; }
// 1/radius at the angle w of the chord between x1 u(r1) and x2 u(r2)
static A invX(const A &r1, const A &x1, const A &r2, const A &x2, const A &w) { return (Sin(r2-w)/x1+Sin(w-r1)/x2)/Sin(r2-r1); }
static double betaLo(double R) {                                                            // lower bound of beta(R), R >= 1
  A b2 = PI*PI/A(4)-A(R)*A(R); if (!arb_is_positive(b2.v)) return 0; A b = Sqrt(b2), rhs = HPI*(A(1)-A(1)/b);
  double x = 1e-9, y = 1.5707; double t = up(rhs); for (int k = 0; k < 80; k++) { double m = 0.5*(x+y); if (m-sin(m) > t) y = m; else x = m; }
  y = y*(1+1e-12)+1e-9; A a(y); if (!arb_ge((a-Sin(a)).v, rhs.v)) { printf("beta: not verified\n"); exit(1); } return max(0.0, lo(b*Cos(a))); }

static vector<double> CU, JL; static inline int ix(int i, int j) { return i*(N+1)+j; }
static vector<double> LAM; static vector<vector<double>> f, B;                               // for each lambda: single edges and best chains on the unit circle
static vector<double> T0, Tc, Tl, Tk;                                                         // the table of Proposition 5.3: A >= l + k (rho0-c) on [T0[i],T0[i+1]]
static A Lt(double a, double b, double x) { size_t i = 0; while (i+2 < T0.size() && T0[i+1] <= a) i++; if (!(T0[i] <= a && b <= T0[i+1])) { printf("cell\n"); exit(1); } return A(Tl[i])+A(Tk[i])*(A(x)-A(Tc[i])); }

int main(int argc, char **argv) {
  if (argc < 7) return 1; double E = atof(argv[1]), dphi = atof(argv[2]), drho = atof(argv[3]), dbeta = atof(argv[4]); int part = atoi(argv[5]), nparts = atoi(argv[6]);
  bool verbose = argc > 7 && atoi(argv[7]) > 0; double rlo = argc > 8 ? atof(argv[8]) : 0, rhi = argc > 9 ? atof(argv[9]) : 9; FILE *dump = nullptr; B1 = atof(argv[10]); double dRmax = atof(argv[11]); FILE *bo = fopen(argv[13], "w");
  struct Box { double v[6]; }; vector<Box> bx; bool filt = argv[12][0] != '-'; if (filt) { FILE *g = fopen(argv[12], "r"); Box b; while (fscanf(g, "%lf %lf %lf %lf %lf %lf", &b.v[0], &b.v[1], &b.v[2], &b.v[3], &b.v[4], &b.v[5]) == 6) bx.push_back(b); fclose(g); }
  auto meets = [&](double a0, double a1, double b0, double b1, double c0, double c1) { if (!filt) return true; for (auto &b : bx) if (a0 < b.v[1] && a1 > b.v[0] && b0 < b.v[3] && b1 > b.v[2] && c0 < b.v[5] && c1 > b.v[4]) return true; return false; };
  PI = Pi(); HPI = PI/A(2); MSTAR = Sqrt(PI*PI/A(4)-A(1));
  { FILE *g = fopen("../anc/lower_table.txt", "r"); char ln[600]; double e = 0; while (fgets(ln, 600, g)) if (ln[0] != '#') { double a, b, c, l, k; if (sscanf(ln, "%lf %lf %lf %lf %lf", &a, &b, &c, &l, &k) == 5) { if (!T0.empty() && a != e) { printf("gap\n"); return 1; } T0.push_back(a); Tc.push_back(c); Tl.push_back(l); Tk.push_back(k); e = b; } } T0.push_back(e); fclose(g); }
  { vector<double> q{B1}; const double hp = 1.5707963; while (true) { double x = q.back(), st = min(dphi, 0.15*x); st = min(st, max(0.25*dphi, 0.12*(hp-x))); if (x+1.4*st > hp) break; q.push_back(x+st); }
    int m = q.size(); N = 2*m; ph.resize(N+1); for (int i = 0; i < m; i++) { ph[i] = A(q[i]); ph[N-i] = PI-A(q[i]); } ph[m] = HPI;
    for (int i = 0; i <= N; i++) { sn.push_back(i <= m ? Sin(ph[i]) : sn[N-i]); cs.push_back(i < m ? Cos(ph[i]) : i == m ? A(0) : -cs[N-i]); }
    dmaxUp = 0; for (int i = 0; i < N; i++) { dl.push_back(up(ph[i+1]-ph[i])); dmaxUp = max(dmaxUp, dl[i]); } }
  int mid = N/2; CU.assign((N+1)*(N+1), 0); JL = CU;
  for (int i = 0; i <= N; i++) for (int j = i+1; j <= N; j++) { A x = ph[j]-ph[i]; CU[ix(i, j)] = up(A(2)*Sin(x/A(2)));
    A q = (j == N-i) ? A(1)/sn[i] : invLogMean(sn[i], sn[j]); JL[ix(i, j)] = lo(Sin(x)*q); }
  for (double l = 0.3; l < 5.2; l *= 1.06) LAM.push_back(l); int nl = LAM.size(); f.assign(nl, vector<double>()); B = f;
  fesetround(FE_UPWARD);
  for (int l = 0; l < nl; l++) { f[l].assign((N+1)*(N+1), -INFINITY); B[l] = f[l]; for (int i = 0; i <= N; i++) { B[l][ix(i, i)] = 0; for (int j = i+1; j <= N; j++) f[l][ix(i, j)] = LAM[l]*CU[ix(i, j)]+(-JL[ix(i, j)]); }
    for (int i = 0; i <= N; i++) for (int j = i+1; j <= N; j++) { double b = fin(f[l][ix(i, j)]); for (int k = i+1; k < j; k++) b = max(b, B[l][ix(i, k)]+f[l][ix(k, j)]); B[l][ix(i, j)] = b; } }
  fesetround(FE_TONEAREST);
  vector<double> RH; /* breakpoints of rho0; they contain the nodes of the table */ { for (size_t i = 0; i+1 < T0.size(); i++) { int k = ceil((T0[i+1]-T0[i])/drho-1e-9); for (int j = 0; j < k; j++) RH.push_back(T0[i]+(T0[i+1]-T0[i])*j/k); } RH.push_back(T0.back()); }
  // cells of R: beta' constant = MU for small R, then steps of about dbeta in beta
  vector<double> RC{1.0}; double Rm = up(MSTAR); { double R = 1.0, st = dRmax; while (R < Rm) { double b0 = max(MU, betaLo(R)), R1 = min(R+st, Rm); for (double x : RH) if (x >= rlo-0.02 && x <= rhi+0.02 && x > R && x < R1) { R1 = x; break; } while (R1-R > 2e-5 && max(MU, betaLo(min(R1, lo(MSTAR))))-b0 > dbeta) R1 = R+0.7*(R1-R); R = R1; RC.push_back(R); } }
  if (part == 0) printf("# E %.3f nodes %d (largest gap %.5f) lambda %d R-cells %zu rho-cells %zu, last rho %.7f >= M_* : %d\n", E, N+1, dmaxUp, nl, RC.size()-1, RH.size()-1, RH.back(), (int)arb_gt(A(RH.back()).v, MSTAR.v));
  long cells = 0, empty = 0, voids = 0, bad = 0; double worst = INFINITY; double piLo = lo(PI);
  for (size_t rc = 0; rc+1 < RC.size(); rc++) { if ((int)(rc%nparts) != part || RC[rc+1] <= rlo) continue; double Rw[2] = {RC[rc], RC[rc+1]}; if (!meets(rlo, rhi, Rw[0], Rw[1], -1, 9)) continue; double be = max(MU, betaLo(Rw[0])); A BE(be), RA[2] = {A(Rw[0]), A(Rw[1])};
    // geometry at P for every cell a of r* (a = -1: [0,b1])
    int na = mid+1; struct G { bool usable; int pHi, qLo; vector<int> qA, qB; vector<double> lUP[2][2], iUP[2][2], lPV[2][2], iPV[2][2], cUP, cPU; double da2, sw2, cw2; A w[2]; V2 P[2]; }; vector<G> g(na);
    for (int a = -1; a < mid; a++) { G &h = g[a+1]; A r0 = a < 0 ? A(0) : ph[a], r1 = ph[a+1]; h.usable = false; if (!meets(rlo, rhi, Rw[0], Rw[1], lo(r0), up(r1))) continue; h.w[0] = r0+HPI; h.w[1] = r1+HPI; h.usable = lo(PI-h.w[1]) > 0.02; if (!h.usable) continue;
      for (int e = 0; e < 2; e++) h.P[e] = pt(BE, h.w[e]);
      A d = r1-r0; h.da2 = up(d*d/A(8)); A sw = Sin(h.w[1]); h.sw2 = up(A(1)/(sw*sw)); h.cw2 = up(-Cos(h.w[1])); double cw1 = lo(-Cos(h.w[0]));
      h.pHi = -1; h.qLo = N+1; for (int p = 0; p <= N; p++) { if (!provedLess(h.w[1], phl(p))) h.pHi = p; if (h.qLo > N && !provedLess(phr(p), h.w[0])) h.qLo = p; }
      h.qA.assign(N+1, -1); h.qB.assign(N+1, N+1); h.cUP.assign(N+1, 0); h.cPU.assign(N+1, 0); int from = max(a, 0);
      A infl = A(1)/(A(1)-d*d/A(8));
      for (int p = from; p <= h.pHi; p++) {
        // type (A): largest q for which the chord may pass above P (monotone in q)
        int q = max(p, h.qLo); for (; q <= N; q++) { A r = phr(p), t = phl(q); if (!provedLess(r, h.w[0]) || !provedLess(h.w[1], t)) continue; A i0 = invX(r, RA[1], t, RA[1], h.w[0]), i1 = invX(r, RA[1], t, RA[1], h.w[1]); if (provedLess(A(1)/BE, i0) && provedLess(A(1)/BE, i1)) break; } h.qA[p] = q-1;
        // type (B): smallest q for which the arc U_p, P, V_q may be convex at P
        for (q = N; q >= h.qLo; q--) { A r = phl(p), t = phr(q); if (!provedLess(r, h.w[0]) || !provedLess(h.w[1], t)) break; A i0 = invX(r, RA[0], t, RA[0], h.w[0])*infl, i1 = invX(r, RA[0], t, RA[0], h.w[1])*infl; if (provedLess(i0, A(1)/BE) && provedLess(i1, A(1)/BE)) break; } h.qB[p] = q+1;
        A cr = -Cos(phr(p)), sr = Sin(phr(p)); double dd = max(p > 0 ? dl[p-1] : 0, p < N ? dl[p] : 0);
        A ex = RA[1]*cr-BE*A(cw1); double e1 = max(0.0, up(ex)); h.cUP[p] = e1 > 0 ? up(A(2)*A(e1)*A(dd)*A(dd)/(A(8)*sr*sr)) : 0; h.cPU[p] = up(A(2)*A(e1)*A(h.da2)*A(h.sw2)); }
      for (int e = 0; e < 2; e++) for (int k = 0; k < 2; k++) { h.lUP[e][k].assign(N+1, INFINITY); h.iUP[e][k].assign(N+1, 0); h.lPV[e][k] = h.lUP[e][k]; h.iPV[e][k] = h.iUP[e][k];
        for (int p = from; p <= h.pHi; p++) { fin(h.cUP[p]); fin(h.cPU[p]); V2 U{RA[k]*sn[p], RA[k]*cs[p]}; h.lUP[e][k][p] = fin(up(dist(U, h.P[e]))); h.iUP[e][k][p] = fin(lo(edgeI(U, h.P[e]))); }
        for (int q = h.qLo; q <= N; q++) { V2 V{RA[k]*sn[q], RA[k]*cs[q]}; h.lPV[e][k][q] = fin(up(dist(h.P[e], V))); h.iPV[e][k][q] = fin(lo(edgeI(h.P[e], V))); } } }
    for (size_t ro = 0; ro+1 < RH.size(); ro++) { double r0w[2] = {RH[ro], RH[ro+1]}; if (r0w[0] >= Rw[1] || r0w[1] <= rlo || r0w[0] >= rhi) continue; if (!meets(r0w[0], r0w[1], Rw[0], Rw[1], -1, 9)) continue; A R0[2] = {A(r0w[0]), A(r0w[1])};
      A tm = Sqrt(R0[1]*R0[1]/(A(MU)*A(MU))-A(1)); 
      vector<double> lF[2][2], gF[2][2]; vector<double> cF(N+1, 0), cE(N+1, 0); vector<char> okF(N+1, 1), okE(N+1, 1);
      for (int p = 0; p <= N; p++) { okF[p] = !provedLess(R0[1], RA[0]*(Cos(phr(p))-tm*Sin(phr(p)))); okE[p] = !provedLess(R0[1], RA[0]*(-Cos(phl(p))-Sin(phl(p)))); }
      for (int i = 0; i < 2; i++) for (int k = 0; k < 2; k++) { lF[i][k].assign(N+1, 0); gF[i][k] = lF[i][k]; V2 A0{A(0), R0[i]}; for (int p = 0; p <= N; p++) { V2 U{RA[k]*sn[p], RA[k]*cs[p]}; lF[i][k][p] = fin(up(dist(A0, U))); gF[i][k][p] = fin(lo(R0[i]*Log(RA[k]*sn[p]/(A(2)*R0[i])))); } }
      for (int J = 0; J < N; J++) { A cl = Cos(ph[J]), cr = Cos(ph[J+1]), sl = sn[J], sr = sn[J+1];
        double n1 = min(up(RA[1]*cl-R0[0]), up(tm*RA[1]*A(max(up(sl), up(sr)))+RA[1]*(cl-cr))); if (n1 > 0 && J < mid) { double c = up(A(2)*A(n1)*A(dl[J])*A(dl[J])/(A(8)*sl*sl)); cF[J] = max(cF[J], c); cF[J+1] = max(cF[J+1], c); }
        double n2 = min(up(-RA[1]*cr-R0[0]), up(RA[1]*A(max(up(sl), up(sr)))+RA[1]*(cl-cr))); if (n2 > 0 && J >= mid) { double c = up(A(2)*A(n2)*A(dl[J])*A(dl[J])/(A(8)*sr*sr)); cE[J] = max(cE[J], c); cE[J+1] = max(cE[J+1], c); } }
      double zeta = up((Sqrt(A(2)*RA[1]*RA[1]-R0[0]*R0[0])-R0[0])/A(2)); double tar[2] = {up(Lt(r0w[0], r0w[1], r0w[0])-A(E)), up(Lt(r0w[0], r0w[1], r0w[1])-A(E))}; double cLen = fin(up(A(2)*RA[1]*A(dmaxUp)*A(dmaxUp))), cAx = up(A(2)*RA[1]*A(B1)*(A(5)+tm));
      for (int p = 0; p <= N; p++) { fin(cF[p]); fin(cE[p]); } fin(cAx); fin(tar[0]); fin(tar[1]); fin(zeta);
      A rEnd = Hull(PI-A(B1), PI), xEnd = Hull(R0[0], R0[1]*(A(1)+A(3)*A(B1)));
      // best chains to the start and to the end, for every lambda and corner
      vector<vector<double>> St(4*nl, vector<double>(N+1, -INFINITY)), En = St; fesetround(FE_UPWARD);
      for (int l = 0; l < nl; l++) for (int i = 0; i < 2; i++) for (int k = 0; k < 2; k++) { vector<double> &S = St[4*l+2*i+k], &W = En[4*l+2*i+k]; vector<double> h1(N+1, -INFINITY), h2(N+1, -INFINITY);
        for (int p = 0; p <= N; p++) { if (okF[p]) h1[p] = LAM[l]*lF[i][k][p]+(-gF[i][k][p])+cF[p]; if (okE[p]) h2[p] = LAM[l]*lF[i][k][N-p]+(-gF[i][k][N-p])+cE[p]; }
        for (int v = 0; v <= N; v++) { double b = -INFINITY; for (int p = 0; p <= v; p++) b = max(b, h1[p]+Rw[k]*B[l][ix(p, v)]); S[v] = b; b = -INFINITY; for (int p = v; p <= N; p++) b = max(b, h2[p]+Rw[k]*B[l][ix(v, p)]); W[v] = b; } }
      fesetround(FE_TONEAREST);
      int lg = nl/2;
      for (int a = -1; a < mid; a++) { G &h = g[a+1]; A q0 = a < 0 ? A(0) : ph[a], q1 = ph[a+1]; if (!meets(r0w[0], r0w[1], Rw[0], Rw[1], lo(q0), up(q1))) continue;
        // empty cells: (**) for V*, and (d)
        if (provedLess(R0[1], RA[0]*(Cos(q1)-tm*Sin(q1)))) { empty++; continue; }
        { A m1 = Sin(q0)/BE+Cos(q0)/RA[0], m2 = Sin(q1)/BE+Cos(q1)/RA[0]; A dd = q1-q0; A sup = A(max(up(m1), up(m2)))/(A(1)-dd*dd/A(8)); if (provedLess(sup, A(1)/R0[1])) { empty++; continue; } }
        cells++; bool useP = h.usable; int from = max(a, 0);
        vector<char> endA(N+1, 0), endB(N+1, 0), a0A(N+1, 0); double lPE[2][2], iPE[2][2], cPE = 0; vector<double> CL[2][2], CI[2][2], cX(N+2, 0); for (int e = 0; e < 2; e++) for (int i = 0; i < 2; i++) { CL[e][i].assign(N+2, -INFINITY); CI[e][i].assign(N+2, 0); }
        if (useP) {
          bool closedB = false; for (int p = from; p <= h.pHi && useP; p++) { A r = phr(p);
            if (!provedLess(r, h.w[0])) endA[p] = 1; else { A i0 = invX(r, RA[1], rEnd, xEnd, h.w[0]), i1 = invX(r, RA[1], rEnd, xEnd, h.w[1]); endA[p] = !(provedLess(A(1)/BE, i0) && provedLess(A(1)/BE, i1)); }
            // P has to be above the chord from U_p to -A0. The admissible angles of U form an interval that ends at a threshold; if the threshold
            // cannot be separated from w (U could meet P during the rounding), the condition at P is dropped in this cell.
            if (!closedB) { if (!provedLess(phr(p), h.w[0])) { useP = false; break; }
              r = phl(p); A dd = h.w[1]-h.w[0], infl = A(1)/(A(1)-dd*dd/A(8)); A i0 = invX(r, RA[0], PI, R0[0], h.w[0])*infl, i1 = invX(r, RA[0], PI, R0[0], h.w[1])*infl;
              if (provedLess(i0, A(1)/BE) && provedLess(i1, A(1)/BE)) closedB = true; else { endB[p] = 1; if (h.qB[p] <= N && !provedLess(h.w[1], phl(h.qB[p]))) { useP = false; break; } } } }
          cPE = fin(up(A(2)*A(max(0.0, up(BE*A(h.cw2)-R0[0])))*A(h.da2)*A(h.sw2)));
          for (int e = 0; e < 2; e++) for (int i = 0; i < 2; i++) { V2 E0{A(0), -R0[i]}; lPE[e][i] = fin(up(dist(h.P[e], E0))); iPE[e][i] = fin(lo(R0[i]*Log(h.P[e].z/(A(2)*R0[i]))));  }
          // type (C): upper bound z# of zeta_U over all positions that belong to the node p (index p; index N+1: U = A0), then the edges P -> V(z#) -> -A0
          { A wb = Hull(h.w[0], h.w[1]), rb = Hull(RA[0], RA[1]), ob = Hull(R0[0], R0[1]); V2 Pb = pt(BE, wb); A DP = ob+Pb.z+Pb.s;
            for (int p = 0; p <= N+1; p++) { if (p <= N && !endB[p]) continue; if (p == N+1 && a >= 0) continue; double zb = -INFINITY; int m = 4; A r1 = p <= N ? phl(p) : A(0), r2 = p <= N ? phr(p) : A(B1);
              for (int j = 0; j < m; j++) { V2 U = pt(p <= N ? rb : Hull(R0[0], RA[1]), Hull(r1+(r2-r1)*A(j)/A(m), r1+(r2-r1)*A(j+1)/A(m))); A DU = ob+U.z+U.s, dn = DU-DP; if (arb_is_nonpositive(dn.v)) continue;
                zb = max(zb, arb_is_positive(dn.v) ? min(zeta, up((Pb.z*DU-U.z*DP)/dn)) : zeta); }
              if (!(zb > 0)) continue; A Z(zb); { double x = up(Z*(-Cos(h.w[1])/Sin(h.w[1])-A(1))-R0[0]); cX[p] = x > 0 ? fin(up(A(2)*A(x)*A(h.da2))) : 0; }   // cX: V(zeta) before P (P x V < 0)
              for (int e = 0; e < 2; e++) for (int i = 0; i < 2; i++) { V2 VV{Z, -R0[i]-Z}; CL[e][i][p] = fin(up(dist(h.P[e], VV)+Sqrt(A(2))*Z)); CI[e][i][p] = fin(lo(edgeI(h.P[e], VV)+R0[i]*Log(Z/(A(2)*R0[i])))); } } }
          if (a < 0) for (int q = h.qLo; q <= N; q++) { A t = phl(q); if (!provedLess(h.w[1], t)) { a0A[q] = 1; continue; } A z0 = Hull(A(0), A(B1)), x0 = Hull(R0[0], RA[1]); A i0 = invX(z0, x0, t, RA[1], h.w[0]), i1 = invX(z0, x0, t, RA[1], h.w[1]); a0A[q] = !(provedLess(A(1)/BE, i0) && provedLess(A(1)/BE, i1)); } }
        double lA0P[2][2] = {{0}}, iA0P[2][2] = {{0}}, lA0V = 0; bool a0B = false; int q0B = N+1; (void)lA0V;
        if (useP && a < 0) { a0B = true;                                                     // arcs A0, P, V_q: convex at P only if the chord from A0 to V_q is below P
          for (int q = N; q >= h.qLo; q--) { A t = phr(q), dd = h.w[1]-h.w[0], infl = A(1)/(A(1)-dd*dd/A(8)); if (!provedLess(h.w[1], t)) break; A i0 = invX(A(0), R0[0], t, RA[0], h.w[0])*infl, i1 = invX(A(0), R0[0], t, RA[0], h.w[1])*infl; if (provedLess(i0, A(1)/BE) && provedLess(i1, A(1)/BE)) break; q0B = q; }
          if (q0B <= N && !provedLess(h.w[1], phl(q0B))) { printf("a0B: neighbour of P in the interval of w\n"); exit(1); } for (int e = 0; e < 2; e++) for (int i = 0; i < 2; i++) { V2 A0{A(0), R0[i]}; lA0P[e][i] = fin(up(dist(A0, h.P[e]))); iA0P[e][i] = lo(R0[i]*Log(h.P[e].z/(A(2)*R0[i]))); } }
        fesetround(FE_UPWARD); double best = -INFINITY; int bl = -1; bool useP0 = useP; for (int att = (useP0 ? 0 : 1); att < (a < 0 ? 1 : 2) && best < 0; att++) { int noimp = 0; useP = useP0 && att == 0;
        for (int st = 0; st < 2*nl && (dump ? noimp < 5 : best < 0); st++) { int l = lg+((st&1) ? -(st+1)/2 : st/2); if (l < 0 || l >= nl) continue; double la = LAM[l], sl = INFINITY;
          for (int i = 0; i < 2 && sl > best; i++) for (int k = 0; k < 2 && sl > best; k++) { const vector<double> &S = St[4*l+2*i+k], &W = En[4*l+2*i+k]; double R = Rw[k], F = -INFINITY; const double *BB = B[l].data(), *ff = f[l].data();
            for (int v = max(a, 0); v <= a+1; v++) { if (a >= 0 && !(S[v] > -INFINITY)) continue; double Gm = -INFINITY;
              if (!useP) Gm = W[v];                                              // (only for a >= 0)
              else { int p1 = h.pHi;
                for (int p = (a < 0 ? 0 : v); p <= p1; p++) { double pre = a < 0 ? S[p] : R*BB[ix(v, p)]; if (!(pre > -INFINITY)) continue; double m = -INFINITY;
                  int qa = h.qA[p]; if (p >= h.qLo) m = max(m, W[p]); for (int q = max(p+1, h.qLo); q <= qa; q++) m = max(m, R*ff[ix(p, q)]+W[q]);
                  if (endA[p] && okE[p]) m = max(m, la*lF[i][k][N-p]+(-gF[i][k][N-p])+cE[p]);
                  if (endB[p]) for (int e = 0; e < 2; e++) { double t = -INFINITY; for (int q = max(h.qB[p], h.qLo); q <= N; q++) t = max(t, la*h.lPV[e][k][q]+(-h.iPV[e][k][q])+W[q]);
                    t = max(t, la*lPE[e][i]+(-iPE[e][i])+cPE); if (CL[e][i][p] > 0) t = max(t, la*CL[e][i][p]+(-CI[e][i][p])+cPE+cX[p]); m = max(m, la*h.lUP[e][k][p]+(-h.iUP[e][k][p])+h.cUP[p]+h.cPU[p]+t); }
                  Gm = max(Gm, pre+m); }
                if (a < 0) { for (int q = h.qLo; q <= N; q++) if (a0A[q]) Gm = max(Gm, la*lF[i][k][q]+(-gF[i][k][q])+cF[q]+W[q]);
                  if (a0B) for (int e = 0; e < 2; e++) { double t = la*lPE[e][i]+(-iPE[e][i])+cPE; if (CL[e][i][N+1] > 0) t = max(t, la*CL[e][i][N+1]+(-CI[e][i][N+1])+cPE+cX[N+1]); for (int q = q0B; q <= N; q++) t = max(t, la*h.lPV[e][k][q]+(-h.iPV[e][k][q])+W[q]); Gm = max(Gm, la*lA0P[e][i]+(-iA0P[e][i])+t); } } }
              F = max(F, a < 0 ? Gm : S[v]+Gm); if (a < 0) break; }
            double tot = F+la*cLen+la*cAx+tar[i]+(-la)*piLo; sl = min(sl, -tot); }                  // tot <= 0 is needed
          if (sl > best) { best = sl; bl = l; noimp = 0; } else noimp++; } }                // (lambda*pi - F is concave in lambda)
        fesetround(FE_TONEAREST); if (dump) fprintf(dump, "%.17g %.17g %.17g %.17g %.17g %.17g %.6f %.4f\n", r0w[0], r0w[1], Rw[0], Rw[1], a < 0 ? 0.0 : lo(ph[a]), up(ph[a+1]), best, bl < 0 ? 0 : LAM[bl]); if (bl >= 0) lg = bl; worst = min(worst, best); if (!useP) voids++;
        if (!(best >= 1e-9)) { bad++; fprintf(bo, "%.17g %.17g %.17g %.17g %.17g %.17g\n", r0w[0], r0w[1], Rw[0], Rw[1], lo(q0), up(q1)); if (verbose || bad < 40 || !(best > -1e9)) printf("FAIL rho [%.5f,%.5f] R [%.5f,%.5f] be %.4f a %d r* %.4f slack %.5f lam %.3f useP %d\n", r0w[0], r0w[1], Rw[0], Rw[1], be, a, a < 0 ? 0 : arf_get_d(arb_midref(ph[a].v), ARF_RND_NEAR), best, bl < 0 ? 0 : LAM[bl], (int)useP); } } } }
  printf("part %d/%d: cells %ld (P not used in %ld), empty %ld, not accepted %ld, smallest slack among the first accepted lambda %.6f\n", part, nparts, cells, voids, empty, bad, worst); fclose(bo); return bad ? 2 : 0; }
