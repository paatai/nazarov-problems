// Curated by Paata Ivanisvili
// Independent check of the tuned tree (n = 2, three forks) in 33-digit arithmetic; not part of the proof.
// F is the function (5.4) of the report under audit: exact integrals (5.2) by Gauss-Legendre quadrature, three different parameters.
// The parameters are found as in Section 7 (ascending curves from a, modified at a wrong side), with non-symmetric angles.
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
typedef __float128 R;
struct C { R x, y; };
static inline C mk(R a, R b) { C c; c.x = a; c.y = b; return c; }
static inline C operator+(C a, C b) { return mk(a.x + b.x, a.y + b.y); }
static inline C operator-(C a, C b) { return mk(a.x - b.x, a.y - b.y); }
static inline C operator*(C a, C b) { return mk(a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x); }
static inline C operator*(R a, C b) { return mk(a * b.x, a * b.y); }
static inline C operator/(C a, C b) { R d = b.x * b.x + b.y * b.y; return mk((a.x * b.x + a.y * b.y) / d, (a.y * b.x - a.x * b.y) / d); }
static inline C cj(C a) { return mk(a.x, -a.y); }
static inline R ab(C a) { return hypotq(a.x, a.y); }
static inline C ex(C a) { R e = expq(a.x), s, c; sincosq(a.y, &s, &c); return mk(e * c, e * s); }
const int NG = 22, MW = 14;
R tn[NG], tw[NG];
void gauss() {
    for (int i = 0; i < NG; i++) {
        R x = cosq(M_PIq * (i + 0.75Q) / (NG + 0.5Q)), dp = 0;
        for (int it = 0; it < 60; it++) {
            R p0 = 1, p1 = x; for (int k = 2; k <= NG; k++) { R p2 = ((2 * k - 1) * x * p1 - (k - 1) * p0) / k; p0 = p1; p1 = p2; }
            dp = NG * (x * p1 - p0) / (x * x - 1); R d = p1 / dp; x -= d; if (fabsq(d) < 1e-33Q) break;
        }
        tn[i] = (1 - x) / 2; tw[i] = 1 / ((1 - x * x) * dp * dp);
    }
}
struct Edge { int j, par, side; R g, lo, el, L, p, h; int K; std::vector<R> W; };
int n; R G, mu; std::vector<R> g_, L_, D_, f_; std::vector<Edge> E; std::vector<R> lam;   // lam[e] for edges of scale >= 1
struct Pert { C c, w; R la; }; std::vector<Pert> pert;                                              // optional perturbation: sum c * exp(la + z conj(w) - |w|^2/2)
void add(int j, int par, int side) {
    Edge e; e.j = j; e.par = par; e.side = side; e.g = g_[j]; e.lo = -3 * g_[j + 1]; e.L = L_[j]; e.el = L_[j] - g_[j]; e.p = L_[j] - 2 * g_[j];
    e.K = (int)ceilq(e.el - e.lo); e.h = (e.el - e.lo) / e.K; e.W.resize(2 * MW * NG);
    for (int m = -MW; m < MW; m++) for (int i = 0; i < NG; i++) { R v = e.h * (m + tn[i]); e.W[(m + MW) * NG + i] = tw[i] * e.h * expq(-v * v / 2) / sqrtq(2 * M_PIq); }
    int id = E.size(); E.push_back(e); lam.push_back(0);
    if (j >= 1) { add(j - 1, id, 1); add(j - 1, id, -1); }
}
C phi(C z) { return (1 / sqrtq(2 * M_PIq)) * ex((R)-0.5Q * (z * z)); }
// Phi(-w) for Re w >= 3 by the continued fraction; no cancellation for large |Im w|
C tail(C w) { int m = (int)(ceil(800.0 / (double)(w.x * w.x))) + 12; C t = w; for (int k = m; k >= 1; k--) t = w + (R)k * (mk(1, 0) / t); return phi(w) / t; }
C bracket(const Edge &e, C z) {
    if (z.x > e.lo + 3 && z.x < e.el - 3) return mk(1, 0) - tail(z - mk(e.lo, 0)) - tail(mk(e.el, 0) - z);
    int k0 = (int)floorq((z.x - e.lo) / e.h + 0.5Q); if (k0 < 0) k0 = 0; if (k0 > e.K) k0 = e.K;
    C eta = z - mk(e.lo + e.h * k0, 0), r[NG]; for (int i = 0; i < NG; i++) r[i] = ex((e.h * tn[i]) * eta);
    C q = ex(e.h * eta), s = mk(0, 0); int m0 = std::max(-MW, -k0), m1 = std::min(MW, e.K - k0);
    if (m1 <= m0) return s;
    C pw = ex((R)m0 * (e.h * eta));
    for (int m = m0; m < m1; m++) { C t = mk(0, 0); const R *w = &e.W[(m + MW) * NG]; for (int i = 0; i < NG; i++) { t.x += w[i] * r[i].x; t.y += w[i] * r[i].y; } s = s + pw * t; pw = pw * q; }
    return ex((R)-0.5Q * (eta * eta)) * s;
}
long nev = 0;
// returns F'/F ; ref (log scale) and the scaled value of F are optional outputs
C logder(C z, R *lev = 0, C *val = 0) {
    nev++; int N = E.size(); static std::vector<C> zz, P, dz, dP, Q; static std::vector<R> b; zz.resize(N); P.resize(N); dz.resize(N); dP.resize(N); Q.resize(N); b.resize(N); R ref = -1e30Q;
    for (int i = 0; i < N; i++) {
        const Edge &e = E[i];
        if (e.par < 0) { zz[i] = z; P[i] = mk(-D_[n], 0); dz[i] = mk(1, 0); dP[i] = mk(0, 0); }
        else {
            const Edge &q = E[e.par]; R s = e.side; C zp = zz[e.par], dp = dz[e.par];
            zz[i] = mk(0, -s) * (zp - mk(q.L, 0)); dz[i] = mk(0, -s) * dp;
            P[i] = P[e.par] + mk(s * lam[e.par] + q.g * q.el + 3 * q.g * q.g - q.L * q.L / 2, -s * 2 * q.g * e.g) + q.L * zp; dP[i] = dP[e.par] + q.L * dp;
        }
        Q[i] = P[i] + (R)0.5Q * (zz[i] * zz[i]) + e.g * zz[i];
        R dx = 0; if (zz[i].x < e.lo) dx = e.lo - zz[i].x; if (zz[i].x > e.el) dx = zz[i].x - e.el;
        b[i] = Q[i].x + zz[i].y * zz[i].y / 2 - dx * dx / 2; if (b[i] > ref) ref = b[i];
    }
    C F = mk(0, 0), D = mk(0, 0);
    for (int i = 0; i < N; i++) if (b[i] > ref - 88) {
        const Edge &e = E[i]; C B = bracket(e, zz[i]), dB = phi(mk(e.lo, 0) - zz[i]) - phi(mk(e.el, 0) - zz[i]), w = ex(Q[i] - mk(ref, 0));
        C a = w * B, d = w * ((dP[i] + (zz[i] + mk(e.g, 0)) * dz[i]) * B + dB * dz[i]);
        if (e.par < 0) { d = (1 / e.p) * (zz[i] * d + a); a = (1 / e.p) * (zz[i] * a); }
        F = F + a; D = D + d;
    }
    for (auto &p : pert) { C u = z * cj(p.w) - mk((p.w.x * p.w.x + p.w.y * p.w.y) / 2 + ref, 0); if (u.x + p.la < -80) continue; C w = p.c * ex(u + mk(p.la, 0)); F = F + w; D = D + cj(p.w) * w; }
    if (lev) *lev = ref; if (val) *val = F;
    return D / F;
}
R sgn = 1;                                                  // +1 ascending, -1 descending
C field(C z) { C v = cj(logder(z)) - z; return sgn * v; }
const int KM = 11;
// one step of the extrapolated midpoint rule (Gragg-Bulirsch-Stoer); returns the error estimate
R TOL = 2e-30Q;
R gbs(C z, C f0, R H, C &out, int &kc) {
    static C A[KM][KM]; R err = 1e30Q;
    for (int k = 0; k < KM; k++) {
        int m = 2 * (k + 1); R h = H / m; C a = z, b = z + h * f0; for (int i = 1; i < m; i++) { C c = a + (2 * h) * field(b); a = b; b = c; }
        A[k][0] = (R)0.5Q * (a + b + h * field(b));
        for (int i = 1; i <= k; i++) { R q = (R)(k + 1) / (k - i + 1); q = q * q; A[k][i] = A[k][i - 1] + (1 / (q - 1)) * (A[k][i - 1] - A[k - 1][i - 1]); }
        if (k >= 1) { err = ab(A[k][k] - A[k][k - 1]); out = A[k][k]; kc = k; if (err < TOL) return err; if (k == 5 && err > 1e-6Q) return 1; }
    }
    return err;
}
struct Line { int e; R x; };                               // the line Re zeta_e = x
C loc(int e, C z) { std::vector<int> path; for (int i = e; E[i].par >= 0; i = E[i].par) path.push_back(i); for (int k = path.size() - 1; k >= 0; k--) { const Edge &c = E[path[k]], &q = E[c.par]; z = mk(0, -(R)c.side) * (z - mk(q.L, 0)); } return z; }
// follow the field from z until the line is crossed (dir = sign of the crossing) ; returns the crossing point; time in tt
C follow(C z, Line ln, int dir, R &tt, R tmax, bool &ok) {
    R H = 0.002Q; tt = 0; ok = true; C zn; int kc = 0; int cnt = 0;
    while (tt < tmax && cnt < 6000) {
        cnt++; C f0 = field(z); R er = gbs(z, f0, H, zn, kc);
        if (!(er < 20 * TOL)) { H = H / 2; if (H < 1e-16Q) { ok = false; return z; } continue; }
        R s0 = dir * (loc(ln.e, z).x - ln.x), s1 = dir * (loc(ln.e, zn).x - ln.x);
        if (s0 < 0 && s1 >= 0) {                            // locate the crossing by Newton iteration in the step length
            R h = H * s0 / (s0 - s1); C w; for (int it = 0; it < 12; it++) { gbs(z, f0, h, w, kc); R d = dir * (loc(ln.e, w).x - ln.x); C v = field(w); C o = loc(ln.e, w + v) - loc(ln.e, w); R st = d / (dir * o.x); h -= st; if (fabsq(st) < 1e-32Q) break; }
            gbs(z, f0, h, w, kc); tt += h; return w;
        }
        z = zn; tt += H; if (kc < 6) H = H * 2; else if (kc < 8) H = H * 1.4Q; else if (kc < 9) H = H * 1.1Q; if (H > 0.4Q) H = 0.4Q;
    }
    ok = false; return z;
}
// saddle near z: Newton with a difference Jacobian; e1 = direction of the negative eigenvalue (towards increasing Re zeta_e)
C saddle(C z, C &es, C &eu, R &ls, R &lu) {
    R s0 = sgn; sgn = 1; R a = 0, b = 0, d = 0;
    for (int it = 0; it < 40; it++) {
        R h = 1e-12Q; C f = field(z), fx = (1 / (2 * h)) * (field(z + mk(h, 0)) - field(z - mk(h, 0))), fy = (1 / (2 * h)) * (field(z + mk(0, h)) - field(z - mk(0, h)));
        a = fx.x; b = (fx.y + fy.x) / 2; d = fy.y; R det = a * d - b * b; C st = mk((d * f.x - b * f.y) / det, (a * f.y - b * f.x) / det); R m = ab(st); if (m > 0.05Q) st = (0.05Q / m) * st; z = z - st; if (m < 1e-31Q) break;
    }
    R tr = (a + d) / 2, r = sqrtq((a - d) * (a - d) / 4 + b * b); ls = tr - r; lu = tr + r; es = mk(b, ls - a); if (ab(es) < 1e-20Q) es = mk(ls - d, b); es = (1 / ab(es)) * es; eu = mk(-es.y, es.x); sgn = s0; return z;
}
void pq(const char *s, R v) { char b[80]; quadmath_snprintf(b, sizeof b, "%.12Qe", v); printf("%s%s", s, b); }
int main(int argc, char **argv) {
    gauss(); n = 2; G = argc > 1 ? atof(argv[1]) : 3; mu = argc > 2 ? atof(argv[2]) : 22; R X1 = 2.5Q;
    for (int j = 0; j <= n + 1; j++) g_.push_back(G * powq(2, (R)j / 10)); f_.assign(n + 1, 0); L_.assign(n + 1, 0); D_.assign(n + 1, 0);
    for (int j = 0; j <= n; j++) { R fm = j >= 2 ? f_[j - 2] : 0; L_[j] = fm + mu * powq(2, 3 * (R)j / 10); f_[j] = fm + L_[j]; D_[j] = (j ? D_[j - 1] : 0) + g_[j] * (L_[j] - g_[j]) + 3 * g_[j] * g_[j]; }
    add(n, -1, 0);                                          // edges: 0 trunk, 1 right child (2,3 its children), 4 left child (5,6)
    printf("G=%.2f mu=%.1f  L=%.2f %.2f %.2f  D=%.1f %.1f %.1f  T1=%.3f T2=%.3f\n", (double)G, (double)mu, (double)L_[0], (double)L_[1], (double)L_[2], (double)D_[0], (double)D_[1], (double)D_[2], (double)((L_[1] - g_[1]) / g_[1]), (double)((L_[2] - g_[2]) / g_[2])); fflush(stdout);
    int fk[3] = {0, 1, 4}; R th[3] = {0.4Q, 1.9Q, -1.1Q}; C S[3], es[3], eu[3]; R ls, lu, Y[3], yt[3]; C cen[3];
    cen[0] = mk(E[0].p, 0); cen[1] = mk(E[0].L, E[1].p); cen[2] = mk(E[0].L, -E[4].p);   // points zeta_e = p_j in the coordinate of the trunk
    C a = mk(1e-3Q, 0); for (int it = 0; it < 50; it++) { C d = mk(1, 0) / logder(a); a = a - d; if (ab(d) < 1e-32Q || ab(a) < 1e-32Q) break; }
    printf("zero a at %.3e %+.3e i\n", (double)a.x, (double)a.y); fflush(stdout);
    C exitsep[2]; bool ok; R t;
    for (int it = 0; it < 14; it++) {
        for (int v = 0; v < 3; v++) {
            int e = fk[v]; C dirx = E[e].par < 0 ? mk(1, 0) : mk(0, (R)E[e].side);   // direction of increasing Re zeta_e
            S[v] = saddle(it ? S[v] : cen[v] + (1.42Q / E[e].g) * dirx, es[v], eu[v], ls, lu); if (es[v].x * dirx.x + es[v].y * dirx.y < 0) es[v] = mk(-es[v].x, -es[v].y); eu[v] = mk(-es[v].y, es[v].x);
            sgn = -1; C q = follow(S[v] - (1e-10Q) * es[v], Line{e, E[e].p - X1 / E[e].g}, -1, t, 50, ok); sgn = 1; if (!ok) { printf("lower separatrix lost %d\n", v); return 1; } yt[v] = E[e].g * loc(e, q).y; if (getenv("VERB")) { printf("  v=%d saddle %.5f %+.5f, ytilde %.3e, evals %ld\n", v, (double)S[v].x, (double)S[v].y, (double)yt[v], nev); fflush(stdout); }
        }
        for (int v = 0; v < 3; v++) {
            R ss, cc; sincosq(th[v], &ss, &cc); C z = follow(a + mk(1e-3Q * cc, 1e-3Q * ss), Line{0, E[0].p - X1 / E[0].g}, 1, t, 200, ok); if (!ok) { printf("curve lost\n"); return 1; } R y1 = E[0].g * loc(0, z).y, tot = t;
            if (v == 0) { Y[0] = y1; continue; }
            int side = v == 1 ? 1 : -1; int e = fk[v]; bool mod = !(side * (y1 - yt[0]) > 0);
            if (mod) z = S[0] + ((R)side * 1e-10Q) * eu[0];
            z = follow(z, Line{e, E[e].p - X1 / E[e].g}, 1, t, 200, ok); if (!ok) { printf("curve lost in the child %d\n", v); return 1; } tot += t;
            Y[v] = E[e].g * loc(e, z).y; if (it > 5) printf("   v=%d: side ok: %s, y_1-ytilde_1 = %.4e, arrival time %.4f\n", v, mod ? "NO (modified)" : "yes", (double)(y1 - yt[0]), (double)tot);
        }
        printf("iteration %2d: Y-ytilde = %.3e %.3e %.3e\n", it, (double)(Y[0] - yt[0]), (double)(Y[1] - yt[1]), (double)(Y[2] - yt[2]));
        R mx = 0; static R pl[3], pd[3]; for (int v = 0; v < 3; v++) { R d = Y[v] - yt[v], sl = 4.2Q; if (it > 0) { R q = (d - pd[v]) / (lam[fk[v]] - pl[v]); if (fabsq(q) > 1 && fabsq(q) < 20) sl = q; } mx = fmaxq(mx, fabsq(d)); pl[v] = lam[fk[v]]; pd[v] = d; if (fabsq(d) > 1e-31Q) lam[fk[v]] -= d / sl; }
        fflush(stdout); if (mx < 1e-27Q) break;
    }
    for (int v = 0; v < 3; v++) { printf("lambda_%d", v); pq(" = ", lam[fk[v]]); printf("\n"); }
    // Descend from every saddle along both descending separatrices; first for F, then for F + H with the SAME parameters.
    // H = sum of 120 coherent states with centres w near the tree; the coefficients are chosen such that each term is <= eps*|F| at 600 sample points of the
    // three crests between a and the forks (the hypothesis (9.1): a bound relative to |F| on the whole tree, also near the forks, where |F| is steep).
    R epsl[4] = {0, 1e-24Q, 1e-15Q, 1e-9Q}; std::vector<C> smp; std::vector<R> slev;
    for (int v = 0; v < 3; v++) for (int i = 0; i < 200; i++) { int e = fk[v]; R x = (0.3Q + (E[e].p * E[e].g + 1 - 0.3Q) * i / 199) / E[e].g; C w = mk(x, 0); if (e) w = mk(E[0].L, 0) + mk(0, (R)E[e].side) * w; R lev; C vv; logder(w, &lev, &vv); smp.push_back(w); slev.push_back(lev + logq(ab(vv)) - (w.x * w.x + w.y * w.y) / 2); }
    for (int q = 0; q < 4; q++) {
        pert.clear(); R eps = epsl[q]; printf("---- relative perturbation %.0e\n", (double)eps);
        if (eps > 0) { srand(7); std::vector<Pert> np; for (int k = 0; k < 120; k++) { int e = k % 3 == 0 ? 0 : k % 3 == 1 ? 1 : 4; R x = (E[e].p + 1) * (rand() / (R)RAND_MAX), y = -2 + 4 * (rand() / (R)RAND_MAX), ph = 2 * M_PIq * (rand() / (R)RAND_MAX);
            C w = mk(x, y); if (e) w = mk(E[0].L, 0) + mk(0, (R)E[e].side) * w; Pert p; p.w = w; p.la = 1e30Q; for (size_t i = 0; i < smp.size(); i++) { C d = smp[i] - w; p.la = fminq(p.la, slev[i] + (d.x * d.x + d.y * d.y) / 2); } p.c = mk(eps * cosq(ph), eps * sinq(ph)); np.push_back(p); } pert = np;
            R mr = 0; for (size_t i = 0; i < smp.size(); i++) { C h = mk(0, 0); for (auto &q2 : pert) { C d = smp[i] - q2.w; h = h + q2.c * ex(mk(q2.la - (d.x * d.x + d.y * d.y) / 2 - slev[i], smp[i].y * q2.w.x - smp[i].x * q2.w.y)); } mr = fmaxq(mr, ab(h)); } printf("     largest |H/F| on the crests: %.2e\n", (double)mr); }
        a = mk(1e-3Q, 1e-4Q); for (int it = 0; it < 60; it++) { C d = mk(1, 0) / logder(a); a = a - d; if (ab(d) < 1e-32Q || ab(a) < 1e-32Q) break; }
        for (int v = 0; v < 3; v++) { C dirx = E[fk[v]].par < 0 ? mk(1, 0) : mk(0, (R)E[fk[v]].side); S[v] = saddle(S[v], es[v], eu[v], ls, lu); if (es[v].x * dirx.x + es[v].y * dirx.y < 0) es[v] = mk(-es[v].x, -es[v].y); }
    for (int v = 0; v < 3; v++) {
        int e = fk[v]; printf("saddle %d at %.6f %+.6f i, box coordinate %.4f %+.4f i\n", v, (double)S[v].x, (double)S[v].y, (double)(E[e].g * (loc(e, S[v]).x - E[e].p)), (double)(E[e].g * loc(e, S[v]).y));
        for (int dir = -1; dir <= 1; dir += 2) {
            sgn = -1; C z = S[v] + ((R)dir * 1e-10Q) * es[v], zn; R H = 0.002Q, tt = 0, dm = 1e9Q; int kc, cnt = 0;
            while (cnt < 8000) { cnt++; C f0 = field(z); if (ab(f0) > 300) break; R er = gbs(z, f0, H, zn, kc); if (!(er < 50 * TOL)) { H /= 2; if (H < 1e-16Q) break; continue; } z = zn; tt += H; if (v && ab(z - S[0]) < dm) dm = ab(z - S[0]); if (kc < 6) H *= 2; else if (kc < 8) H *= 1.4Q; else if (kc < 9) H *= 1.1Q; if (H > 0.4Q) H = 0.4Q; }
            C zz = z; sgn = 1; for (int it = 0; it < 60; it++) { C d = mk(1, 0) / logder(zz); zz = zz - d; if (ab(d) < 1e-31Q || ab(zz) < 1e-31Q) break; }
            printf("   %s separatrix: time %.3f, ends at the zero %.8f %+.8f i, |zero - a| = %.3e", dir < 0 ? "lower" : "upper", (double)tt, (double)zz.x, (double)zz.y, (double)ab(zz - a)); if (v && dir < 0) printf(", smallest distance to saddle 0: %.2e", (double)dm); printf("\n");
        }
    }
        fflush(stdout);
    }
    printf("evaluations %ld\n", nev); return 0;
}
