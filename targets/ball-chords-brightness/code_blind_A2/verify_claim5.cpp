// Claim 5, dimensions d = 3, 4, 5, 6 (it also runs for larger d): rigorous exclusion of c > 1 for max w >= ((d-1)/(d+1))^2, interval arithmetic with outward rounding.
// Notation of blind_reconstruction_A2.md, section 2.   Compile: g++ -O2 -march=native -frounding-math -ffp-contract=off -std=c++17 -o verify_claim5 verify_claim5.cpp
// usage: verify_claim5 d [number of w-cells] [number of gradient cells]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cfenv>
#include <vector>
#include <algorithm>
struct I { double n, h; I() : n(0), h(0) {} I(double a) : n(-a), h(a) {} I(double lo, double hi) : n(-lo), h(hi) {} double lo() const { return -n; } double hi() const { return h; } };
static inline I raw(double n, double h) { I r; r.n = n; r.h = h; return r; }
static inline I operator+(I a, I b) { return raw(a.n+b.n, a.h+b.h); }
static inline I operator-(I a, I b) { return raw(a.n+b.h, a.h+b.n); }
static inline double mx(double a, double b) { return a > b ? a : b; }
static inline I operator*(I a, I b) {
    if (!(std::fabs(a.n) < INFINITY && std::fabs(a.h) < INFINITY && std::fabs(b.n) < INFINITY && std::fabs(b.h) < INFINITY)) return raw(INFINITY, INFINITY);
    double al = -a.n, bl = -b.n; return raw(mx(mx(a.n*bl, a.n*b.h), mx((-a.h)*bl, (-a.h)*b.h)), mx(mx(al*bl, al*b.h), mx(a.h*bl, a.h*b.h)));
}
static inline I inv(I a) { if (!(a.lo() > 0)) return raw(INFINITY, INFINITY); return raw((-1.0)/a.h, 1.0/a.lo()); }
static inline I operator/(I a, I b) { return a*inv(b); }
static inline I sqrtI(I a) { double l = a.lo(); if (l < 0) l = 0; double s = std::sqrt(l); s = s > 0 ? std::nextafter(s, 0.0) : 0; return I(s, a.h < 0 ? 0 : std::sqrt(a.h)); }
static I powi(I a, int k) { I r(1.0); for (int i = 0; i < k; i++) r = r*a; return r; }
static inline double rup(double x, int k) {               // upper bound of x^(1/k), x >= 0 (checked by multiplication)
    if (x <= 0) return 0; double r = std::pow(x, 1.0/k)*(1+4e-16); for (int t = 0; t < 60; t++) { I p = powi(I(r), k); if (p.lo() >= x) return r; r = r*(1+4e-16); } fprintf(stderr, "root\n"); exit(1);
}
static inline double rlo(double x, int k) { if (x <= 0) return 0; double r = std::pow(x, 1.0/k)*(1-1e-15); for (int t = 0; t < 60; t++) { I p = powi(I(r), k); if (p.hi() <= x) return r; r = r*(1-1e-15); } fprintf(stderr, "root\n"); exit(1); }
static inline I root(I a, int k) { return I(rlo(a.lo(), k), rup(a.hi(), k)); }
static inline I hpow(I a, int k) { I r = powi(a, k/2); return k%2 ? r*sqrtI(a) : r; }      // a^(k/2)
static const I PI(3.141592653589793, 3.1415926535897936);
static int d, m;
static I frac(int a, int b) { return I((double)a)/I((double)b); }
// phi(v) = 1-(1+v)^(-1/m), increasing, upper bound;  Phi(z) = 1-(1+z)^(-m), upper bound
static inline double phi_up(double v) { double r = rup((I(1.0)+I(v)).hi(), m); return (I(1.0)-inv(I(r))).hi(); }
static inline double Phi_up(double z) { return (I(1.0)-inv(powi(I(1.0)+I(z), m))).hi(); }
// ---------- geometric bounds ----------
static I J(int k) { if (k == 0) return I(1.0); if (k == 1) return PI/I(4.0); return frac(k, k+1)*J(k-2); }   // int_0^1 (1-x^2)^{k/2} dx
static I Im() { return J(m-2); }                          // int_0^{pi/2} sin^{m-1}
static bool psi_gt(double M, double t) {                  // psi_d(M) > t ?  (lower bound of c-1, non-decreasing in M)
    double um = std::pow(1-M, 1.0/m), best = -1, bu = 0, bl = 0;
    for (int i = 1; i < 90; i++) { double u1 = 1-(1-um)*std::exp(-0.07*i), t1 = std::acos(u1), S1 = std::pow(std::sin(t1), m-1); for (int j = 0; j < 90; j++) { double l = S1/m*std::exp(-0.09*j), Q = 0; int n = 100;
        for (int k = 0; k < n; k++) { double x = t1+(M_PI/2-t1)*(k+.5)/n, S = std::pow(std::sin(x), m-1), q = m*l/S; q = q > 1 ? 1 : q; Q += S*(1-std::sqrt(1-q*q)); } double v = l*(1-(1-M)/std::pow(u1, m))-Q*(M_PI/2-t1)/n; if (v > best) { best = v; bu = u1; bl = l; } } }
    if (best <= 0) return false; const int n = 20000; I sum(0.0), ml = I((double)m)*I(bl), u1(bu);
    for (int i = 1; i <= n; i++) { I u = u1*I((double)i)/I((double)n), c = I(1.0)-u*u, S = hpow(c, m-1), q = ml/S; if (!(q.hi() < 1)) return false; I q2 = q*q; sum = sum+S*q2/(I(1.0)+sqrtI(I(1.0)-q2))/sqrtI(c); }
    I val = (I(bl)*(I(1.0)-(I(1.0)-I(M))/powi(u1, m))-sum*u1/I((double)n))/Im(); return val.lo() > t;
}
static bool low_gt(double M, double t) {                  // l_d(M)-1 > t ?  l_d(M) = max (2-(1-M)/cos^m)sin^m, non-decreasing in M
    double b = -9, bu = .5; for (int i = 1; i < 2000; i++) { double u = i/2000., v = (2-(1-M)/std::pow(u, m))*std::pow(1-u*u, m/2.); if (v > b) { b = v; bu = u; } }
    I u(bu), v = (I(2.0)-(I(1.0)-I(M))/powi(u, m))*hpow(I(1.0)-u*u, m); return (v-I(1.0)).lo() > t;
}
static double upp(double Ma, double Mb) {                 // upper bound of u_d(M)-1 for M in [Ma,Mb]
    double q = rup(((I(1.0)-I(Ma))/(I(1.0)+I(Ma))).hi(), m); const int n = 400; I s(0.0), full(0.0);
    for (int i = 0; i < n; i++) { I x = I(q)*I((double)i)/I((double)n); s = s+hpow(I(1.0)-x*x, m-1); } s = s*I(q)/I((double)n);
    full = J(m-1);
    return ((I(1.0)+I(Mb))*(I(0.5)+s/(I(2.0)*full))-I(1.0)).hi();
}
static bool M_ok(double Mb, double t1, double t2) {       // no body with c-1 in [t1,t2] has max w >= Mb
    if (low_gt(Mb, t2) || psi_gt(Mb, t2)) return true;
    double a = Mb; for (int i = 0; i < 4000; i++) { double b = a+(1-a)*0.01; if (low_gt(a, t2)) return true; if (b > 1-1e-10 || !(upp(a, b) < t1)) return false; a = b; } return false;
}
static double tau_m_up() {                                // m * mean torsion on the hemisphere = m int_0^1 A^2 (1-x^2)^{-m/2} dx / I_m,  A(x) = int_x^1 (1-s^2)^{(m-2)/2} ds
    const int n = 20000; I A(0.0), S(0.0), h = I(1.0)/I((double)n); for (int i = n-1; i >= 0; i--) { I x0 = I((double)i)/I((double)n), x1 = I((double)(i+1))/I((double)n), c0 = I(1.0)-x0*x0, c1 = I(1.0)-x1*x1; A = A+h*hpow(c0, m-2); // upper sums
        if (i == n-1) S = S+h*PI*PI/I(4.0)*c0*hpow(c0, m-2); else S = S+h*A*A/hpow(c1, m); } return (I((double)m)*S/Im()).hi();
}
// ---------- main step ----------
struct Cell { double q, G4, Hpu, Hmu, Hml, Amu, Bm, g2; int j; };  // see report: q upper, G4*(..) lower, H_+ upper, H_- upper/lower, A_- upper, (A_- - b_-) lower, g^2 lower
static double ratio(double t1, double t2, double M, int N, int Ng, double taum, double*xs0) {
    std::vector<double> x(N+1); double sM = std::atanh(M); for (int i = 0; i <= N; i++) x[i] = std::tanh(sM*(2.0*i-N)/N); x[0] = -M; x[N] = M; x[N/2] = 0; /* uniform in artanh */ std::vector<Cell> C(N*(size_t)Ng); std::vector<char> use(N*(size_t)Ng, 1); I b = I(1.0)-I(M), one(1.0);
    std::vector<double> frk(Ng+1); for (int k = 0; k <= Ng; k++) frk[k] = (double)k/Ng;      // gradient grid; the same product gm*frk[k] ends one cell and starts the next one
    I c2 = frac(d, 2*m*m), c3 = frac(d*(m-1), 6*m*m*m), e2 = frac((m-1)*d*d, m*m), e3 = frac((m-1)*(2*m-1)*d*d*d, 3*m*m*m);
    for (int i = 0; i < N; i++) {
        I w(x[i], x[i+1]), ap = one+w, am = one-w; auto gmax2 = [&](double a) { I r = I(rup((I(a)/b).hi(), m)); return (I(a)*I(a)*(r*r-one)).hi(); }; double gm = std::sqrt(mx(0, std::min(gmax2(ap.hi()), gmax2(am.hi())))); 
        for (int k = 0; k < Ng; k++) {
            double g0 = k ? gm*frk[k] : 0, g1 = k+1 < Ng ? gm*frk[k+1] : gm; Cell&o = C[i*(size_t)Ng+k]; I g(g0, g1), G = g*g; if (G.lo() < 0) G = I(0, G.hi()); I sp = G/(ap*ap), sm = G/(am*am), P = one+sp, Q = one+sm, pr = ap*am;
            I Hp = ap/hpow(P, m), Hm = am/hpow(Q, m); if (Hm.hi() < b.lo() || Hp.hi() < b.lo()) { use[i*(size_t)Ng+k] = 0; continue; }
            // q = ((1+s_-)/(1+s_+))^{d/m+m/2};  A = a(1+s)^{d/m} = a(1+s)(1+s)^{1/m}
            I r = one+G*(I(4.0)*w)/(pr*pr*P); if (r.lo() <= 0) r = Q/P; r = I(mx(r.lo(), (Q/P).lo()), std::min(r.hi(), (Q/P).hi())); I qq = r*root(r, m)*hpow(r, m); I Rp = root(P, m), Rm = root(Q, m), Ap = ap*P*Rp, Am = am*Q*Rm;
            I ip = inv(ap), im = inv(am), ipr = inv(pr), G2 = G*G, G3 = G2*G; I ser = G2*(c2*(powi(ip, 3)+powi(im, 3))+e2*ipr*ipr)-G3*(c3*(powi(ip, 5)+powi(im, 5))+e3*powi(ipr, 3)); I dir = Ap+Am-I(2.0)*root(one+I((double)d)*G*ipr, m);
            double g4 = mx(0, mx(ser.lo(), dir.lo())); I fac = inv(P*Rp*hpow(P, m)); o.q = qq.hi(); o.G4 = (I((double)m)*I(g4)*I(fac.lo())).lo(); o.Hpu = std::min(Hp.hi(), 1+M); o.Hmu = Hm.hi(); o.Hml = mx(Hm.lo(), b.lo()); o.Amu = Am.hi(); o.g2 = G.lo();
            I bs = am*(c2*sm*sm-c3*sm*sm*sm), bd = Am-am-frac(d, m)*G*im; o.Bm = mx(0, mx(bs.lo(), bd.lo())); double xl = (one-Hm).lo(); int j = (int)(std::upper_bound(x.begin(), x.end(), xl)-x.begin())-1; o.j = std::max(0, j); /* x[j] <= 1-H_-, and 1-H_- >= -M always */
        }
    }
    std::vector<double> X(N+1, (one+I(M)).hi()); X[N] = 0; X[N] = (one+I(M)).hi(); double tt = (I(2.0)*I(t2)).hi(), cap = (I(2.0)*(one+I(t2))).hi();
    // X[i] >= ess sup { xi(theta) : w(theta) >= x[i] };  X[N] bounds the values with w = M (cell N-1 contains them)
    for (int it = 0; it < 4000; it++) {
        double next = 0, change = 0; std::vector<double> Y(N+1);
        for (int i = N-1; i >= 0; i--) {
            double best = 0; for (int k = 0; k < Ng; k++) { size_t id = i*(size_t)Ng+k; if (!use[id]) continue; const Cell&o = C[id]; double y = std::min(tt+X[o.j], (I(cap)-I(o.Hml)).hi());
                // H_+ m z <= q*y*psi1(y/H_-) - m G4 H_+/A_+ ,  psi1(v) = m phi(v)/v decreasing
                I v = I(y)/I(o.Hmu); double vl = v.lo(); double p1 = vl > 1e-9 ? std::min(1.0, ((double)m*I(phi_up(vl))/I(vl)).hi()) : 1.0; double E = (I(o.q)*I(y)*I(p1)-I(o.G4)).hi(); if (E <= best) continue;
                double z = (I(E)/(I((double)m)*I(o.Hpu))).hi(), xi = (I(o.Hpu)*I(Phi_up(z))).hi(); if (xi > best) best = xi; }
            next = mx(next, best); Y[i] = std::min(X[i], next); change = mx(change, X[i]-Y[i]); 
        }
        Y[N] = Y[N-1]; X = Y; if (change < 2e-5*X[0]) break;
    }
    if (xs0) { xs0[0] = X[0]; xs0[1] = X[N/2]; xs0[2] = X[N-1]; }
    // step 2: V' = V on the grid points of [0,M], V'' / V' = u_i on the cells
    int i0 = N/2; auto wid = [&](int i) { return (I(x[i+1])-I(x[i])).hi()*(1+1e-12); };
    std::vector<double> La((N-i0)*(size_t)Ng, -1.0);
    for (int i = i0; i < N; i++) for (int k = 0; k < Ng; k++) { size_t id = i*(size_t)Ng+k; if (!use[id]) continue; const Cell&o = C[id]; double y = std::min(tt+X[o.j], (I(cap)-I(o.Hml)).hi()); double v = (I(y)/I(o.Hml)).hi(); La[(i-i0)*(size_t)Ng+k] = (I(o.Amu)*I(phi_up(v))-I(o.Bm)).hi(); }
    auto need = [&](int i) { return inv(sqrtI(one-I(x[i+1])*I(x[i+1]))).hi(); };              // 1/sqrt(1-w^2) on the cell i
    auto test = [&](double Z) {                            // V' linear on each cell: V'(w) = v (1+u (w-x_i));  to check: m (V' L - V'' g^2) <= Z and V' >= 1/sqrt(1-w^2)
        double v = need(i0);
        for (int i = i0; i < N; i++) {
            double dw = wid(i), T = Z/(m*v), u = 0; const double*L = &La[(i-i0)*(size_t)Ng]; const Cell*c = &C[i*(size_t)Ng];
            for (int k = 0; k < Ng; k++) if (L[k] > T) { double e = c[k].g2-dw*L[k]; if (e <= 0) return false; u = mx(u, (L[k]-T)/e*(1+1e-9)); }
            if (i+1 < N) u = mx(u, (need(i+1)/v-1)/dw*(1+1e-9)+1e-12); if (!(u*dw < 5)) return false;
            I vI(v), v1 = vI*(I(1.0)+I(u)*(I(x[i+1])-I(x[i]))), V2 = vI*I(u);                      // rigorous part
            for (int k = 0; k < Ng; k++) if (L[k] > 0 && (I((double)m)*(v1*I(L[k])-V2*I(c[k].g2))).hi() > Z) return false;
            if (i+1 < N) { v = v1.hi(); if (v1.lo() < need(i+1)) return false; }
        }
        return true; };
    double lo = 0, hi = 1; while (!test(hi)) { hi *= 1.5; if (hi > 1e3) return INFINITY; } for (int k = 0; k < 22; k++) { double z = .5*(lo+hi); if (test(z)) hi = z; else lo = z; }
    return (I(taum)*I(hi)*I(hi)/(I(2.0)*I(t1)*I((double)m))).hi();
}
int main(int argc, char**argv) {
    d = atoi(argv[1]); m = d-1; int N = argc > 2 ? atoi(argv[2]) : 1000, Ng = argc > 3 ? atoi(argv[3]) : 240; std::fesetround(FE_UPWARD); double taum = tau_m_up(), Md = ((double)(d-1)/(d+1))*((double)(d-1)/(d+1))*(1-1e-15);
    double top = 0; for (int i = 0; i < 1000; i++) top = mx(top, upp(Md+(1-Md)*i/1000., Md+(1-Md)*(i+1)/1000.*(1+1e-15))); top = top*1.0001; printf("d=%d  tau_m <= %.4f  M_d=%.4f  c-1 <= %.4f for M >= M_d\n", d, taum, Md, top); fflush(stdout);
    double t2 = top; bool ok = true; int cnt = 0;
    while (true) {
        if (psi_gt(Md, t2)) { printf("c-1 <= %.5g implies max w < M_d (report A, section 9).  %s\n", t2, ok ? "COMPLETE" : "FAILED"); return ok ? 0 : 1; }
        bool done = false; for (double rho : {0.5, 0.7, 0.85, 0.93, 0.97}) {
            double t1 = t2*rho, a = Md, b = d <= 6 ? 0.9999 : 1-1e-9; for (int k = 0; k < (d <= 6 ? 14 : 30); k++) { double c = .5*(a+b); if (M_ok(c, t1, t2)) b = c; else a = c; } double M = b; if (!M_ok(M, t1, t2)) continue; double xs0[3], R = ratio(t1, t2, M, N, Ng, taum, xs0);
            printf("  c-1 in [%.5g, %.5g]: max w < %.4f, deficit bound/sqrt(2(c2-1)): %.3f %.3f %.3f, ratio %.4f %s\n", t1, t2, M, xs0[0]/std::sqrt(2*t2), xs0[1]/std::sqrt(2*t2), xs0[2]/std::sqrt(2*t2), R, R < 1 ? "OK" : "-"); fflush(stdout); if (R < 1) { t2 = t1; done = true; cnt++; break; } }
        if (!done) { printf("FAILED\n"); return 1; }
    }
}
