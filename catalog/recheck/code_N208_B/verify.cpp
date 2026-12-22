// Independent rigorous verification of the two-point inequality G[B_w] >= 0, w = 29/32,
// and of every computer-assisted claim of arXiv:2602.20462, written from the text of the paper.
#include "iv.hpp"
#include <vector>
#include <cstring>

static int K, N;                       // x, y live on the grid 2^-K, c = (x+y)/2 on 2^-(K+1)
static std::vector<iv> TB, TL, TdL, TQ, TdQ, TJ, TdJ;   // tables on the grid 2^-(K+1)
static iv t0, kap, gam, Jx1, A_, B_, al0, al1, SLN2;    // SLN2 = (ln 2)^(-1/2)
static int IX1;                        // index of x_1 = 35/64
static bool allok = true;

static double X(int i) { return std::ldexp((double)i, -(K + 1)); }      // exact

static iv fL(double x) { if (x == 0 || x == 1) return iv(0.0); return iv(x) * isqrt(-log_pt(x)) * SLN2; }
static iv fdL(double x) { iv l = -log_pt(x); return SLN2 * (l - iv(0.5)) / isqrt(l); }
static iv fddL(double x) { iv l = -log_pt(x); return -(iv(0.5) * SLN2 * (l + iv(0.5)) / (iv(x) * l * isqrt(l))); }
static iv fQ(double x) { iv z(x); return iv(2.0) / iv(3.0) * z * (iv(1.0) - z) * (A_ + B_ * z); }
static iv fdQ(double x) { iv z(x); return iv(2.0) / iv(3.0) * A_ - iv(4.0) * al0 * z - iv(8.0) * al1 * sqr(z); }
static iv fddQ(double x) { return -(iv(4.0) * al0 + iv(16.0) * al1 * iv(x)); }
static iv tq(double x, double guess = NAN) { iv q = (iv(1.0) - iv(x)) * iv(32.0) / iv(29.0); return Phi_inv(q, guess); }
static iv Jt(iv t) { return iv(0.5) * iexp((sqr(t0) - sqr(t)) * iv(0.5)); }
static iv fJ(double x) { return Jt(tq(x)); }
static iv fdJ(double x) { return kap * tq(x); }

static void tables() {
    int M = 2 * N;
    TB.assign(M + 1, iv()); TL = TdL = TQ = TdQ = TJ = TdJ = TB;
    double g = NAN;
    for (int i = 0; i <= M; i++) {
        double x = X(i);
        TQ[i] = fQ(x); TdQ[i] = fdQ(x);
        if (4 * i <= M) { TL[i] = fL(x); if (i) TdL[i] = fdL(x); }
        if (4 * i >= M) {
            if (i == M) { TJ[i] = iv(0.0); TdJ[i] = iv(-1e300, -1e300); }   // J(1)=0, J'(1)=-infinity (never used as a lower bound)
            else { iv t = tq(x, g); g = 0.5 * (t.lo + t.hi); TJ[i] = Jt(t); TdJ[i] = kap * t; }
        }
        TB[i] = 4 * i <= M ? TL[i] : (2 * i <= M ? TQ[i] : TJ[i]);
    }
}

// B_w increases on [0,x_1] and decreases on [x_1,1]
static double Bmin(int a, int b) { return std::min(TB[a].lo, TB[b].lo); }
static double Bmax(int a, int b) { if (a < IX1 && IX1 < b) return TB[IX1].hi; return std::max(TB[a].hi, TB[b].hi); }
static double Jmin(int a, int b) { return std::min(TJ[a].lo, TJ[b].lo); }
static double Jmax(int a, int b) { if (a < IX1 && IX1 < b) return TJ[IX1].hi; return std::max(TJ[a].hi, TJ[b].hi); }
static iv D(int i) { return iv(std::ldexp((double)i, -K)); }

struct Stat { long n = 0; double minlb = INF; int maxd = 0; };
template <class F, class S>
static bool rec(F lb, S skip, double thr, int x1, int x2, int y1, int y2, int d, Stat& s) {
    if (skip(x1, x2, y1, y2)) return true;
    double v = lb(x1, x2, y1, y2);
    if (v > thr) { s.n++; s.minlb = std::min(s.minlb, v); s.maxd = std::max(s.maxd, d); return true; }
    int dx = x2 - x1, dy = y2 - y1;
    if (dx >= dy) {
        if (dx <= 1) { printf("   not decided on [%g,%g]x[%g,%g]: %g\n", x1 / (double)N, x2 / (double)N, y1 / (double)N, y2 / (double)N, v); return false; }
        int m = (x1 + x2) / 2;
        return rec(lb, skip, thr, x1, m, y1, y2, d + 1, s) && rec(lb, skip, thr, m, x2, y1, y2, d + 1, s);
    }
    int m = (y1 + y2) / 2;
    return rec(lb, skip, thr, x1, x2, y1, m, d + 1, s) && rec(lb, skip, thr, x1, x2, m, y2, d + 1, s);
}
static bool noskip(int, int, int, int) { return false; }
template <class F, class S>
static void run(const char* name, F lb, S skip, double thr, double xa, double xb, double ya, double yb) {
    Stat s;
    bool ok = rec(lb, skip, thr, (int)(xa * N), (int)(xb * N), (int)(ya * N), (int)(yb * N), 0, s);
    allok &= ok;
    printf("%-58s [%g,%g]x[%g,%g] > %g : %s  boxes %ld, depth %d, smallest lower bound %.3e\n", name, xa, xb, ya, yb, thr, ok ? "PROVED" : "FAILED", s.n, s.maxd, s.minlb);
}
// one-dimensional version: variable on the grid 2^-(K+1)
template <class F>
static bool rec1(F lb, double thr, int a, int b, int d, Stat& s) {
    double v = lb(a, b);
    if (v > thr) { s.n++; s.minlb = std::min(s.minlb, v); s.maxd = std::max(s.maxd, d); return true; }
    if (b - a <= 1) { printf("   not decided on [%g,%g]: %g\n", X(a), X(b), v); return false; }
    int m = (a + b) / 2;
    return rec1(lb, thr, a, m, d + 1, s) && rec1(lb, thr, m, b, d + 1, s);
}
template <class F>
static void run1(const char* name, F lb, double thr, double a, double b) {
    Stat s; bool ok = rec1(lb, thr, (int)(a * 2 * N), (int)(b * 2 * N), 0, s); allok &= ok;
    printf("%-58s [%g,%g] > %g : %s  intervals %ld, depth %d, smallest lower bound %.3e\n", name, a, b, thr, ok ? "PROVED" : "FAILED", s.n, s.maxd, s.minlb);
}
static void pt(const char* name, iv v, double lo, double hi) {
    bool ok = v.lo > lo && v.hi < hi; allok &= ok;
    printf("%-58s in [%.12g, %.12g]   claim (%g,%g): %s\n", name, v.lo, v.hi, lo, hi, ok ? "ok" : "NOT CONFIRMED");
}

int main(int argc, char** argv) {
    K = argc > 1 ? atoi(argv[1]) : 13; N = 1 << K;
    iv_init();
    const iv one(1.0), two(2.0), half(0.5);
    const iv s2m1 = SQ2 - one;
    SLN2 = one / isqrt(LN2);
    A_ = iv(4.0) * SQ2 - iv(3.0); B_ = iv(12.0) - iv(8.0) * SQ2;
    al0 = iv(4.0) * SQ2 - iv(5.0); al1 = iv(3.0) - two * SQ2;
    t0 = Phi_inv(iv(16.0) / iv(29.0));
    iv phit0 = INVSQ2PI * iexp(-(sqr(t0) * half));
    kap = one / (two * (iv(29.0) / iv(32.0)) * phit0);
    gam = sqr(kap);
    IX1 = 35 * (2 * N) / 64;
    tables();
    Jx1 = iv(0.5) * iexp(sqr(t0) * half);
    TJ[IX1] = Jx1; TB[IX1] = Jx1;

    puts("== 1. constants and single-point evaluations of the paper");
    pt("t0 = Phi^{-1}(16/29)", t0, 0.13, 0.1301);
    pt("gamma", gam, 1.945, 1.946);
    pt("J(x_1)", Jx1, 0.5, 0.51);
    iv dJh = kap * t0;
    pt("J'(1/2)", dJh, 0.18, 0.19);
    pt("Q'(1/2)", fdQ(0.5), 0.11, 0.12);
    pt("Case J.II constant", iv(8.0) - iv(4.0) * gam * Jx1 / half - two * sqr(dJh), 0.08, 0.09);
    pt("8-4 gamma (Case J.I)", iv(8.0) - iv(4.0) * gam, 0, 1);
    auto f0 = [&](double y) { return iv(y) + s2m1 * fJ(y) - two * fQ(y / 2); };
    auto f1 = [&](double y) { return one + s2m1 * fdJ(y) - fdQ(y / 2); };
    auto f2 = [&](double y) { return -(gam * s2m1 / fJ(y)) - half * fddQ(y / 2); };
    pt("f''(1/2)", f2(0.5), 0.03, INF);
    pt("f''(9/16)", f2(9 / 16.), 0.05, INF);
    pt("f''(4/5) at the double nearest to 4/5", f2(0.8), -INF, -0.2);
    pt("f'(1/2)   (not in the paper, needed)", f1(0.5), 0.04, INF);
    pt("f'(9/16)", f1(9 / 16.), 0.05, INF);
    pt("f'(15/16)", f1(15 / 16.), -INF, -0.08);
    pt("G_LJQ(1/4,3/4)", half + s2m1 * fJ(0.75) + fL(0.25) - two * fQ(0.5), 0.01, INF);
    pt("Lemma 6.7 of [DIR]: L''(1/4)-Q''(5/8)/2", fddL(0.25) - half * fddQ(0.625), -INF, -0.6);
    pt("g' on (1/2,9/16]", -two + two * fdL(0.125) - two * dJh, 0.26, INF);
    pt("g' on [9/16,19/32]", -two + two * fdL(3 / 16.) - two * fdJ(9 / 16.), 0.3, INF);
    pt("g' on [19/32,5/8]", -two + two * fdL(0.25) - two * fdJ(19 / 32.), 0.17, INF);
    pt("Q'(33/64)", fdQ(33 / 64.), 0, INF);
    pt("(J')^2-gamma at 1/2", sqr(dJh) - gam, -INF, -1);
    pt("(J')^2-gamma at 3/4", sqr(fdJ(0.75)) - gam, -INF, -1);
    {   // (Jlower) and g_P1
        iv v = ilog(iv(29.0) / iv(32.0) * iv(64.0));
        iv eps = half * ilog(v) / v + ilog(two * isqrt(PI_)) / v;
        pt("(2.6): sqrt2/(2w I(1/2w)) (1-eps) at x=1/64", SQ2 * kap * (one - eps), 1, INF);
        pt("log(w/x) at 1/64 (> e, so eps increases in x)", v, 2.7182818284590455, INF);
        iv gp = half * isqrt(-log_pt(1 / 64.) / LN2) + half * isqrt(v) - two;
        pt("g_{P,1}(1/64)", gp, 0.2, INF);
    }

    puts("== 2. own form of the proof");
    pt("L'(1/64)-1-Q'(1/4)   (LJQ: G_2 increases in x<=1/64)", fdL(1 / 64.) - one - fdQ(0.25), 0, INF);
    pt("L'(9/64)-1-J'(1/2)   (LJ: G_2 increases in x<=9/64)", fdL(9 / 64.) - one - dJh, 0, INF);
    pt("f(1/2) (exact value 0)", f0(0.5), -1e-12, 1e-12);
    run1("f'>0", [&](int a, int b) { return (one + s2m1 * iv(TdJ[b].lo) - iv(fdQ(X(a) / 2).hi)).lo; }, 0, 0.5, 9 / 16.);
    run1("f>0", [&](int a, int b) { return (iv(X(a)) + s2m1 * iv(Jmin(a, b)) - two * iv(fQ(X(b) / 2).hi)).lo; }, 0, 9 / 16., 15 / 16.);
    run1("-f'>0", [&](int a, int b) { return -(one + s2m1 * iv(TdJ[a].hi) - iv(fdQ(X(b) / 2).lo)).hi; }, 0, 15 / 16., 1);
    // G = max(G1,G2) of the function B_w itself, no case distinction
    auto Glow = [&](int x1, int x2, int y1, int y2) {
        iv h = D(std::max(0, y1 - x2)); iv by(Bmin(2 * y1, 2 * y2)), bx(Bmin(2 * x1, 2 * x2)), bc(Bmax(x1 + y1, x2 + y2));
        iv r = bx - two * bc;
        return std::max((isqrt(sqr(h) + sqr(by)) + r).lo, (h + s2m1 * by + r).lo);
    };
    auto above = [&](int x1, int, int y1, int) { return x1 + y1 >= N; };      // skip boxes with c >= 1/2 everywhere
    auto below = [&](int, int x2, int, int y2) { return x2 + y2 <= N; };      // skip boxes with c <= 1/2 everywhere
    run("G[B_w], part of LJQ (c<=1/2)", Glow, above, 0, 1 / 64., 1 / 4., 1 / 2., 1);
    run("G[B_w], part of LJ (c>=1/2)", Glow, below, 0, 9 / 64., 1 / 4., 1 / 2., 1);
    run1("G_2(x,1-x) (start of the LJ monotonicity)", [&](int a, int b) {
        // 1-2x + (sqrt2-1)J(1-x) + L(x) - 1,  J(1-x) >= J(1-a), L(x) >= L(a)
        return (-(two * iv(X(b))) + s2m1 * iv(TJ[2 * N - a].lo) + iv(TL[a].lo)).lo; }, 0, 1 / 64., 9 / 64.);
    // Psi(y,h) = h^2 + J(y)^2 - (Q(y)+h^2 E(y-h/2))^2, E(c)=al0+4 al1 c.  Lower bound of d/dy Psi at fixed h
    // for all (y,h) in [1/2,65/128] x [0,33/128] (every h, because h stays fixed while y goes down to 1/2):
    // d/dy Psi = 2JJ' - 2 (Q+h^2E)(Q'+4 al1 h^2); both factors are positive and increase in h, so h=33/128 is the worst case
    run1("d/dy Psi at fixed h (QJQ corner), all h<=33/128", [&](int a, int b) {
        iv h(33 / 128.); iv h2 = sqr(h);
        iv E = al0 + iv(4.0) * al1 * (iv(X(b)) - half * h);
        iv F1 = iv(TQ[b].hi) + h2 * E, F2 = iv(TdQ[a].hi) + iv(4.0) * al1 * h2;
        return (two * iv(TJ[b].lo) * iv(TdJ[b].lo) - two * F1 * F2).lo; }, 0, 0.5, 65 / 128.);
    run("G[B_w], QJQ with y>=65/128 (c<=1/2)", Glow, above, 0, 1 / 4., 1 / 2., 65 / 128., 3 / 4.);
    run("-d/dx G_1, QJ near the corner (c>=1/2)", [&](int x1, int x2, int y1, int y2) {
        iv h = D(std::max(0, y1 - x2)); iv jy(Jmax(2 * y1, 2 * y2));
        return (h / isqrt(sqr(h) + sqr(jy)) - iv(TdQ[2 * x1].hi) + iv(TdJ[x2 + y2].lo)).lo; }, below, 0, 3 / 8., 1 / 2., 1 / 2., 5 / 8.);
    run("G[B_w], QJ with y>=5/8 (c>=1/2)", Glow, below, 0, 1 / 4., 1 / 2., 5 / 8., 1);

    run("      LJQ part, larger threshold", Glow, above, 1.5e-3, 1 / 64., 1 / 4., 1 / 2., 1);
    run("      QJQ part, larger threshold", Glow, above, 4e-4, 1 / 4., 1 / 2., 65 / 128., 3 / 4.);
    run("      QJ part, larger threshold", Glow, below, 4e-4, 1 / 4., 1 / 2., 5 / 8., 1);

    puts("== 3. the computer-assisted claims of the paper, on the full stated ranges");
    auto LJQ1 = [&](int x1, int x2, int y1, int y2) {
        iv h = D(y1 - x2), j(Jmin(2 * y1, 2 * y2)), r = iv(TL[2 * x1].lo) - two * iv(TQ[x2 + y2].hi);
        return std::max((isqrt(sqr(h) + sqr(j)) + r).lo, (h + s2m1 * j + r).lo);
    };
    run("(3.3) G[B_w]", LJQ1, noskip, 1e-6, 1 / 16., 1 / 4., 1 / 2., 3 / 4.);
    run("      same, larger threshold", LJQ1, noskip, 1e-3, 1 / 16., 1 / 4., 1 / 2., 3 / 4.);
    auto LJQ2 = [&](int a, int b) { return (iv(X(a)) - iv(1 / 16.) + s2m1 * iv(Jmin(a, b)) + iv(fL(1 / 16.).lo) - two * iv(fQ(1 / 32. + X(b) / 2).hi)).lo; };
    run1("(3.7) G_LJQ(1/16,y)", LJQ2, 1e-4, 1 / 2., 3 / 4.);
    run1("      same, larger threshold", LJQ2, 1e-3, 1 / 2., 3 / 4.);
    run1("(3.8) h_{LJ,1}", [&](int a, int b) {
        // y = 2c-1/4 : index 2a - N/2
        return (two * iv(X(a)) - half + s2m1 * iv(Jmin(2 * a - N / 2, 2 * b - N / 2)) + iv(TL[N / 2].lo) - two * iv(Jmax(a, b))).lo; }, 0.01, 1 / 2., 5 / 8.);
    run1("      same, larger threshold", [&](int a, int b) {
        // y = 2c-1/4 : index 2a - N/2
        return (two * iv(X(a)) - half + s2m1 * iv(Jmin(2 * a - N / 2, 2 * b - N / 2)) + iv(TL[N / 2].lo) - two * iv(Jmax(a, b))).lo; }, 0.02, 1 / 2., 5 / 8.);
    run("(3.11) h_{QJQ,1}", [&](int x1, int x2, int y1, int y2) {
        iv p = iv(TJ[2 * y2].lo) * iv(TdJ[2 * y2].lo);
        iv q = two * iv(TQ[x1 + y2].hi) - iv(TQ[2 * x1].lo);
        return (D(y1) - D(x2) + p - q * iv(TdQ[x1 + y1].hi)).lo; }, noskip, 1e-5, 1 / 4., 1 / 2., 1 / 2., 33 / 64.);
    run("      same, larger threshold", [&](int x1, int x2, int y1, int y2) {
        iv p = iv(TJ[2 * y2].lo) * iv(TdJ[2 * y2].lo);
        iv q = two * iv(TQ[x1 + y2].hi) - iv(TQ[2 * x1].lo);
        return (D(y1) - D(x2) + p - q * iv(TdQ[x1 + y1].hi)).lo; }, noskip, 5e-3, 1 / 4., 1 / 2., 1 / 2., 33 / 64.);
    // Q is concave on [0,1]: max over [c1,c2] is Q(c2) if Q'(c2)>=0, Q(c1) if Q'(c1)<=0, else <= Q(c1)+(c2-c1)Q'(c1)
    auto Qmax = [&](int a, int b) {
        if (TdQ[b].lo >= 0) return TQ[b].hi;
        if (TdQ[a].hi <= 0) return TQ[a].hi;
        return (iv(TQ[a].hi) + (iv(X(b)) - iv(X(a))) * iv(std::max(0.0, TdQ[a].hi))).hi;
    };
    auto QJQ2 = [&](int x1, int x2, int y1, int y2) {
        iv h = D(std::max(0, y1 - x2)), j(Jmin(2 * y1, 2 * y2));
        iv q = two * iv(Qmax(x1 + y1, x1 + y2)) - iv(TQ[2 * x1].lo);   // 2Q(c)-Q(x) decreases in x
        return (sqr(h) + sqr(j) - sqr(iv(std::max(0.0, q.hi)))).lo;
    };
    run("(3.12) LHS of (3.9), corrected enclosure", QJQ2, noskip, 1e-7, 1 / 4., 1 / 2., 33 / 64., 3 / 4.);
    run("      same, larger threshold", QJQ2, noskip, 8e-4, 1 / 4., 1 / 2., 33 / 64., 3 / 4.);
    run("(3.13) -1/2 d/dx g_QJ", [&](int x1, int x2, int y1, int y2) {
        int a = x1 + y1, b = x2 + y2;
        iv P(( two * iv(Jmin(a, b)) - iv(TQ[2 * x2].hi)).lo, (two * iv(Jmax(a, b)) - iv(TQ[2 * x1].lo)).hi);   // 2J(c)-Q(x)
        iv dj(TdJ[b].lo, TdJ[a].hi), dq(TdQ[2 * x2].lo, TdQ[2 * x1].hi);
        return (D(y1) - D(x2) + P * (dj - dq)).lo; }, noskip, 1e-5, 1 / 4., 1 / 2., 1 / 2., 5 / 8.);
    run("      same, larger threshold", [&](int x1, int x2, int y1, int y2) {
        int a = x1 + y1, b = x2 + y2;
        iv P(( two * iv(Jmin(a, b)) - iv(TQ[2 * x2].hi)).lo, (two * iv(Jmax(a, b)) - iv(TQ[2 * x1].lo)).hi);   // 2J(c)-Q(x)
        iv dj(TdJ[b].lo, TdJ[a].hi), dq(TdQ[2 * x2].lo, TdQ[2 * x1].hi);
        return (D(y1) - D(x2) + P * (dj - dq)).lo; }, noskip, 8e-3, 1 / 4., 1 / 2., 1 / 2., 5 / 8.);
    auto QJ2 = [&](int x1, int x2, int y1, int y2) {
        iv h = D(y1 - x2), j(TJ[2 * y2].lo);
        return (isqrt(sqr(h) + sqr(j)) + iv(TQ[2 * x1].lo) - two * iv(Jmax(x1 + y1, x2 + y2))).lo;
    };
    run("(3.14) h_{QJ,2}", QJ2, noskip, 1e-7, 1 / 4., 1 / 2., 5 / 8., 1);
    run("      same, larger threshold", QJ2, noskip, 4e-4, 1 / 4., 1 / 2., 5 / 8., 1);
    run1("(4.2) G_P", [&](int a, int b) { return (half * (fL(X(a)) + TJ[2 * N - a]) - two * iv(X(b)) * (one - iv(X(a)))).lo; }, 1e-4, 1 / 64., 1 / 4.);
    run1("      same, larger threshold", [&](int a, int b) { return (half * (fL(X(a)) + TJ[2 * N - a]) - two * iv(X(b)) * (one - iv(X(a)))).lo; }, 0.01, 1 / 64., 1 / 4.);
    run1("(4.3) h_{P,2}", [&](int a, int b) { return (-(half * TdQ[a]) + half * TdJ[2 * N - a] - iv(4.0) * iv(X(b)) + two).lo; }, 1e-4, 1 / 4., 1 / 2.);
    run1("      same, larger threshold", [&](int a, int b) { return (-(half * TdQ[a]) + half * TdJ[2 * N - a] - iv(4.0) * iv(X(b)) + two).lo; }, 0.03, 1 / 4., 1 / 2.);

    puts("== 4. facts about L and Q used without computer in the predecessor");
    pt("16 alpha_1 (= -Q''')", iv(16.0) * al1, 2.74, 2.75);
    {   // |L'''| on [e^{-sqrt3/2},1/2] : (1/2)(ln2)^{-1/2} x^{-2} l^{-5/2} (3/4-l^2) <= value with x^{-2}<=e^{sqrt3}, l>=ln2
        iv l = LN2, b = half * SLN2 * iexp(isqrt(iv(3.0))) / (sqr(l) * isqrt(l)) * (iv(0.75) - sqr(l));
        pt("bound for -L''' on (0,1/2]", b, -INF, 2.74);
    }
    pt("L''(1/2)", fddL(0.5), -2.49, -2.48);
    pt("L''(0.42)", fddL(0.42), -2.43, -2.42);
    printf("ALL CHECKS: %s\n", allok ? "PASSED" : "FAILED");
}
