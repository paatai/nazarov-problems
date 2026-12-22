// Curated by Paata Ivanisvili
// Paper audit 1: own verification of Proposition 6.1 (inequalities (6.3)) in ball arithmetic (Arb, 100 bits).  Differences to anc/verify_point.cpp:
//  * the formulas (4.5)-(4.7) are not used.  G and L are taken from the definitions (4.2), (4.3), with G = a k(rho,a^2,b^2) in the total derivatives;
//    the division by X is made numerically, and at X = 0 by a power series in X;
//  * a cell is [r0,r1] x [x0,x1]; the values at its four corners are used.  Bilinear interpolation in (rho,X): g = sum w_c g_c + error,
//    |error| <= dr^2/8 sup|g_rr| + dX^2/8 sup|g_XX|, and ( . )^- is convex;
//  * for all directions: q(w) = l1 q(w_o)+l2 q(w_{o+1}) - (tr/2)(l1+l2-1), l1,l2 >= 0, 1 <= l1+l2 <= 1/cos(D), D = distance of the directions.
// g = (G(X)-G(0))/X, so g_XX = int_0^1 t^2 G_XXX(tX)dt, |g_XX| <= sup|G_XXX|/3 and |g_rr| <= sup|G_rrX|, sup over [0,X].
// ./own_point h N M NW split rb xb [first last]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <cstring>
#include <map>
#include <string>
#include <vector>
#include <array>
#include <algorithm>
#include <flint/flint.h>
#include <flint/arb.h>
using std::vector; using std::max; using std::min; using std::string;
static const slong PR = 100;
struct A { arb_t v; A() { arb_init(v); } A(double d) { arb_init(v); arb_set_d(v, d); } A(const A &o) { arb_init(v); arb_set(v, o.v); } A(A &&o) { arb_init(v); arb_swap(v, o.v); } ~A() { arb_clear(v); }
  A &operator=(const A &o) { arb_set(v, o.v); return *this; } A &operator=(A &&o) { arb_swap(v, o.v); return *this; } };
static A operator+(const A &a, const A &b) { A r; arb_add(r.v, a.v, b.v, PR); return r; }
static A operator-(const A &a, const A &b) { A r; arb_sub(r.v, a.v, b.v, PR); return r; }
static A operator-(const A &a) { A r; arb_neg(r.v, a.v); return r; }
static A operator*(const A &a, const A &b) { A r; arb_mul(r.v, a.v, b.v, PR); return r; }
static A operator/(const A &a, const A &b) { A r; arb_div(r.v, a.v, b.v, PR); return r; }
static A operator*(double d, const A &b) { A r; arb_mul(r.v, A(d).v, b.v, PR); return r; }
static A Sin(const A &a) { A r; arb_sin(r.v, a.v, PR); return r; }
static A Cos(const A &a) { A r; arb_cos(r.v, a.v, PR); return r; }
static A Log(const A &a) { A r; arb_log(r.v, a.v, PR); return r; }
static A Sqrt(const A &a) { A r; arb_sqrt(r.v, a.v, PR); return r; }
static A Sinh(const A &a) { A r; arb_sinh(r.v, a.v, PR); return r; }
static A Hull(const A &a, const A &b) { A r; arb_union(r.v, a.v, b.v, PR); return r; }
static double up(const A &a) { if (!arb_is_finite(a.v)) { printf("not finite\n"); exit(1); } arf_t t; arf_init(t); arb_get_ubound_arf(t, a.v, PR); double d = arf_get_d(t, ARF_RND_CEIL); arf_clear(t); return d; }
static double lo(const A &a) { return -up(-a); }
static double mg(const A &a) { return max(up(a), up(-a)); }
static bool zero(const A &a) { return arb_is_zero(a.v); }
// ---- numbers with a derivative in psi; power series in (rho,X) with the exponents of the list IX
struct D { A v, p; };
static D operator*(const D &a, const D &b) { D r; r.v = a.v*b.v; if (!zero(b.p)) r.p = a.v*b.p; if (!zero(a.p)) r.p = r.p+a.p*b.v; return r; }
static const int NJ = 8; static const int IX[NJ][2] = {{0,0},{0,1},{0,2},{0,3},{1,0},{1,1},{2,0},{2,1}}; static vector<std::array<int,3>> TR;
struct J { D c[NJ]; };
static bool zero(const D &a) { return zero(a.v) && zero(a.p); }
static J operator+(const J &a, const J &b) { J r; for (int k = 0; k < NJ; k++) { r.c[k].v = a.c[k].v+b.c[k].v; r.c[k].p = a.c[k].p+b.c[k].p; } return r; }
static J operator-(const J &a, const J &b) { J r; for (int k = 0; k < NJ; k++) { r.c[k].v = a.c[k].v-b.c[k].v; r.c[k].p = a.c[k].p-b.c[k].p; } return r; }
static J operator*(double d, const J &b) { J r; for (int k = 0; k < NJ; k++) { r.c[k].v = d*b.c[k].v; r.c[k].p = d*b.c[k].p; } return r; }
static J operator*(const J &a, const J &b) { J r; for (auto &t : TR) if (!zero(a.c[t[0]]) && !zero(b.c[t[1]])) { D q = a.c[t[0]]*b.c[t[1]]; r.c[t[2]].v = r.c[t[2]].v+q.v; r.c[t[2]].p = r.c[t[2]].p+q.p; } return r; }
static J Inv(const J &a) { J b; A i = A(1)/a.c[0].v; b.c[0].v = i; b.c[0].p = -(a.c[0].p*i*i); for (int k = 1; k < NJ; k++) { D s; for (auto &t : TR) if (t[2] == k && t[0] != 0) { D q = a.c[t[0]]*b.c[t[1]]; s.v = s.v+q.v; s.p = s.p+q.p; } D m; m.v = -b.c[0].v; m.p = -b.c[0].p; b.c[k] = s*m; } return b; }
static J Root(const J &a) { J b; b.c[0].v = Sqrt(a.c[0].v); b.c[0].p = a.c[0].p/(2.0*b.c[0].v); D h; h.v = A(1)/(2.0*b.c[0].v); h.p = -(2.0*b.c[0].p*h.v*h.v);
  for (int k = 1; k < NJ; k++) { D s = a.c[k]; for (auto &t : TR) if (t[2] == k && t[0] != 0 && t[1] != 0) { D q = b.c[t[0]]*b.c[t[1]]; s.v = s.v-q.v; s.p = s.p-q.p; } b.c[k] = s*h; } return b; }
static A Inv(const A &a) { return A(1)/a; } static A Root(const A &a) { return Sqrt(a); }
// ---- majorants on a strip: bound of |f| and of |df/dX|; rounding mode upward
struct Mj { double v = 0, d = 0; };
static Mj operator+(const Mj &a, const Mj &b) { return Mj{a.v+b.v, a.d+b.d}; } static Mj operator-(const Mj &a, const Mj &b) { return a+b; }
static Mj operator*(const Mj &a, const Mj &b) { return Mj{a.v*b.v, a.v*b.d+a.d*b.v}; } static Mj operator*(double c, const Mj &b) { return Mj{fabs(c)*b.v, fabs(c)*b.d}; }
static void cst(A &r, const A &a) { r = a; } static void cst(J &r, const A &a) { r = J(); r.c[0].v = a; } static void cst(Mj &r, const A &a) { r = Mj{mg(a), 0}; }
template <class S> S C(const A &a) { S r; cst(r, a); return r; } template <class S> S C(double a) { return C<S>(A(a)); }

typedef vector<A> Po;
static Po dP(const Po &a) { Po b; for (size_t k = 1; k < a.size(); k++) b.push_back(double(k)*a[k]); if (b.empty()) b.push_back(A(0)); return b; }
static Po mP(const Po &a, const Po &b) { Po c(a.size()+b.size()-1); for (size_t i = 0; i < a.size(); i++) for (size_t j = 0; j < b.size(); j++) c[i+j] = c[i+j]+a[i]*b[j]; return c; }
static Po aP(const Po &a, double t, const Po &b) { Po c(max(a.size(), b.size())); for (size_t i = 0; i < a.size(); i++) c[i] = a[i]; for (size_t i = 0; i < b.size(); i++) c[i] = c[i]+t*b[i]; return c; }
template <class S> S ev(const Po &a, const S &T) { S r = C<S>(a.back()); for (int k = (int)a.size()-2; k >= 0; k--) r = r*T+C<S>(a[k]); return r; }
static std::map<string, Po> Z; static A c2; static Po u0, w0, nu0;
// G of (4.2): coefficients of 1, Q_11, Q_22, 2Q_12, det Q, without the terms 2F[(1+X)tr Q-Q(v,v)] and -2F det Q.  s = (1+a^2)^(1/2), i = 1/s
template <class S> void fields(const S &rho, const S &X, const S &C2, const S &S2, const S &SC, const S &s, const S &i, S *o) {
  S T = rho-C<S>(1), U = X*C2, V = X*S2, W = X*SC, one = C<S>(1), i3 = i*i*i, i5 = i3*i*i;                        // U = a^2, V = b^2, W = -ab
  auto P = [&](const char *n) { return ev<S>(Z[n], T); }; auto Q = [&](const char *n) { return ev<S>(dP(Z[n]), T); };
  S q1 = P("h01")+P("h11")*i+P("h31")*i3, q2 = P("h02")+P("h12")*i+P("h32")*i3, h1 = P("h1"), h3 = P("h3");
  S k = h1*(i-one)+h3*(i3-one)+V*q1+V*V*q2-rho;
  S kU = (-0.5)*(h1*i3+V*(P("h11")*i3+V*(P("h12")*i3)))-1.5*(h3*i5+V*(P("h31")*i5+V*(P("h32")*i5)));
  S kV = q1+2.0*(V*q2);
  S ky = rho*(Q("h1")*(i-one)+Q("h3")*(i3-one)+V*(Q("h01")+Q("h11")*i+Q("h31")*i3)+V*V*(Q("h02")+Q("h12")*i+Q("h32")*i3)-one);
  S F = P("F"), F1 = rho*Q("F"), F2 = rho*(Q("F")+rho*ev<S>(dP(dP(Z["F"])), T)), Ga = k+2.0*(U*kU);
  o[0] = C<S>(c2)*(rho*s-one)-rho*V*(2.0*one+3.0*U)*i+U*ky+Ga*(one+U)+2.0*(U*V*kV)+(F2+3.0*F1)*U*V-F1*U-2.0*F;
  S tt = C<S>(0)-rho*(one+V)*i3-Ga, nt = W*(2.0*kV+4.0*F1-2.0*(rho*(i+i3))), nn = F1*U;
  o[1] = tt*C2-nt*SC+nn*S2; o[2] = tt*S2+nt*SC+nn*C2; o[3] = tt*SC+0.5*(nt*(C2-S2))-nn*SC; o[4] = rho*i3; }
// the rest of L of (4.3): coefficients of 1, Q_11, Q_22, det Q;  io = 1/(1+X), ir = (1+X)^(-1/2)
template <class S> void rest(const S &rho, const S &X, const S &io, const S &ir, S *o) {
  S T = rho-C<S>(1), one = C<S>(1), P[3] = {X*io, X*io*X*io, one-ir}, PX[3] = {io*io, 2.0*(X*io*io*io), 0.5*(io*ir)};
  S f = ev<S>(u0, T), fy = ev<S>(dP(u0), T), fX = C<S>(0), t = ev<S>(w0, T), ty = ev<S>(dP(w0), T), tX = C<S>(0), F = ev<S>(Z["F"], T);
  const char *n1[3] = {"phi1", "phi2", "phi3"}, *n2[3] = {"th1", "th2", "th3"};
  for (int j = 0; j < 3; j++) { S a = ev<S>(Z[n1[j]], T), b = ev<S>(Z[n2[j]], T); f = f+a*P[j]; fX = fX+a*PX[j]; fy = fy+ev<S>(dP(Z[n1[j]]), T)*P[j]; t = t+b*P[j]; tX = tX+b*PX[j]; ty = ty+ev<S>(dP(Z[n2[j]]), T)*P[j]; }
  fy = rho*fy; ty = rho*ty;
  o[0] = X*fy+2.0*(fX*(X+X*X))+f*(2.0*one+X)-F*(2.0*rho-one)*X;
  o[1] = 2.0*(F*T)-2.0*(fX*X)-f+t;
  o[2] = 2.0*(F*T*(one+X))+F*rho*X-f+X*(2.0*t+ty+2.0*((one+X)*tX))+t;
  o[3] = C<S>(0)-2.0*(F*T)-2.0*(t+X*tX); }

static vector<vector<string>> rows(const char *fn) { vector<vector<string>> r; FILE *f = fopen(fn, "r"); if (!f) { printf("no file %s\n", fn); exit(1); } char ln[600]; while (fgets(ln, 600, f)) { if (ln[0] == '#') continue; vector<string> w; for (char *t = strtok(ln, " \t\n"); t; t = strtok(nullptr, " \t\n")) w.push_back(t); if (!w.empty()) r.push_back(w); } fclose(f); return r; }

int main(int ac, char **av) {
  double h = atof(av[1]); int N = atoi(av[2]), M = atoi(av[3]), NW = atoi(av[4]), split = atoi(av[5]), rb = atoi(av[6]), xb = atoi(av[7]); string dir = "../anc/";
  for (int i = 0; i < NJ; i++) for (int j = 0; j < NJ; j++) for (int k = 0; k < NJ; k++) if (IX[i][0]+IX[j][0] == IX[k][0] && IX[i][1]+IX[j][1] == IX[k][1]) TR.push_back({i, j, k});
  A PI; arb_const_pi(PI.v, PR); A M0 = Sqrt(PI*PI/A(4)-A(1)), H0 = A(577)/A(1000), i2pi = A(1)/(2.0*PI);
  for (const char *n : {"h1","h3","h01","h02","h11","h12","h31","h32","F","nud","nuq","phi1","phi2","phi3","th1","th2","th3"}) Z[n] = Po(1);
  A t0; for (auto &w : rows((dir+"certificate.txt").c_str())) { string s = w[0]; A v = A(atof(w[1].c_str()))/A(4194304.0); size_t u = s.find('_'); if (s == "t0") t0 = v; else if (s == "c2") c2 = v; else { int k = atoi(s.c_str()+u+1); string n = s.substr(0, u); if (!Z.count(n)) { printf("name %s\n", n.c_str()); return 1; } while ((int)Z[n].size() <= k) Z[n].push_back(A(0)); Z[n][k] = v; } }
  Po X1{A(0), A(1)}, X2{A(0), A(0), A(1)}; w0 = aP(aP(mP(Po{A(1), A(1)}, X1), -2, mP(Z["F"], X1)), -1, mP(Z["nud"], X2)); for (auto &a : w0) a = 0.5*a; u0 = aP(aP(w0, 2, mP(Z["F"], X1)), -0.5, mP(Z["nuq"], X2)); nu0 = aP(aP(Po{c2}, -1, Z["nud"]), -1, Z["nuq"]);
  if (up(t0) != 0.001953125 || lo(t0) != 0.001953125) return 1;
  // ---- intervals of rho, bounds of x
  struct Iv { double r0, r1, c, l, k, mu, xm; }; vector<Iv> R; { auto a = rows((dir+"lower_table.txt").c_str()), b = rows((dir+"mu_table.txt").c_str()); if (a.size() != b.size()) return 1; for (size_t i = 0; i < a.size(); i++) R.push_back(Iv{atof(a[i][0].c_str()), atof(a[i][1].c_str()), atof(a[i][2].c_str()), atof(a[i][3].c_str()), atof(a[i][4].c_str()), atof(b[i][0].c_str()), 0}); }
  if (!arb_le(A(R[0].r0).v, H0.v) || !arb_ge(A(R.back().r1).v, M0.v)) { printf("cover\n"); return 1; } for (size_t i = 0; i+1 < R.size(); i++) if (R[i].r1 != R[i+1].r0) { printf("gap\n"); return 1; }
  double xmx = 0; for (auto &q : R) { A d(q.r0), hd = Sqrt(PI*PI/A(4)-d*d), t = PI/(2.0*hd), H = H0; double a = 0, b = 1.5707; for (int k = 0; k < 50; k++) { double m = 0.5*(a+b); if (arb_le((A(m)+Cos(A(m))).v, t.v)) a = m; else b = m; }
    if (a > 0) { A m = hd*Sin(A(a)), io = A(1)/Sqrt(A(1)/(d*d)+A(1)/(m*m)); if (arb_gt(io.v, H.v)) H = io; } q.xm = up(Sqrt(A(q.r1)*A(q.r1)/(H*H)-A(1))); if (!(q.mu > 0)) return 1; xmx = max(xmx, q.xm); }
  int first = ac > 8 ? atoi(av[8]) : 0, last = ac > 9 ? atoi(av[9]) : (int)R.size()-1; int K = ceil(xmx/h)+1; while (K%xb) K++;
  // ---- nodes psi_j = j pi/N (0<=j<=N/2), phi_i = i pi/(2M) (0<=i<=M); matrices for |D| of the interpolating polynomial and for its coefficients
  int H = N/2; vector<A> nC2, nS2, nSC; for (int j = 0; j <= H; j++) { A c = j == H ? A(0) : Cos(PI*A(j)/A(N)), s = Sin(PI*A(j)/A(N)); nC2.push_back(c*c); nS2.push_back(s*s); nSC.push_back(s*c); }
  vector<A> cq(2*M*N), sq(2*M*N); { int L = 2*M*N; for (int q = 0; q < L; q++) { cq[q] = Cos(PI*A(2*q)/A(L)); sq[q] = Sin(PI*A(2*q)/A(L)); } }   // angles 2 pi q/(2MN)
  auto ang = [&](int m, int j) { return (long)m*j*2*M%(2*M*N); }; auto angp = [&](int m, int i) { return (long)m*i*N%(2*M*N); };                       // 2 m psi_j = 2 pi mj/N ; 2 m phi_i = pi m i/M
  arb_ptr KE = _arb_vec_init((M+1)*(H+1)), KO = _arb_vec_init((M+1)*(H+1)), CE = _arb_vec_init(H*(H+1)), CO = _arb_vec_init(H*(H+1));
  for (int m = 1; m < H; m++) for (int j = 0; j <= H; j++) { double w = (j == 0 || j == H) ? 1 : 2; A e = A(2*w)/A(N)*cq[ang(m, j)], o = A(2*w)/A(N)*sq[ang(m, j)]; arb_set(CE+m*(H+1)+j, e.v); arb_set(CO+m*(H+1)+j, o.v);
    for (int i = 0; i <= M; i++) { arb_addmul(KE+i*(H+1)+j, (2.0*m*e).v, cq[angp(m, i)].v, PR); arb_addmul(KO+i*(H+1)+j, (2.0*m*o).v, sq[angp(m, i)].v, PR); } }
  // ---- discretization error: |g^_m| <= Maj q^|m| on the strip cosh(2 Im psi) <= 1.34, where Re(1+X cos^2) >= 1/2 for X <= 2.94
  double eP, eM; { fesetround(FE_UPWARD); double Kc = 1.17, i = sqrt(2.0)*(1+1e-15), X = 2.94*(1+1e-15); Mj r{1.2115, 0}, x{X, 1}, k{Kc, 0}, s{sqrt(1+X*Kc), 0.5*i*Kc}, ii{i, 0.5*i*i*i*Kc}, o[5]; fields<Mj>(r, x, k, k, k, s, ii, o); double Mm = 0; for (int q = 0; q < 5; q++) Mm = max(Mm, o[q].d); fesetround(FE_TONEAREST);
    A q = A(1)/(A(134)/A(100)+Sqrt(A(134)*A(134)/A(10000)-A(1))), qH, qN; arb_pow_ui(qH.v, q.v, H, PR); arb_pow_ui(qN.v, q.v, N, PR); eP = up(A(8)*A(Mm)*qH*(A(H)/(A(1)-q)+q/((A(1)-q)*(A(1)-q)))); eM = up(A(2)*A(Mm)*qN/(A(1)-qN)); printf("# majorant of |dG/dX| on the strip %.3g, errors of the discretization: |D|g %.2e, mean %.2e\n", Mm, eP, eM); }
  // ---- bounds of the second derivatives on blocks of rb intervals and xb steps in x
  int nR = (R.size()+rb-1)/rb, nX = K/xb; const int NB = 32; struct Bd { double X[5], r[5], sX[4], sr[4]; }; vector<vector<Bd>> BD(nR, vector<Bd>(nX));
  for (int a = first/rb; a <= last/rb; a++) { double r0 = R[a*rb].r0, r1 = R[min((int)R.size(), (a+1)*rb)-1].r1, xt = 0; for (int i = a*rb; i < min((int)R.size(), (a+1)*rb); i++) xt = max(xt, R[i].xm); vector<vector<double>> m(NB, vector<double>(18, 0));
    for (int b = 0; b < nX; b++) { if (b*xb*h > xt+h) { BD[a][b] = BD[a][b-1]; continue; } J rho, X; rho.c[0].v = Hull(A(r0), A(r1)); rho.c[4].v = A(1); X.c[0].v = Hull(A(b*xb*h)*A(b*xb*h), A((b+1)*xb*h)*A((b+1)*xb*h)); X.c[1].v = A(1); J one = C<J>(1), io = Inv(one+X), ir = Root(io), L[4]; rest<J>(rho, X, io, ir, L); J T = rho-one;
      for (int z = 0; z < NB; z++) { A p0 = PI*A(z)/A(2*NB), p1 = PI*A(z+1)/A(2*NB), c = Hull(Cos(p0), Cos(p1)), s = Hull(Sin(p0), Sin(p1)); J C2, S2, SC, o[5]; C2.c[0].v = c*c; S2.c[0].v = s*s; SC.c[0].v = s*c; C2.c[0].p = -(2.0*(s*c)); S2.c[0].p = 2.0*(s*c); SC.c[0].p = c*c-s*s;
        J is = Inv(one+X*C2), i = Root(is), sr = Root(one+X*C2); fields<J>(rho, X, C2, S2, SC, sr, i, o); const int g[4] = {0, 1, 2, 4};
        for (int q = 0; q < 5; q++) { m[z][q] = max(m[z][q], 2*mg(o[q].c[3].p)); m[z][5+q] = max(m[z][5+q], 2*mg(o[q].c[7].p)); }
        for (int q = 0; q < 4; q++) { J t = L[q]+T*o[g[q]]; m[z][10+q] = max(m[z][10+q], 2*mg(t.c[3].v)); m[z][14+q] = max(m[z][14+q], 2*mg(t.c[7].v)); } }
      Bd &B = BD[a][b]; for (int q = 0; q < 5; q++) { A x(0), y(0); for (int z = 0; z < NB; z++) { x = x+A(m[z][q])*A(m[z][q]); y = y+A(m[z][5+q])*A(m[z][5+q]); } B.X[q] = up(Sqrt(x*PI/A(NB))); B.r[q] = up(Sqrt(y*PI/A(NB))); } for (int q = 0; q < 4; q++) { A x(0), y(0); for (int z = 0; z < NB; z++) { x = x+A(m[z][10+q]); y = y+A(m[z][14+q]); } B.sX[q] = up(x/A(NB)); B.sr[q] = up(y/A(NB)); } } }
  { double m[4] = {0, 0, 0, 0}; for (auto &v : BD) for (auto &b : v) { for (double t : b.X) m[0] = max(m[0], t); for (double t : b.r) m[1] = max(m[1], t); for (double t : b.sX) m[2] = max(m[2], t); for (double t : b.sr) m[3] = max(m[3], t); } printf("# second derivatives: L2-norms of d_psi g_XX <= %.3g, d_psi g_rr <= %.3g; scalar parts %.3g, %.3g\n", m[0], m[1], m[2], m[3]); fflush(stdout); }
  // ---- values at a corner
  struct Co { double Sl[4], Su[4]; vector<double> P; double P2[5]; };                              // P: for q=0..4, i=0..M upper bound of -P and upper bound of P
  auto corner = [&](double r, int k) { Co o; A rho(r), T = rho-A(1), one(1), g[5][1000]; A Lq[4]; A X = A(k*h)*A(k*h);
    if (k > 0) { A io = Inv(one+X), ir = Sqrt(io), L[4], L0[4], G0[5]; rest<A>(rho, X, io, ir, L); rest<A>(rho, A(0), one, one, L0); fields<A>(rho, A(0), one, A(0), A(0), one, one, G0);
      for (int j = 0; j <= H; j++) { A s = Sqrt(one+X*nC2[j]), G[5]; fields<A>(rho, X, nC2[j], nS2[j], nSC[j], s, Inv(s), G); for (int q = 0; q < 5; q++) g[q][j] = (G[q]-G0[q])/X; } for (int q = 0; q < 4; q++) Lq[q] = (L[q]-L0[q])/X; }
    else { J rh = C<J>(rho), x; x.c[1].v = A(1); J on = C<J>(1), io = Inv(on+x), ir = Root(io), L[4]; rest<J>(rh, x, io, ir, L); for (int q = 0; q < 4; q++) Lq[q] = L[q].c[1].v;
      for (int j = 0; j <= H; j++) { J c = C<J>(nC2[j]), s2 = C<J>(nS2[j]), sc = C<J>(nSC[j]), is = Inv(on+x*c), i = Root(is), s = Root(on+x*c), G[5]; fields<J>(rh, x, c, s2, sc, s, i, G); for (int q = 0; q < 5; q++) g[q][j] = G[q].c[1].v; } }
    const int gi[4] = {0, 1, 2, 4}; for (int q = 0; q < 4; q++) { A m = g[gi[q]][0]+g[gi[q]][H]; for (int j = 1; j < H; j++) m = m+2.0*g[gi[q]][j]; m = m/A(N); A e(0); arb_set_d(e.v, eM); arb_add_error(m.v, e.v); A S = Lq[q]+T*m; o.Sl[q] = lo(S); o.Su[q] = up(S); }
    o.P.assign(5*(M+1)*2, 0); for (int q = 0; q < 5; q++) { arb_ptr KK = q == 3 ? KO : KE, CC = q == 3 ? CO : CE; static arb_ptr gv = nullptr; if (!gv) gv = _arb_vec_init(H+1); for (int j = 0; j <= H; j++) arb_set(gv+j, g[q][j].v); A t;
      for (int i = 0; i <= M; i++) { arb_dot(t.v, nullptr, 0, KK+i*(H+1), 1, gv, 1, H+1, PR); o.P[2*(q*(M+1)+i)] = up(-t); o.P[2*(q*(M+1)+i)+1] = up(t); }
      A s(0); for (int m = 1; m < H; m++) { arb_dot(t.v, nullptr, 0, CC+m*(H+1), 1, gv, 1, H+1, PR); s = s+A(8.0*m*m*m)*A(mg(t)); } o.P2[q] = up(s); } return o; };
  // ---- directions omega_o = o pi/(2(NW-1)), 0<=o<NW
  struct Dir { double cl, cu, sl, su, tl, tu; }; vector<Dir> W; for (int o = 0; o < NW; o++) { A t = PI*A(o)/A(2*(NW-1)), c = o == NW-1 ? A(0) : Cos(t), s = Sin(t), c2_ = c*c, s2_ = s*s, t2 = 2.0*s*c; W.push_back(Dir{lo(c2_), up(c2_), lo(s2_), up(s2_), max(0.0, lo(t2)), up(t2)}); }
  double cD = up(A(1)/Cos(PI/A(2*(NW-1)))), cD1 = up(A(1)/Cos(PI/A(2*(NW-1)))-A(1));
  A wA = PI/A(2*M); double w = up(wA), w12 = up(wA*wA/A(12)), w8 = up(wA*wA/A(8)), I2 = up(i2pi); vector<double> cph; for (int i = 0; i <= M; i++) cph.push_back(i == M ? 0.0 : lo(Cos(PI*A(i)/A(2*M))));
  const double da = 1.0/1024; int NA = ceil(xmx/da)+2; long cells = 0, bad = 0; double m0 = 1e9, m1 = 1e9, m2 = 1e9;
  vector<Co> prev; double prevr = -1;
  for (int ii = first; ii <= last; ii++) { const Iv &q = R[ii]; int nk = ceil(q.xm/h*(1-1e-15)); while (!(nk*h >= q.xm)) nk++; if (!arb_le((A(nk*h)*A(nk*h)).v, (A(294)/A(100)).v)) { printf("X > 2.94\n"); return 1; } int kmax = nk; if (ii+1 <= last) { int t = ceil(R[ii+1].xm/h)+1; kmax = max(kmax, t); } kmax = min(kmax, K);
    // log D(mu,a) from below at a = n da: power series and left sums (the integrand increases)
    vector<double> LD; { vector<A> Wm{PI, A(2)}; for (int m = 2; m < 44; m++) Wm.push_back(Wm[m-2]*A(m-1)/A(m)); A mu(q.mu), Dd(0), c = mu; for (int m = 0; m < 42; m++) { Dd = Dd+c*Wm[m+1]; c = c*mu/A(m+1); } LD.push_back(lo(Log(Dd))); const int sub = 2; for (int n = 1; n < NA; n++) { for (int t = 0; t < sub; t++) { A z = A(da)*(A(n-1)+A(t)/A(sub)); Dd = Dd+A(2*da/sub)*Sinh(mu*z/Sqrt(A(1)+z*z)); } LD.push_back(lo(Log(Dd))); } }
    for (int sp = 0; sp < split; sp++) { double r0 = sp == 0 ? q.r0 : q.r0+(q.r1-q.r0)*sp/split, r1 = sp == split-1 ? q.r1 : q.r0+(q.r1-q.r0)*(sp+1)/split; vector<Co> A0, A1; if (prevr == r0 && (int)prev.size() > nk) A0 = std::move(prev); else for (int k = 0; k <= nk; k++) A0.push_back(corner(r0, k)); for (int k = 0; k <= (sp == split-1 ? kmax : nk); k++) A1.push_back(corner(r1, k));
      vector<double> DT[2]; for (int e = 0; e < 2; e++) { A r(e ? r1 : r0), b = A(q.mu)*PI-A(q.l)-A(q.k)*(r-A(q.c)); for (int n = 0; n < NA; n++) DT[e].push_back(max(0.0, up(b-2.0*r*A(LD[n])))); }
      A Tb = Hull(A(r0), A(r1))-A(1); double v0 = lo(ev<A>(nu0, Tb)), vd = lo(ev<A>(Z["nud"], Tb)), vq = lo(ev<A>(Z["nuq"], Tb)); if (!(v0 >= 0 && vd >= 0 && vq >= 0)) { printf("nu < 0\n"); return 1; } double T2 = (r0 <= 1 && r1 >= 1) ? 0 : lo(r0 > 1 ? (A(r0)-A(1))*(A(r0)-A(1)) : (A(1)-A(r1))*(A(1)-A(r1))); A dr = A(r1)-A(r0); double er = up(dr*dr/A(8)); double wc0 = 1e9, wc1 = 1e9, wc2 = 1e9; long bad0 = bad;
      for (int k = 0; k < nk; k++) { cells++; A Xa = A(k*h)*A(k*h), Xb = A((k+1)*h)*A((k+1)*h), dX = Xb-Xa; double eX = up(dX*dX/A(8)); A iX = A(1)/Xb; double n0 = lo(A(v0)*A(T2)*iX), nd_ = lo(A(vd)*A(T2)*iX), nq = lo(A(0.5*vq)*A(T2)*iX); const Bd &B = BD[ii/rb][k/xb]; const Co *c[2][2] = {{&A0[k], &A0[k+1]}, {&A1[k], &A1[k+1]}};
        fesetround(FE_UPWARD); vector<double> dl[2]; double n2 = 0, dmx = 0; for (int e = 0; e < 2; e++) dl[e].resize(M); vector<double> dd(M); for (int i = 0; i < M; i++) { double a = -((-(k*h*(1-1e-15)))*(cph[i+1]*(1-1e-15))); int n = max(0, min(NA-1, (int)floor(a/da*(1-1e-13)))); for (int e = 0; e < 2; e++) dl[e][i] = DT[e][n]; dd[i] = fabs(dl[0][i]-dl[1][i])*(1+1e-15); double t = max(dl[0][i], dl[1][i]); n2 += t*t; dmx = max(dmx, t); }
        double nd = sqrt(2*w*n2)*(1+1e-15), eD = eP*dmx; double E[5], cr[5]; for (int g = 0; g < 5; g++) { E[g] = I2*nd*(er*B.r[g]+eX*B.X[g]); cr[g] = 0; for (int x = 0; x < 2; x++) { double s = 0; const double *p0 = &c[0][x]->P[2*g*(M+1)], *p1 = &c[1][x]->P[2*g*(M+1)]; double pp = w8*(c[0][x]->P2[g]+c[1][x]->P2[g]), last_ = 0; for (int i = 0; i <= M; i++) { double t = max(p0[2*i]+p1[2*i+1], p1[2*i]+p0[2*i+1]); if (i) s += dd[i-1]*(max(t, last_)+pp); last_ = t; } cr[g] = max(cr[g], 0.25*I2*2*w*s); } }
        double es[4]; for (int g = 0; g < 4; g++) es[g] = er*B.sr[g]+eX*B.sX[g];
        // upper bound of (1/2 pi) int_0^pi P^- delta at a corner for P = P_g (even)
        double hi0 = -1e9, hi2 = -1e9, tr = -1e9; vector<double> hw(NW, -1e9);
        for (int e = 0; e < 2; e++) for (int x = 0; x < 2; x++) { const Co &Q = *c[e][x]; const vector<double> &d = dl[e]; for (int g : {0, 4}) { const double *p = &Q.P[2*g*(M+1)]; double s = 0, pp = w12*Q.P2[g]; for (int i = 0; i < M; i++) s += d[i]*(0.5*(max(0.0, p[2*i])+max(0.0, p[2*i+2]))+pp); double v = 2*w*I2*s-Q.Sl[g ? 3 : 0]; if (g) hi2 = max(hi2, v); else hi0 = max(hi0, v); }
          const double *a = &Q.P[2*(M+1)], *b = &Q.P[4*(M+1)], *f = &Q.P[6*(M+1)]; { double s = 0, pp = w8*(Q.P2[1]+Q.P2[2]); double l = 0; for (int i = 0; i <= M; i++) { double t = max(a[2*i]+b[2*i], a[2*i+1]+b[2*i+1]); if (i) s += d[i-1]*(max(t, l)+pp); l = t; } tr = max(tr, Q.Su[1]+Q.Su[2]+2*w*I2*s); }
          for (int o = 0; o < NW; o++) { const Dir &D_ = W[o]; auto mu = [](double l, double u, double y) { return max(l*y, u*y); }; double s = 0, pp = 2*w12*(D_.cu*Q.P2[1]+D_.su*Q.P2[2]+D_.tu*Q.P2[3]), l = 0; for (int i = 0; i <= M; i++) { double z = mu(D_.cl, D_.cu, a[2*i])+mu(D_.sl, D_.su, b[2*i]), t = max(0.0, z+mu(D_.tl, D_.tu, f[2*i]))+max(0.0, z+mu(D_.tl, D_.tu, f[2*i+1])); if (i) s += d[i-1]*(0.5*(t+l)+pp); l = t; }
            double v = w*I2*s+mu(D_.cl, D_.cu, -Q.Sl[1])+mu(D_.sl, D_.su, -Q.Sl[2]); hw[o] = max(hw[o], v); } }
        double f0 = hi0+E[0]+es[0]+cr[0]+eD-n0, f2 = hi2+E[4]+es[3]+cr[4]+eD-nd_, f1 = -1e9; for (int o = 0; o < NW; o++) { const Dir &D_ = W[o]; f1 = max(f1, hw[o]+D_.cu*(E[1]+es[1]+cr[1])+D_.su*(E[2]+es[2]+cr[2])+D_.tu*(E[3]+cr[3])+eD); }
        double tm = 0.5*(tr+E[1]+E[2]+es[1]+es[2]+cr[1]+cr[2])+eD; f1 = max(f1, f1*cD)+max(0.0, tm)*cD1-nq;       // f0, f1, f2: upper bounds of minus the left sides of (6.3)
        fesetround(FE_TONEAREST); wc0 = min(wc0, -f0); wc1 = min(wc1, -f1); wc2 = min(wc2, -f2); if (!(f0 <= -0.001953125 && f1 <= 0 && f2 <= 0)) { bad++; if (bad <= 12) printf("NOT ACCEPTED rho [%.6f,%.6f] x [%.4f,%.4f]: %.5f %.5f %.5f (E %.5f %.5f es %.5f cr %.5f)\n", r0, r1, k*h, (k+1)*h, -f0, -f1, -f2, E[0], E[1], es[0], cr[0]); } }
      m0 = min(m0, wc0); m1 = min(m1, wc1); m2 = min(m2, wc2); if (ii%10 == 0 || ii == last || bad > bad0) { printf("%d rho [%.5f,%.5f] x <= %.4f: %.5f %.5f %.5f%s\n", ii, r0, r1, q.xm, wc0, wc1, wc2, bad > bad0 ? "  NOT ACCEPTED" : ""); fflush(stdout); } prev = std::move(A1); prevr = r1; } }
  printf("%s: intervals %d-%d of 0-%d, cells %ld, not accepted %ld; smallest lower bounds %.5f (needed 2^-9) %.5f %.5f\n", bad ? "NOT VERIFIED" : "VERIFIED", first, last, (int)R.size()-1, cells, bad, m0, m1, m2); return bad ? 2 : 0; }
