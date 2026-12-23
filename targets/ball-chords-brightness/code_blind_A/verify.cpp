// Compile: g++ -O2 -march=native -frounding-math -ffp-contract=off -std=c++17 -o verify verify.cpp
// Rigorous verification of the certificates in certificates.txt (interval arithmetic with outward rounding, branch and bound,
// mean value form with first derivatives by automatic differentiation).  Notation: see blind_reconstruction_A.md, sections 4-7.
// Usage: verify certificates.txt
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
#include <string>
#pragma STDC FENV_ACCESS ON
// ---------- intervals: n = -lower bound, h = upper bound, all operations with rounding upward ----------
struct I { double n, h; I() : n(0), h(0) {} I(double a) : n(-a), h(a) {} I(double lo, double hi) : n(-lo), h(hi) {} double lo() const { return -n; } double hi() const { return h; } };
static inline I raw(double n, double h) { I r; r.n = n; r.h = h; return r; }
static inline I operator+(I a, I b) { return raw(a.n+b.n, a.h+b.h); }
static inline I operator-(I a, I b) { return raw(a.n+b.h, a.h+b.n); }
static inline I operator-(I a) { return raw(a.h, a.n); }
static inline double mx(double a, double b) { return a > b ? a : b; }
static inline I operator*(I a, I b) {
    if (!(std::fabs(a.n) < INFINITY && std::fabs(a.h) < INFINITY && std::fabs(b.n) < INFINITY && std::fabs(b.h) < INFINITY)) return raw(INFINITY, INFINITY);   // no NaN can be lost
    double al = -a.n, bl = -b.n;                       // al<=x<=a.h
    double h = mx(mx(al*bl, al*b.h), mx(a.h*bl, a.h*b.h));
    double n = mx(mx(a.n*bl, a.n*b.h), mx((-a.h)*bl, (-a.h)*b.h));
    return raw(n, h);
}
static inline I inv(I a) { if (!(a.lo() > 0)) return raw(INFINITY, INFINITY); return raw((-1.0)/a.h, 1.0/a.lo()); }   // only for positive intervals
static inline I operator/(I a, I b) { return a*inv(b); }
static inline I sq(I a) { double l = a.lo(), u = a.h; if (l >= 0) return raw((-l)*l, u*u); if (u <= 0) return raw((-u)*u, l*l); return raw(0, mx(l*l, u*u)); }
static inline I sqrtI(I a) { double l = a.lo(); if (l < 0) l = 0; double s = std::sqrt(l); s = s > 0 ? std::nextafter(s, 0.0) : 0; double u = a.h < 0 ? 0 : std::sqrt(a.h); return I(s, u); }
static inline I meet(I a, I b) { return raw(std::min(a.n, b.n), std::min(a.h, b.h)); }
// ---------- first order automatic differentiation, 3 variables ----------
struct D { I v, g[3]; D() {} D(double a) : v(a) {} D(I a) : v(a) {} };
static inline D var(I x, int i) { D r(x); r.g[i] = I(1.0); return r; }
static inline D operator+(const D&a, const D&b) { D r(a.v+b.v); for (int i = 0; i < 3; i++) r.g[i] = a.g[i]+b.g[i]; return r; }
static inline D operator-(const D&a, const D&b) { D r(a.v-b.v); for (int i = 0; i < 3; i++) r.g[i] = a.g[i]-b.g[i]; return r; }
static inline D operator*(const D&a, const D&b) { D r(a.v*b.v); for (int i = 0; i < 3; i++) r.g[i] = a.g[i]*b.v+a.v*b.g[i]; return r; }
static inline D inv(const D&a) { D r(inv(a.v)); I m = -sq(r.v); for (int i = 0; i < 3; i++) r.g[i] = m*a.g[i]; return r; }
static inline D operator/(const D&a, const D&b) { return a*inv(b); }
static inline D sq(const D&a) { D r(sq(a.v)); I m = I(2.0)*a.v; for (int i = 0; i < 3; i++) r.g[i] = m*a.g[i]; return r; }
static inline D sqrtI(const D&a) { D r(sqrtI(a.v)); I m = inv(I(2.0)*r.v); for (int i = 0; i < 3; i++) r.g[i] = m*a.g[i]; return r; }
struct Box { I x[3]; int depth; };
// ---------- data of one certificate ----------
struct Cert { int kind, nl, N; double c1, c2, M, s, L; std::vector<double> lam, X, sg, kp; };
static const double PI_LO = 3.141592653589793, PI_HI = 3.1415926535897936;
template<class T> struct Geo { T Rp, Rm, Qp2, Qm2, Qp, Qm, r, hp, hm; };       // hp, hm: h (claim 1), h^2 (claim 2)
template<class T> static Geo<T> geo(int kind, const T&p, const T&g) {
    Geo<T> G; T one(1.0); G.Rp = one+p; G.Rm = one-p; T g2 = sq(g); G.Qp2 = sq(G.Rp)+g2; G.Qm2 = sq(G.Rm)+g2; G.Qp = sqrtI(G.Qp2); G.Qm = sqrtI(G.Qm2);
    G.r = one+T(kind == 1 ? 2.0 : 3.0)*g2/(G.Rp*G.Rm);
    if (kind == 1) { G.hp = sq(G.Rp)/G.Qp; G.hm = sq(G.Rm)/G.Qm; } else { G.hp = G.Rp*sq(G.Rp)/G.Qp2; G.hm = G.Rm*sq(G.Rm)/G.Qm2; }
    return G;
}
static I cform(const D&f, I fc, const Box&b, const double*mid) { I r = fc; for (int i = 0; i < 3; i++) r = r+f.g[i]*(b.x[i]-I(mid[i])); return meet(r, f.v); }
// ---------- step 1: f <= lam*h^kind + X_lam ----------
struct S1 { D fp, fm, sum, obj; };
template<class T> static void step1(const Cert&C, int j, const T&p, const T&g, const T&x, T&fp, T&fm, T&sum, T&obj, T&hp, T&hm) {
    Geo<T> G = geo(C.kind, p, g); T one(1.0), lam(C.lam[j]); fp = sq(G.Qp2)/(G.r*sq(one+x)); fm = sq(G.Qm2)/(G.r*sq(one-x));
    if (C.kind == 2) { fp = fp/G.Rp; fm = fm/G.Rm; }
    I S = I(2.0)*I(C.c2)-I(2.0)*I(C.lam[j]); hp = G.hp; hm = G.hm;
    sum = T(S)-(fp+fm-lam*(G.hp+G.hm));                // feasible iff sum >= 0
    obj = T(S)-fp+lam*G.hp-T(C.X[j]);                  // to prove: obj <= 0
}
static long nbox; static const long MAXBOX = 60000000;
static bool split(std::vector<Box>&st, Box b, const double*scale) {
    int k = 0; double w = -1; for (int i = 0; i < 3; i++) { double z = (b.x[i].hi()-b.x[i].lo())/scale[i]; if (z > w) { w = z; k = i; } }
    if (b.depth > 90) return false; double m = 0.5*(b.x[k].lo()+b.x[k].hi()); Box a = b; a.x[k] = I(b.x[k].lo(), m); b.x[k] = I(m, b.x[k].hi()); a.depth++; b.depth++; st.push_back(a); st.push_back(b); return true;
}
static bool verify1(const Cert&C, int j) {
    double eps = std::sqrt(C.c2-1), scale[3] = {eps, std::min(1.0, C.kind == 1 ? eps : std::sqrt(eps)), eps};
    std::vector<Box> st; double gm;
    // gamma <= rho^2/h <= (1+M)^2/(1-M) (claim 1), g^2 <= a^3/h^2 <= (1+m)^3/(1-m) (claim 2)
    gm = C.kind == 1 ? (1+C.M)*(1+C.M)/(1-C.M)*1.0001 : std::sqrt((1+C.M)*(1+C.M)*(1+C.M)/(1-C.M))*1.0001;
    Box b0; b0.x[0] = I(-C.M, C.M); b0.x[1] = I(0, gm); b0.x[2] = I(-1, 1); b0.depth = 0; st.push_back(b0); I hmin = I(1.0)-I(C.M); long cnt = 0;
    while (!st.empty()) {
        Box b = st.back(); st.pop_back(); nbox++; if (++cnt > MAXBOX) return false;
        double mid[3]; for (int i = 0; i < 3; i++) mid[i] = 0.5*(b.x[i].lo()+b.x[i].hi());
        Geo<I> H = geo(C.kind, b.x[0], b.x[1]); if (H.hp.hi() < hmin.lo() || H.hm.hi() < hmin.lo()) continue;
        if (b.x[2].hi() >= 1 || b.x[2].lo() <= -1) {       // near |x|=1: f_+- > 2c by the natural extension
            I den = H.r*sq(I(1.0)+b.x[2]), num = sq(H.Qp2); if (C.kind == 2) den = den*H.Rp; if ((num-I(2.0)*I(C.c2)*den).lo() > 0) continue;
            den = H.r*sq(I(1.0)-b.x[2]); num = sq(H.Qm2); if (C.kind == 2) den = den*H.Rm; if ((num-I(2.0)*I(C.c2)*den).lo() > 0) continue;
            if (!split(st, b, scale)) return false; continue;
        }
        D fp, fm, sum, obj, hp, hm; step1<D>(C, j, var(b.x[0], 0), var(b.x[1], 1), var(b.x[2], 2), fp, fm, sum, obj, hp, hm);
        if (sum.v.hi() < 0 || obj.v.hi() <= 0 || fp.v.lo() > 2*C.c2 || fm.v.lo() > 2*C.c2) continue;
        I cfp, cfm, csum, cobj, chp, chm; step1<I>(C, j, I(mid[0]), I(mid[1]), I(mid[2]), cfp, cfm, csum, cobj, chp, chm);
        if (cform(sum, csum, b, mid).hi() < 0 || cform(obj, cobj, b, mid).hi() <= 0) continue;
        double a = 0, d = 0; for (int i = 0; i < 3; i++) { double z = scale[i]; double u = .5*(obj.g[i].lo()+obj.g[i].hi())*z, v = .5*(sum.g[i].lo()+sum.g[i].hi())*z; a += u*u; d += v*v; }
        double mu = d > 0 ? std::sqrt(a/d) : 0; if (std::isfinite(mu) && mu > 0) {  // feasible points: sum >= 0, hence obj <= obj + mu*sum
            D q = obj+D(mu)*sum; if (cform(q, cobj+I(mu)*csum, b, mid).hi() <= 0) continue; }
        if (!split(st, b, scale)) return false;
    }
    return true;
}
// ---------- step 2: pointwise inequality G <= 0 ----------
template<class T> struct G2 { T G, G1, Gg, con, hm; };         // G = p*G1 + g^2*Gg (only used in the first element)
template<class T> static void step2(const Cert&C, int k, int jm, int jp, const T&p, const T&g, const T&s, const I&nd0, const I&ds, const I&dk, G2<T>&o) {
    Geo<T> A = geo(C.kind, p, g); T one(1.0), two(2.0), g2 = sq(g); I twoc = I(2.0)*I(C.c2);
    T Fm = jm < 0 ? T(twoc) : T(C.lam[jm])*A.hm+T(C.X[jm]), Fp = jp < 0 ? T(twoc) : T(C.lam[jp])*A.hp+T(C.X[jp]);
    T sg = T(I(C.sg[k]))+T(ds)*(p-T(nd0)), kp = T(I(C.kp[k]))+T(dk)*(p-T(nd0)), Am, Ap, a, e2, br, pp;
    if (C.kind == 1) { Am = sq(A.Qm2)/Fm; Ap = sq(A.Qp2)/Fp; a = sq(A.Rm)*A.Qm2/Fm; e2 = A.Rp/(A.Qp+A.Rp)+A.Rm/(A.Qm+A.Rm); }
    else { Am = sq(A.Qm2)/(A.Rm*Fm); Ap = sq(A.Qp2)/(A.Rp*Fp); a = A.Qm2*A.Rm/Fm; e2 = one/(A.Qp+A.Rp)+one/(A.Qm+A.Rm); }
    br = (T(C.kind == 1 ? 2.0 : 1.0))*(A.Rm-(a/s+s)/two)/A.Qm;
    o.con = two*A.r-Am/s-Ap/(two-s);                        // feasible iff con >= 0
    T kg2 = T(sq(dk)*I(C.kind == 1 ? 1.0 : 4.0))*g2;         // (kappa' |grad|)^2
    T root = sqrtI(one+two*kg2), L(C.L), S(C.s);
    T e0 = C.kind == 1 ? two*sq(p) : T(0.0);
    T gg = L*e2-T(ds)/A.Qm+T(I(2.0)*sq(dk)*I(C.kind == 1 ? 1.0 : 4.0))/(root+one);
    o.G = L*e0+g2*gg+sg*br-two*S*kp; o.Gg = gg; o.G1 = (C.kind == 1 ? L*two*p : T(0.0))+T(ds)*br-T(I(2.0)*I(C.s)*dk); o.hm = A.hm;
}
static bool verify2(const Cert&C) {
    double eps = std::sqrt(C.c2-1), scale[3] = {eps, std::min(1.0, C.kind == 1 ? eps : eps), std::min(1.0, eps)}; I hmin = I(1.0)-I(C.M);
    double gm = C.kind == 1 ? 1/(1-C.M)*1.0001 : 1/std::sqrt(1-C.M)*1.0001;      // gamma <= rho_-^2/h_- <= 1/(1-M);  g^2 <= a'^3/h_-^2 <= 1/(1-m)
    for (int k = 0; k < C.N; k++) {
        double n0 = C.M*k/C.N, n1 = C.M*(k+1)/C.N; if (k == 0) n0 = 0; if (k == C.N-1) n1 = C.M;
        I h = I(n1)-I(n0), ds = (I(C.sg[k+1])-I(C.sg[k]))/h, dk = (I(C.kp[k+1])-I(C.kp[k]))/h;
        std::vector<Box> st; Box b0; b0.x[0] = I(n0, n1); b0.x[1] = I(0, gm); b0.x[2] = I(0, 2); b0.depth = 0; st.push_back(b0); long cnt = 0;
        while (!st.empty()) {
            Box b = st.back(); st.pop_back(); nbox++; if (++cnt > MAXBOX) return false;
            double mid[3]; for (int i = 0; i < 3; i++) mid[i] = 0.5*(b.x[i].lo()+b.x[i].hi());
            Geo<I> H = geo(C.kind, I(mid[0]), I(mid[1])); int jm = -1, jp = -1; double vm = 2*C.c2, vp = 2*C.c2;
            for (int j = 0; j < C.nl; j++) { double y = C.lam[j]*H.hm.hi()+C.X[j]; if (y < vm) { vm = y; jm = j; } y = C.lam[j]*H.hp.hi()+C.X[j]; if (y < vp) { vp = y; jp = j; } }
            if (b.x[2].lo() <= 0 || b.x[2].hi() >= 2) {    // ends of the range of s: 2 r s(2-s) >= Am(2-s)+Ap s fails
                Geo<I> A = geo(C.kind, b.x[0], b.x[1]); if (A.hm.hi() < hmin.lo()) continue;
                I tc = I(2.0)*I(C.c2), Fm = jm < 0 ? tc : I(C.lam[jm])*A.hm+I(C.X[jm]), Fp = jp < 0 ? tc : I(C.lam[jp])*A.hp+I(C.X[jp]);
                if (Fm.lo() > 0 && Fp.lo() > 0) { I Am = sq(A.Qm2)/Fm, Ap = sq(A.Qp2)/Fp; if (C.kind == 2) { Am = Am/A.Rm; Ap = Ap/A.Rp; }
                    I s = b.x[2], t = I(2.0)-s; if (t.lo() < 0) t = I(0, t.hi()); if ((Am*t+Ap*s-I(2.0)*A.r*s*t).lo() > 0) continue; }
                if (!split(st, b, scale)) return false; continue;
            }
            G2<D> d; step2<D>(C, k, jm, jp, var(b.x[0], 0), var(b.x[1], 1), var(b.x[2], 2), I(n0), ds, dk, d);
            if (d.hm.v.hi() < hmin.lo() || d.con.v.hi() < 0 || d.G.v.hi() <= 0) continue;
            G2<I> c; step2<I>(C, k, jm, jp, I(mid[0]), I(mid[1]), I(mid[2]), I(n0), ds, dk, c);
            if (cform(d.con, c.con, b, mid).hi() < 0 || cform(d.G, c.G, b, mid).hi() <= 0) continue;
            if (k == 0) { I a1 = cform(d.G1, c.G1, b, mid), a2 = cform(d.Gg, c.Gg, b, mid); if (((b.x[0]*I(a1.hi()))+(sq(b.x[1])*I(a2.hi()))).hi() <= 0) continue; }
            double a = 0, q = 0; for (int i = 0; i < 3; i++) { double z = scale[i]; double u = .5*(d.G.g[i].lo()+d.G.g[i].hi())*z, v = .5*(d.con.g[i].lo()+d.con.g[i].hi())*z; a += u*u; q += v*v; }
            double mu = q > 0 ? std::sqrt(a/q) : 0; if (std::isfinite(mu) && mu > 0) { D w = d.G+D(mu)*d.con; if (cform(w, c.G+I(mu)*c.con, b, mid).hi() <= 0) continue; }
            if (!split(st, b, scale)) return false;
        }
    }
    return true;
}
// ---------- bound of the maximum M, value V(s), final comparison ----------
static double upper_V(double s) {                          // V = 2 pi int_0^1 (1-sqrt(1-y)) du, y = 2 s^2 (1-u)/(1+u), decreasing in u: upper sum
    const int n = 20000; I sum(0.0), s2 = I(2.0)*sq(I(s)); for (int i = 0; i < n; i++) { I u = I((double)i)/I((double)n); I y = s2*(I(1.0)-u)/(I(1.0)+u); I z = I(1.0)-y; if (z.lo() < 0) return INFINITY; sum = sum+y/(I(1.0)+sqrtI(z)); }
    return (I(2.0)*I(PI_LO, PI_HI)*sum/I((double)n)).hi();
}
static I cbrtI(I a) {                                     // cube root of a positive interval, checked by multiplication
    double l = std::cbrt(a.lo())*(1-1e-14), u = std::cbrt(a.hi())*(1+1e-14); I L = I(l)*I(l)*I(l), U = I(u)*I(u)*I(u); if (!(L.hi() <= a.lo() && U.lo() >= a.hi())) { fprintf(stderr, "cbrt\n"); exit(1); } return I(l, u);
}
static bool check_M1(double M, double c) {                // c_min(M) > c or c_proj(M) > c or c > c_up on [M,1]
    I m(M), one(1.0), p = cbrtI(sq(sq(one+m))), q = cbrtI(sq(sq(one-m))), t = p+q; if ((t*sq(t)-I(8.0)*I(c)).lo() > 0) return true;
    I r = (one-m)/I(2.0), y = one-cbrtI(sq(r)); return (I(4.0)*y*sq(y)-I(c)).lo() > 0;
}
static bool check_M2(double m, double c) {                // (sqrt2 - sqrt(1-m))^2 > c, or psi(m) > c-1
    I one(1.0), d = sqrtI(I(2.0))-sqrtI(one-I(m)); if (d.lo() > 0 && (sq(d)-I(c)).lo() > 0) return true;
    // psi: max over (t1,l) of l*w0(t1) - int_{t1}^{pi/2} (sin t - sqrt(sin^2 t - 4 l^2)) dt, with u = cos t:  sin t dt = -du
    double best = 0, bu = 0, bl = 0, umin = std::sqrt(1-m);
    auto val = [&](double u1, double l) { double w0 = 1-(1-m)/(u1*u1), S = 0, T = std::atanh(u1); int n = 200; for (int i = 0; i < n; i++) { double ch = std::cosh(T*(i+.5)/n), y = 4*l*l*ch*ch; S += (y < 1 ? y/(1+std::sqrt(1-y)) : 1)/(ch*ch); } return l*w0-S*T/n; };
    for (int i = 1; i < 120; i++) { double u1 = 1-(1-umin)*std::exp(-0.06*i), lm = .5*std::sqrt(1-u1*u1); for (int j = 0; j <= 120; j++) { double l = lm*std::exp(-0.1*j), v = val(u1, l); if (v > best) { best = v; bu = u1; bl = l; } } }
    if (best <= 0) return false; const int n = 400000; I S(0.0), u1(bu), l2 = I(4.0)*sq(I(bl)); // integrand increasing in u: upper sum
    for (int i = 1; i <= n; i++) { I u = u1*I((double)i)/I((double)n), y = l2/(one-sq(u)); if (y.hi() > 1) return false; S = S+y/(one+sqrtI(one-y)); }
    I w0 = one-(one-I(m))/sq(u1); return (I(bl)*w0-S*u1/I((double)n)-(I(c)-one)).lo() > 0;
}
static I low_proj(double M) { I y = I(1.0)-cbrtI(sq((I(1.0)-I(M))/I(2.0))); return I(4.0)*y*sq(y); }               // claim 1: c >= low_proj(M), increasing
static I up_proj(double M) { I m(M), t = I(2.0)/I(PI_LO, PI_HI); return sq(I(1.0)+m)/I(2.0)+t*(I(1.0)-sq(m)); }      // claim 1: c <= up_proj(M), increasing
static bool check_range() {                              // claim 1: c < 1.84;  claim 2: c <= 1/2+sqrt(1/4+4/pi^2) < 1.3096
    double t[] = {0.783, 0.785, 0.79, 0.80, 0.82, 0.85, 0.90, 1.0}; bool ok = up_proj(t[0]).hi() < 1.84;
    for (int i = 0; i+1 < 8; i++) ok = ok && low_proj(t[i]).lo() > up_proj(t[i+1]).hi();
    I p(PI_LO, PI_HI); return ok && (I(0.5)+sqrtI(I(0.25)+I(4.0)/sq(p))).hi() < 1.3096;
}
int main(int argc, char**argv) {
    std::fesetround(FE_UPWARD); printf("range of c (section 4.7): %s\n", check_range() ? "OK" : "FAILED"); printf("claim 2: M < 0.0212 for c-1 <= 1.17e-5 (section 7.1): %s\n", check_M2(0.0212, 1+1.17e-5) ? "OK" : "FAILED"); FILE*f = fopen(argv[1], "r"); Cert C; double last[3] = {0, 0, 0}; bool all = check_range() && check_M2(0.0212, 1+1.17e-5); double first[3] = {0, 0, 0};
    while (fscanf(f, "%d %lf %lf %lf %lf %lf %d %d", &C.kind, &C.c1, &C.c2, &C.M, &C.s, &C.L, &C.nl, &C.N) == 8) {
        auto rd = [&](std::vector<double>&v, int n) { v.resize(n); for (double&z : v) if (fscanf(f, "%lf", &z) != 1) exit(1); }; rd(C.lam, C.nl); rd(C.X, C.nl); rd(C.sg, C.N+1); rd(C.kp, C.N+1);
        bool ok = C.sg[0] == 0 && C.kp[0] == 0 && C.s > 0 && C.L > 0 && C.M > 0 && C.M < 1 && C.c1 > 1 && C.c1 < C.c2; for (double z : C.sg) ok = ok && z >= 0; for (double z : C.lam) ok = ok && z > 0;
        bool chain = first[C.kind] == 0 || C.c1 <= last[C.kind]; if (first[C.kind] == 0) first[C.kind] = C.c1; last[C.kind] = C.c2;
        bool m = C.kind == 1 ? check_M1(C.M, C.c2) : check_M2(C.M, C.c2); double V = upper_V(C.s); I rat = I(V)/(I(4.0)*I(PI_LO, PI_HI)*I(C.L)*(I(C.c1)-I(1.0))); bool q = rat.hi() < 1;
        nbox = 0; bool a = true; for (int j = 0; j < C.nl; j++) a = a && verify1(C, j); long n1 = nbox; nbox = 0; bool b = a && verify2(C);
        bool good = ok && chain && m && q && a && b; all = all && good;
        printf("claim %d  c-1 in [%.6g, %.6g]  M<%.5f  data %d chain %d M %d  ratio %.4f  step1 %d (%ld boxes)  step2 %d (%ld boxes)  %s\n", C.kind, C.c1-1, C.c2-1, C.M, ok, chain, m, rat.hi(), a, n1, b, nbox, good ? "OK" : "FAILED"); fflush(stdout);
    }
    printf("covered: claim 1: c-1 from %.6g to %.6g, claim 2: c-1 from %.6g to %.6g.  %s\n", first[1]-1, last[1]-1, first[2]-1, last[2]-1, all ? "ALL CERTIFICATES VERIFIED" : "FAILURE");
    return all ? 0 : 1;
}
