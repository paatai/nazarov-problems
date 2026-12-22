// Curated by Paata Ivanisvili
// Independent program for Lemma B (and Lemma A) of constructor_A.md, written from Sections 3-7 of the text.
// Differences to code_A/cover.cpp: every operation, also in the criterion P<N, uses directed rounding (FE_UPWARD; an interval is stored as (-lo,hi)); the planar maximum is
// bounded by convexity (conic combination of two table directions, maximum over a triangle that contains the arc (v_e,|w|)); atan2 only selects the cone; the inequality (S) is not used;
// other grid (2.5 degrees); own table (own_table.bin: own formula, +2e-7).   g++ -O2 -march=native -frounding-math -ffp-contract=off -o indep indep.cpp
// ./indep own_table.bin r 1e9 7        all 32768 subdomains in random order;   ./indep own_table.bin q 0 3 3 7 5 5   one subdomain (compile with -DGRID=144)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
struct J { double n, h; };                                   // [-n,h]
static inline J mk(double lo, double hi) { return {-lo, hi}; }
static inline J operator+(J a, J b) { return {a.n+b.n, a.h+b.h}; }
static inline J operator-(J a, J b) { return {a.n+b.h, a.h+b.n}; }
static inline J operator-(J a) { return {a.h, a.n}; }
static inline J operator*(J x, J y) { double lx = -x.n, ly = -y.n; double h = max(max(lx*ly, lx*y.h), max(x.h*ly, x.h*y.h)), n = max(max(x.n*ly, x.n*y.h), max((-x.h)*ly, (-x.h)*y.h)); return {n, h}; }
static inline J operator*(double k, J x) { return mk(k, k)*x; }
static inline J inv(J y) { return {(-1.0)/y.h, 1.0/(-y.n)}; } // y>0
static inline J operator/(J x, J y) { return x*inv(y); }
static inline double sqlo(double x) { return x <= 0 ? 0 : nextafter(sqrt(x), 0.0); }
static inline J Sqrt(J x) { return {-sqlo(-x.n), sqrt(max(x.h, 0.0))}; }
static inline J Sq(J x) { double l = -x.n, a = fabs(l), b = fabs(x.h), M = max(a, b), m = (l <= 0 && x.h >= 0) ? 0 : min(a, b); return {(-m)*m, M*M}; }
static inline double L(J x) { return -x.n; }
static inline J cap(J x, double lo, double hi) { return {min(x.n, -lo), min(x.h, hi)}; }
#ifndef GRID
#define GRID 72                                                // cells on [0,pi]: 72 = 2.5 degrees; -DGRID=144 for the subdomain with the regular triangle
#endif
const int NK = 3601, NG = GRID; static double U[91][NK], MS[NK]; static double Clo, Chi_;      // Clo <= c_3
static J nS[91], nC[91], isin1;                               // directions of the table, 1/sin(1 deg)
static J gc[2*NG+1], gs[2*NG+1], sd[4*NG+3]; static double hlo, hhi, icosh; // cos, sin at k*pi/NG/2 (half steps); sd: sin(k*half step)
static J trig(double lo, double hi, bool c) {                 // 0<=lo<=hi<=pi(+), called in rounding to nearest
  double a, b; if (c) { a = cos(min(hi, M_PI)); b = cos(lo); if (hi > M_PI) a = -1; } else { double s = sin(lo), t = sin(min(hi, M_PI)); if (hi >= M_PI) t = 0; a = min(s, t); b = (lo <= M_PI/2+1e-15 && hi >= M_PI/2-1e-15) ? 1 : max(s, t); }
  J r = mk(a-1e-15, b+1e-15); return cap(r, c ? -1 : 0, 1); }
static inline int col(double k) { double x = (k+0.6)*1000; int j = (int)ceil(x+1e-9); return j < 0 ? 0 : j; }
// upper bound of M(kappa;v,t) for kappa<=column j, v,t>=0
static inline double Mup(int j, double v, double t) {
  if (v == 0) return t*U[0][j]; int i = (int)(atan2(v, t)*57.29577951308232); if (i > 89) i = 89; if (i < 0) i = 0;           // i only selects the cone; validity does not depend on it (see report)
  J x = mk(v, v), y = mk(t, t); J a = (nS[i+1]*y-nC[i+1]*x)*isin1, b = (nC[i]*x-nS[i]*y)*isin1;                              // (v,t)=a n_i+b n_{i+1}
  return max(a.h, 0.0)*U[i][j]+max(b.h, 0.0)*U[i+1][j]; }
struct Rect { J a, p; };
static double worst = 0; static long cnt[6];
// data: |v_e| in ve, |w| in wm, zeta_a, zeta_p, kappa<=kc, e0 = lower bound of gamma/rho+zeta_a|w|; rectangles for points of G
static int crit(J ve, J wm, J za, J zp, double kc, double e0, const Rect *A, int nA) {
  static double E[2][NG], R2[2][NG]; static int wi[2*NG], ws[2*NG]; int nw = 0; double P = 0;
  double v0 = max(L(ve), 0.0), v1 = min(ve.h, 1.0), w0 = max(L(wm), 0.0), w1 = min(wm.h, 1.0);
  // triangle around the arc {(v,w): v^2+w^2=1, v0<=v<=v1}: end points and the intersection of the tangents
  double tv = 1, tw = 1; bool tri = false; { J a = mk(v0, v0), b = mk(v1, v1), wa = Sqrt(mk(1, 1)-Sq(a)), wb = Sqrt(mk(1, 1)-Sq(b)); J den = mk(1, 1)+a*b+wa*wb; J tx = (a+b)/den, ty = (wa+wb)/den; tv = tx.h; tw = ty.h; tri = true; w1 = min(w1, wa.h); }
  double wb1 = min(sqrt(max((v1*v1)*-1.0+1.0+2e-16, 0.0))+1e-16, w1); // |w| at v=v1 (upper bound)
  (void)w0; (void)tri;
  for (int k = 0; k < NG; k++) { J c = {gc[2*k+2].n, gc[2*k].h}, s = {min(0.0, max(gs[2*k].n, gs[2*k+2].n)), max(gs[2*k].h, gs[2*k+2].h)}; if (2*k < NG && 2*k+2 > NG) s.h = 1;
    J x1 = za*c, x2 = zp*s; double ct = c.h;
    for (int side = 0; side < 2; side++) { double kp = min((side ? x1-x2 : x1+x2).h, kc); int j = col(kp); if (j >= NK) return 0; double M;
      if (ct > 0) { M = max(Mup(j, v0, w1*ct), Mup(j, v1, wb1*ct)); M = max(M, Mup(j, tv, tw*ct)); } else M = v1*U[90][j];
      double e = M-e0; E[side][k] = e; if (e >= 0) { R2[side][k] = MS[j]; P += e*MS[j]*hhi; wi[nw] = k; ws[nw++] = side; } } }
  if (nw == 0) return 1;
  for (int q = 0; q < nA; q++) { double ax[4] = {L(A[q].a), L(A[q].a), A[q].a.h, A[q].a.h}, ay[4] = {max(L(A[q].p), 0.0), A[q].p.h, max(L(A[q].p), 0.0), A[q].p.h};
    static J X[4][2*NG+1]; for (int m = 0; m < 4; m++) for (int e = 0; e <= NG; e++) X[m][e] = gc[2*e]*mk(ay[m], ay[m])-gs[2*e]*mk(ax[m], ax[m]);
    double Nmin = 1e300; bool ok = true;
    for (int z = 0; z < nw && ok; z++) { int k = wi[z], sg = ws[z]; int h0 = sg ? -(2*k+2) : 2*k, h1 = sg ? -2*k : 2*k+2, hb[3] = {h0, h1, (h0+h1)/2}; double R = sqlo(R2[sg][k]); double iR[3] = {1/R, 1/R, 1/R}; // the third vertex has the radius R/cos(h/2) >= R: 1/R is an upper bound
      double ix[3][4]; for (int b = 0; b < 3 && ok; b++) for (int m = 0; m < 4; m++) { int a = abs(hb[b]); J sn = hb[b] < 0 ? -gs[a] : gs[a]; J x = gc[a]*mk(ay[m], ay[m])-sn*mk(ax[m], ax[m]); if (!(L(x) > 0)) { ok = false; break; } ix[b][m] = 1/L(x); }
      if (!ok) break; double S = 0; int c0 = max(h1, 0)/2;
      for (int c = c0; c < NG; c++) { bool in = true; double Q = 0; for (int e = c; e <= c+1 && in; e++) for (int m = 0; m < 4; m++) { if (!(L(X[m][e]) >= 0)) { in = false; break; } for (int b = 0; b < 3; b++) { double num = sd[2*e-hb[b]].h+X[m][e].h*iR[b]; Q = max(Q, num*ix[b][m]); } }
        if (!in) break; if (E[0][c] >= 0) continue; Q *= icosh; S += (hlo*E[0][c])/(Q*Q); }
      Nmin = min(Nmin, -S); if (!(P < Nmin)) ok = false; }
    if (ok) { worst = max(worst, P/Nmin); return 2; } }
  return 0; }
static J T3;
struct Box { double lo[5], hi[5]; };                          // y1,y2,y3, D12/pi, D23/pi  (angles as multiples of pi: dyadic numbers)
static const double B0 = 0.1499999;
static int test(const Box &x) {
  J y[3]; for (int k = 0; k < 3; k++) y[k] = mk(x.lo[k], x.hi[k]);
  if (x.hi[0] < x.lo[1] || x.hi[1] < x.lo[2] || x.lo[1]+x.lo[2] > 1e-15) return 0;
  double a0 = x.lo[3], a1 = x.hi[3], b0 = x.lo[4], b1 = x.hi[4], c0 = 2-a1-b1, c1 = 2-a0-b0; if (c0 > 1) return 0; c0 = max(c0, 0.0); c1 = min(c1, 1.0); // exact (dyadic)
  fesetround(FE_TONEAREST); J s12 = trig(a0*M_PI, a1*M_PI, 0), k12 = trig(a0*M_PI, a1*M_PI, 1), s23 = trig(b0*M_PI, b1*M_PI, 0), k23 = trig(b0*M_PI, b1*M_PI, 1), s31 = trig(c0*M_PI, c1*M_PI, 0), k31 = trig(c0*M_PI, c1*M_PI, 1); fesetround(FE_UPWARD);
  J one = mk(1, 1), r[3]; for (int k = 0; k < 3; k++) r[k] = Sqrt(one-Sq(y[k]));
  J S[3][3], C[3][3], K[3][3]; K[0][1] = K[1][0] = k12; K[1][2] = K[2][1] = k23; K[0][2] = K[2][0] = k31; J sn[3][3]; sn[0][1] = sn[1][0] = s12; sn[1][2] = sn[2][1] = s23; sn[0][2] = sn[2][0] = s31;
  for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) { J rr = r[i]*r[j]; S[i][j] = rr*sn[i][j]; C[i][j] = cap(y[i]*y[j]+rr*K[i][j], -1, 1); }
  if (L(S[1][2]*y[0]+S[0][2]*y[1]+S[0][1]*y[2]) > 0) return 0;
  for (int i = 0; i < 3; i++) { bool out = true; for (int j = 0; j < 3; j++) if (j != i && !(L(r[i]*y[j]-r[j]*y[i]*K[i][j]) > 0)) out = false; if (out) return 0; }
  double D = 1.6329931618554; for (int i = 0; i < 3; i++) for (int j = 0; j < i; j++) D = max(D, L(Sqrt(2.0*(one-C[i][j])))); { double s = -x.hi[2]; if (s > 0) D = max(D, L((4.0*mk(s, s))/(mk(3, 3)-2.0*mk(Clo, Clo)))); }
  if (L(2.0*mk(Clo, Clo)*mk(D, D)) >= 3+x.hi[2]) return 1;
  // Lemma A: b_ij<=B0 <=> C_ij <= -(1-B0^2)/(1+B0^2)
  double cb = L(-((one-Sq(mk(B0, B0)))/(one+Sq(mk(B0, B0))))); bool sm[3][3]; for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) sm[i][j] = i != j && C[i][j].h <= cb;
  if (sm[1][2]) return 2; for (int i = 0; i < 3; i++) if (sm[i][(i+1)%3] && sm[i][(i+2)%3]) return 2; for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (sm[i][j] && (y[j]-C[i][j]*y[i]).h <= 0) return 2;
  static const int pr[3][3] = {{0, 2, 1}, {1, 2, 0}, {0, 1, 2}}; J St = S[0][1]+S[1][2]+S[0][2];
  for (int t = 0; t < 3; t++) { int i = pr[t][0], j = pr[t][1], k = pr[t][2]; J c = C[i][j]; if (c.h > 0.79) continue; J rho2 = 0.5*(one-c), rho = Sqrt(rho2), b = Sqrt((one+c)/(one-c)); J d = y[i]-y[j], ve = d/(2.0*rho); double vl = max(L(ve), 0.0), vh = min(max(ve.h, ve.n), 1.0); ve = mk(min(vl, 1.0), vh);
    J wm = Sqrt(cap(one-Sq(ve), 0, 1)), su = y[i]+y[j], zw = (-0.5)*su/rho; double g0 = L(mk(Clo, Clo)*mk(max(1.0, L(mk(D, D)/(2.0*rho))), 9)); double e0 = L(mk(g0, g0)+zw);
    Rect A[2]; int nA = 0; J za = mk(-b.h, b.h), zp = mk(0, b.h);
    if (L(wm) > 0.02) { J den = rho*wm; za = cap(zw/wm, -b.h, b.h); zp = cap(0.5*S[i][j]/(rho2*wm), 0, b.h); A[0] = {T3*((y[k]-0.5*su-(C[i][k]-C[j][k])*d/(4.0*rho2))/den), T3*(0.5*St/(rho2*wm))}; A[1] = {T3*za, T3*zp}; nA = 2; }
    int q = crit(ve, wm, za, zp, b.h, e0, A, nA); if (q) return 2+q; }
  return -1; }
static long tot, unset; static double minside = 9;
static bool cover(Box s, long lim) { vector<Box> st(1, s); long t0 = tot; while (!st.empty()) { Box b = st.back(); st.pop_back(); tot++; int q = test(b); if (q >= 0) { cnt[q]++; continue; } int m = 0; double w = 0; for (int k = 0; k < 5; k++) { double u = (b.hi[k]-b.lo[k])*(k < 3 ? 1 : 2.5); if (u > w) { w = u; m = k; } }
    minside = min(minside, w); if (w < 2e-4 || tot-t0 > lim) { unset++; printf("UNSETTLED %.6f %.6f %.6f %.6f %.6f\n", b.lo[0], b.lo[1], b.lo[2], b.lo[3], b.lo[4]); return false; } double mid = (b.lo[m]+b.hi[m])/2; Box c = b; c.hi[m] = mid; b.lo[m] = mid; st.push_back(b); st.push_back(c); } return true; }
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "rb"); if (!f || fread(U, 8, 91*NK, f)+fread(MS, 8, NK, f) != size_t(92*NK)) return 2; fclose(f); Clo = 0.597082517;
  for (int i = 0; i <= 90; i++) { double a = i*M_PI/180; nS[i] = i == 0 ? mk(0, 0) : mk(sin(a)-1e-15, min(sin(a)+1e-15, 1.0)); nC[i] = i == 90 ? mk(0, 0) : mk(cos(a)-1e-15, min(cos(a)+1e-15, 1.0)); }
  double h = M_PI/NG; for (int k = 0; k <= 2*NG; k++) { double a = k*h/2; gc[k] = k == NG ? mk(0, 0) : k == 2*NG ? mk(-1, -1) : k == 0 ? mk(1, 1) : mk(cos(a)-1e-15, cos(a)+1e-15); gs[k] = (k == 0 || k == 2*NG) ? mk(0, 0) : k == NG ? mk(1, 1) : mk(sin(a)-1e-15, sin(a)+1e-15); }
  for (int k = 0; k < 4*NG+3; k++) { double a = k*h/2; sd[k] = k == 0 ? mk(0, 0) : mk(sin(a)-2e-15, sin(a)+2e-15); }
  hlo = h*(1-1e-15); hhi = h*(1+1e-15); icosh = 1/cos(h/2)*(1+1e-15); fesetround(FE_UPWARD); isin1 = inv(nS[1]); T3 = Sqrt(mk(1, 1)/mk(3, 3));
  clock_t t0 = clock(); double tl = atof(argv[3]); long nd = 0, nok = 0;
  if (argv[2][0] == 's') { // boxes of sample.txt (written by an instrumented copy of cover.cpp; angles are converted to multiples of pi and enlarged by 1e-13)
    FILE *g = fopen(argv[4], "r"); int why; double v[10]; vector<pair<int, vector<double>>> all; while (fscanf(g, "%d %la %la %la %la %la %la %la %la %la %la", &why, v, v+1, v+2, v+3, v+4, v+5, v+6, v+7, v+8, v+9) == 11) all.push_back({why, vector<double>(v, v+10)}); long by[5] = {0}, one = 0;
    for (auto &q : all) { if (double(clock()-t0)/CLOCKS_PER_SEC > tl) break; Box b; for (int k = 0; k < 5; k++) { b.lo[k] = q.second[2*k]; b.hi[k] = q.second[2*k+1]; if (k > 2) { b.lo[k] = max(0.0, floor((b.lo[k]/M_PI-1e-13)*0x1p44)*0x1p-44); b.hi[k] = min(1.0, ceil((b.hi[k]/M_PI+1e-13)*0x1p44)*0x1p-44); } } long t1 = tot; nd++; by[q.first]++; if (cover(b, 200000)) { nok++; one += tot-t1 == 1; } }
    printf("sample: %ld boxes of cover.cpp taken (outside %ld, Minkowski-Radon %ld, Lemma A %ld, no window %ld, P<N %ld); settled by the independent program: %ld, of these %ld without bisection\n", nd, by[0], by[1], by[2], by[3], by[4], nok, one); }
  else if (argv[2][0] == 'q') { // one of the 32768 subdomains, given by five digits 0..7
    double lo[5] = {-0.824, -0.824, -0.824, 0, 0}, w[5] = {1.824, 1.824, 0.824, 1, 1}; Box b; for (int k = 0; k < 5; k++) { int q = atoi(argv[4+k]); b.lo[k] = lo[k]+w[k]*(q*0.125); b.hi[k] = q == 7 ? (k == 2 ? 0 : 1) : lo[k]+w[k]*((q+1)*0.125); if (k < 3) b.lo[k] = nextafter(b.lo[k], -9); }
    printf("subdomain [%.4f,%.4f]x[%.4f,%.4f]x[%.4f,%.4f]x[%.4f,%.4f]x[%.4f,%.4f] (angles in units of pi), %d cells: %s\n", b.lo[0], b.hi[0], b.lo[1], b.hi[1], b.lo[2], b.hi[2], b.lo[3], b.hi[3], b.lo[4], b.hi[4], NG, cover(b, 100000000L) ? "settled" : "NOT settled"); }
  else { // random subcollection of the 2^15 boxes of the domain [-.824,1]^2 x [-.824,0] x [0,pi]^2, three bisections in every coordinate
    unsigned seed = atoi(argv[4]); vector<int> id(32768); for (int i = 0; i < 32768; i++) id[i] = i; for (int i = 32767; i > 0; i--) { seed = seed*1664525u+1013904223u; swap(id[i], id[(seed >> 8)%(i+1)]); }
    double lo[5] = {-0.824, -0.824, -0.824, 0, 0}, w[5] = {1.824, 1.824, 0.824, 1, 1}; long triv = 0;
    for (int i : id) { if (double(clock()-t0)/CLOCKS_PER_SEC > tl) break; Box b; int z = i; for (int k = 0; k < 5; k++) { int q = z&7; z >>= 3; b.lo[k] = lo[k]+w[k]*(q*0.125); b.hi[k] = q == 7 ? (k == 2 ? 0 : 1) : lo[k]+w[k]*((q+1)*0.125); if (k == 0 || k == 1 || k == 2) b.lo[k] = nextafter(b.lo[k], -9); } nd++; long t1 = tot; if (cover(b, 100000000L)) { nok++; triv += tot-t1 == 1; } }
    printf("random subdomains: %ld of 32768 processed, settled %ld (%ld at once)\n", nd, nok, triv); }
  printf("boxes %ld, unsettled %ld; outside %ld, Minkowski-Radon %ld, Lemma A %ld, no window %ld, P<N %ld; largest P/N %.4f, smallest side %.2g, time %.0f s\n", tot, unset, cnt[0], cnt[1], cnt[2], cnt[3], cnt[4], worst, minside, double(clock()-t0)/CLOCKS_PER_SEC);
  return unset ? 1 : 0; }
