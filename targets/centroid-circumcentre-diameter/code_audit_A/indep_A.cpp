// Curated by Paata Ivanisvili
// Independent program for Lemma A, 0.01<=b<=0.15 (constructor_A.md, Section 6): variables b, v_e in [0,1], alpha=zeta_a/b in [-1,1]; own grid with cells proportional to b
// near phi=0; directed rounding everywhere; the inequality (S) is not used.   g++ -O2 -march=native -frounding-math -ffp-contract=off -DGRID=144 -o indep_A indep_A.cpp
// ./indep_A own_table.bin [factor]        covering, the constant multiplied by the factor
// ./indep_A own_table.bin 1 triples.txt   soundness test (smallest constants of the program; triples.txt is written by check_bodies.py)
#define main main_B
#include "indep.cpp"
#undef main
static double fac = 1;
struct Grid { vector<J> c, s, cm, sm; vector<double> hlo, hhi, ic; };       // nodes phi_k, midpoints, cell lengths, 1/cos(half cell)
static Grid grid(double b0) { Grid G; fesetround(FE_TONEAREST); vector<double> f; double x = 0; while (x < 4.2*b0 && x < 1.2) { f.push_back(x); x += b0*0.1; } while (x < M_PI/2-0.03) { f.push_back(x); x += min(0.04, 0.12*x+0.0); }
  f.push_back(-1); int n1 = (int)ceil((M_PI/2)/0.05); for (int k = 1; k <= n1; k++) f.push_back(k == n1 ? -2 : M_PI/2+k*(M_PI/2)/n1); // -1: pi/2, -2: pi
  auto val = [](double t) { return t == -1 ? M_PI/2 : t == -2 ? M_PI : t; };
  for (size_t k = 0; k < f.size(); k++) { double t = val(f[k]); G.c.push_back(f[k] == -1 ? mk(0, 0) : f[k] == -2 ? mk(-1, -1) : t == 0 ? mk(1, 1) : mk(cos(t)-1e-15, cos(t)+1e-15)); G.s.push_back(f[k] == -1 ? mk(1, 1) : (f[k] == -2 || t == 0) ? mk(0, 0) : mk(sin(t)-1e-15, sin(t)+1e-15));
    if (k+1 < f.size()) { double u = val(f[k+1]), m = (t+u)/2, h = u-t; G.cm.push_back(mk(cos(m)-2e-15, cos(m)+2e-15)); G.sm.push_back(mk(sin(m)-2e-15, sin(m)+2e-15)); G.hlo.push_back(h-3e-15); G.hhi.push_back(h+3e-15); G.ic.push_back(1/cos(h/2)*(1+1e-14)); } }
  fesetround(FE_UPWARD); return G; }
// 0: open, 1: W empty, 2: P<N, 3: no admissible data
static int critA(const Grid &G, J b, J ve, J al) {
  J wm = Sqrt(mk(1, 1)-Sq(ve)); if ((al*wm+b*ve).h < 0) return 3;                              // alpha|w| >= -b|v_e|
  J za = b*al, zp = b*Sqrt(mk(1, 1)-Sq(al)); double v0 = max(L(ve), 0.0), v1 = min(ve.h, 1.0); int NC = G.hlo.size(); static vector<double> E[2], R2[2]; for (int q = 0; q < 2; q++) { E[q].assign(NC, 0); R2[q].assign(NC, 0); }
  J a = mk(v0, v0), bb = mk(v1, v1), wa = Sqrt(mk(1, 1)-Sq(a)), wb = Sqrt(mk(1, 1)-Sq(bb)), den = mk(1, 1)+a*bb+wa*wb, tx = (a+bb)/den, ty = (wa+wb)/den; double w1 = min(wm.h, wa.h), wb1 = min(wb.h, w1);
  double lw = max(L(za*wm), L(-(Sq(b)*ve))), e0 = L(mk(Clo*fac, Clo*fac)+mk(lw, lw)), P = 0; vector<int> wi, ws; // E = M - zeta_a|w| - c_3 with zeta_a|w| >= -b^2|v_e|
  for (int k = 0; k < NC; k++) { J c = {G.c[k+1].n, G.c[k].h}, s = {max(G.s[k].n, G.s[k+1].n), max(G.s[k].h, G.s[k+1].h)}; J x1 = za*c, x2 = zp*s; double ct = c.h;
    for (int q = 0; q < 2; q++) { double kp = min((q ? x1-x2 : x1+x2).h, b.h); int j = col(kp); double M; if (ct > 0) M = max(max(Mup(j, v0, w1*ct), Mup(j, v1, wb1*ct)), Mup(j, tx.h, ty.h*ct)); else M = v1*U[90][j];
      double e = M-e0; E[q][k] = e; if (e >= 0) { R2[q][k] = MS[j]; P += e*MS[j]*G.hhi[k]; wi.push_back(k); ws.push_back(q); } } }
  if (wi.empty()) return 1;
  J aa = T3*za, ap = T3*zp; double ax[4] = {L(aa), L(aa), aa.h, aa.h}, ay[4] = {max(L(ap), 0.0), ap.h, max(L(ap), 0.0), ap.h}; vector<J> X[4]; for (int m = 0; m < 4; m++) for (int e = 0; e <= NC; e++) X[m].push_back(G.c[e]*mk(ay[m], ay[m])-G.s[e]*mk(ax[m], ax[m]));
  double Nmin = 1e300;
  for (size_t z = 0; z < wi.size(); z++) { int k = wi[z], q = ws[z]; J cs[3] = {G.c[k], G.c[k+1], G.cm[k]}, sn[3] = {G.s[k], G.s[k+1], G.sm[k]}; if (q) for (auto &t : sn) t = -t; double iR = 1/sqlo(R2[q][k]), ix[3][4];
    for (int t = 0; t < 3; t++) for (int m = 0; m < 4; m++) { J x = cs[t]*mk(ay[m], ay[m])-sn[t]*mk(ax[m], ax[m]); if (!(L(x) > 0)) return 0; ix[t][m] = 1/L(x); }
    double S = 0; for (int c = q ? 0 : k+1; c < NC; c++) { bool in = true; double Q = 0; for (int e = c; e <= c+1 && in; e++) for (int m = 0; m < 4; m++) { if (!(L(X[m][e]) >= 0)) { in = false; break; } for (int t = 0; t < 3; t++) Q = max(Q, ((G.s[e]*cs[t]-G.c[e]*sn[t]).h+X[m][e].h*iR)*ix[t][m]); }
      if (!in) break; if (E[0][c] >= 0) continue; Q *= G.ic[c]; S += (G.hlo[c]*E[0][c])/(Q*Q); }
    Nmin = min(Nmin, -S); if (!(P < Nmin)) return 0; }
  worst = max(worst, P/Nmin); return 2; }
static long coverA(double b0, double b1, long lim) { // 1 if a box stays open for b in [b0,b1]
  struct Q { double a, b, c, d, e, f; }; Grid G = grid(b0); vector<Q> st(1, Q{b0, b1, 0, 1, -1, 1}); long n = 0; while (!st.empty()) { Q x = st.back(); st.pop_back(); if (++n > lim) return 1; if (critA(G, mk(x.a, x.b), mk(x.c, x.d), mk(x.e, x.f))) continue; double v = x.d-x.c, w = x.f-x.e; if (max(v, w) < 1e-3) return 1; Q y = x; if (v >= w) x.d = y.c = (x.c+x.d)/2; else x.f = y.e = (x.e+x.f)/2; st.push_back(x); st.push_back(y); } return 0; }
// Soundness: the smallest factor F such that the program proves <g,v> < F(c_3/2)|p-q| (Lemma A, given b) or <g,v> < F(c_3/2)D_- (Lemma B, given triple); every true body must have a quotient <= F.
static int factors(const char *file) {
  { double h = M_PI/NG; for (int k = 0; k <= 2*NG; k++) { double a = k*h/2; gc[k] = k == NG ? mk(0, 0) : k == 2*NG ? mk(-1, -1) : k == 0 ? mk(1, 1) : mk(cos(a)-2e-15, cos(a)+2e-15); gs[k] = (k == 0 || k == 2*NG) ? mk(0, 0) : k == NG ? mk(1, 1) : mk(sin(a)-2e-15, sin(a)+2e-15); }
    for (int k = 0; k < 4*NG+3; k++) { double a = k*h/2; sd[k] = k == 0 ? mk(0, 0) : mk(sin(a)-4e-15, sin(a)+4e-15); } hlo = h*(1-2e-15); hhi = h*(1+2e-15); icosh = 1/cos(h/2)*(1+2e-15); } // the grid of indep.cpp
  for (double b : {0.01, 0.02, 0.05, 0.1, 0.1499}) { double lo = 0.5, hi = 1.01; for (int i = 0; i < 11; i++) { fac = (lo+hi)/2; if (coverA(b, b*1.0001, 20000)) lo = fac; else hi = fac; } printf("Lemma A, b=%.4f: smallest factor %.4f\n", b, hi); fflush(stdout); } fac = 1;
  FILE *g = fopen(file, "r"); double y[3], d[2], q, C = Clo, mn = 9, mxf = 0; int n = 0, nA = 0; if (!g) return 0; while (fscanf(g, "%lf %lf %lf %lf %lf %lf", y, y+1, y+2, d, d+1, &q) == 6) { Box b; for (int k = 0; k < 3; k++) { b.lo[k] = y[k]-1e-6; b.hi[k] = y[k]+1e-6; } for (int k = 0; k < 2; k++) { b.lo[3+k] = d[k]/M_PI-1e-6; b.hi[3+k] = d[k]/M_PI+1e-6; }
    if (test(b) == 2) { nA++; continue; } // rule Lemma A: does not depend on the factor
    double lo = 0.2, hi = 1.3; for (int i = 0; i < 14; i++) { Clo = C*(lo+hi)/2; if (test(b) > 0) hi = (lo+hi)/2; else lo = (lo+hi)/2; } n++; mn = min(mn, hi-q); mxf = max(mxf, hi); if (n <= 12 || hi < q) printf("triple %d: largest quotient of a body %.4f, smallest factor of the program %.4f%s\n", n, q, hi, hi < q ? "  CONTRADICTION" : ""); } Clo = C; printf("%d triples (and %d settled by Lemma A), smallest difference (factor - quotient) %.4f, largest factor %.4f\n", n, nA, mn, mxf); return 0; }
int main(int argc, char **argv) {
  if (argc > 2) fac = atof(argv[2]); FILE *f = fopen(argv[1], "rb"); if (!f || fread(U, 8, 91*NK, f)+fread(MS, 8, NK, f) != size_t(92*NK)) return 2; fclose(f); Clo = 0.597082517;
  for (int i = 0; i <= 90; i++) { double a = i*M_PI/180; nS[i] = i == 0 ? mk(0, 0) : mk(sin(a)-1e-15, min(sin(a)+1e-15, 1.0)); nC[i] = i == 90 ? mk(0, 0) : mk(cos(a)-1e-15, min(cos(a)+1e-15, 1.0)); }
  fesetround(FE_UPWARD); isin1 = inv(nS[1]); T3 = Sqrt(mk(1, 1)/mk(3, 3)); if (argc > 3) return factors(argv[3]); long n = 0, ct[4] = {0}, open = 0; double small = 9; clock_t t0 = clock();
  for (double b0 = 0.0099999; b0 < 0.1500001;) { double b1 = b0*1.03; Grid G = grid(b0); struct Q { double a, b, c, d, e, f; }; vector<Q> st(1, Q{b0, b1, 0, 1, -1, 1});
    while (!st.empty()) { Q x = st.back(); st.pop_back(); n++; int r = critA(G, mk(x.a, x.b), mk(x.c, x.d), mk(x.e, x.f)); if (r) { ct[r]++; continue; } double u = (x.b-x.a)/b0*8, v = x.d-x.c, w = x.f-x.e; small = min(small, max(u, max(v, w))); if (max(u, max(v, w)) < 1e-3) { if (open++ < 3) printf("OPEN b=%.5f v_e=%.5f alpha=%.5f\n", x.a, x.c, x.e); if (open > 2000) { b0 = 1; break; } continue; }
      Q y = x; if (u >= v && u >= w) x.b = y.a = (x.a+x.b)/2; else if (v >= w) x.d = y.c = (x.c+x.d)/2; else x.f = y.e = (x.e+x.f)/2; st.push_back(x); st.push_back(y); }
    b0 = min(b0*1.0299999, b1); }
  printf("Lemma A, .01<=b<=.15, constant times %.3f: boxes %ld, W empty %ld, P<N %ld, no admissible data %ld, open %ld; largest P/N %.4f, smallest side %.3g, time %.0f s\n", fac, n, ct[1], ct[2], ct[3], open, worst, small, double(clock()-t0)/CLOCKS_PER_SEC); return open ? 1 : 0; }
