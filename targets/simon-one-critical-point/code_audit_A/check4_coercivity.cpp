// Curated by Paata Ivanisvili
// Attack on the Proposition (coercivity): minimize H_m(x)/N_m(x) over finitely supported x with |x|_oo <= delta,
// in quadruple precision, exact gradient (reverse differentiation of the coefficient-side formula), L-BFGS,
// many adversarial starting points (several scales, wave packets with slow drift, sparse supports, plateaus, solitons).
// mode "line":   H_m for A=(4-y^2)^{2m}, N_m = |(S^2-1)^{2m} x|_2^2 + |x|_{2m+2}^{2m+2}, x real
// mode "circle": W=(1-cos N theta)^m, N_m = |(S^N-1)^m alpha|_2^2 + |alpha|_{2m+2}^{2m+2}, alpha complex
// usage: check4 line|circle m N length delta seeds iterations [outfile] [startfile dup dil]
// with a start file: the profile is repeated dup times and stretched by the factor dil (x -> x(./dil)/dil^kappa), then perturbed
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <random>
#include <string>
#include <algorithm>
typedef __float128 Q;
typedef std::vector<Q> V;
static double D(Q x) { return (double)x; }
static int m, NN, L;
static Q delta;
static bool line;
static std::vector<Q> W;    // W_0..W_M (even real weight)
static std::vector<Q> filt; // coefficients of the filter polynomial
static int M;

static std::vector<Q> pmul(const std::vector<Q>& a, const std::vector<Q>& b) {
    std::vector<Q> c(a.size() + b.size() - 1, 0);
    for (size_t i = 0; i < a.size(); i++) for (size_t j = 0; j < b.size(); j++) c[i + j] += a[i] * b[j];
    return c;
}

static void setup() {
    if (line) {  // W = 4 sin^2 * (4 sin^2)^{2m}; 4 sin^2 = 2 - z^2 - z^-2 = -(z^-2)(1 - z^2)^2
        std::vector<Q> p = {1};
        for (int i = 0; i < 2 * (2 * m + 1); i++) p = pmul(p, {1, 0, -1});
        M = 2 * (2 * m + 1);
        W.assign(M + 1, 0);
        Q sg = ((2 * m + 1) % 2) ? -1 : 1;
        for (int j = 0; j <= M; j++) W[j] = sg * p[M + j];
        filt = {1};
        for (int i = 0; i < 2 * m; i++) filt = pmul(filt, {-1, 0, 1});
    } else {     // W=(1-cos N theta)^m = 2^-m (-1)^m z^{-Nm}(1-z^N)^{2m}
        std::vector<Q> one(NN + 1, 0); one[0] = 1; one[NN] = -1;
        std::vector<Q> p = {1};
        for (int i = 0; i < 2 * m; i++) p = pmul(p, one);
        M = NN * m;
        W.assign(M + 1, 0);
        Q c = (m % 2) ? -1 : 1;
        for (int i = 0; i < m; i++) c /= 2;
        for (int j = 0; j <= M; j++) W[j] = c * p[M + j];
        std::vector<Q> f(NN + 1, 0); f[0] = -1; f[NN] = 1;
        filt = {1};
        for (int i = 0; i < m; i++) filt = pmul(filt, f);
    }
}

// log-series coefficients c_1..c_M of g (g_0=1) and the adjoint
static void logser(const Q* g, Q* c) {
    for (int k = 1; k <= M; k++) {
        Q s = k * g[k];
        for (int i = 1; i < k; i++) s -= i * c[i] * g[k - i];
        c[k] = s / k;
    }
}

// line: x[0..L-1], x_{2n}=2(p_n-1), x_{2n+1}=q_n, n=0..L/2-1
static Q H_line(const V& x, V* grad) {
    int n2 = L / 2;                // sites 0..n2-1 carry data; p_{n+1} for n=-1..n2-2
    int lo = -1 - M / 2 - 2;       // go left until the reflected part is beyond order M
    int T = n2 - 1 - lo + 1;       // number of steps, step s handles n = n2-1-s
    int w = M + 1;
    std::vector<Q> g((T + 2) * w, 0);
    g[0] = 1; g[w] = 1;            // g[s] : s=0 -> g_{n2}, s=1 -> g_{n2-1}
    auto q = [&](int n) -> Q { return (n >= 0 && n < n2) ? x[2 * n + 1] : (Q)0; };
    auto pp = [&](int n) -> Q { if (n >= 0 && n < n2) { Q u = 1 + x[2 * n] / 2; return u * u; } return 1; };
    for (int s = 0; s < T; s++) {
        int n = n2 - 1 - s;
        const Q *g1 = &g[s * w], *g0 = &g[(s + 1) * w];
        Q* h = &g[(s + 2) * w];
        Q qq = q(n), p2 = pp(n + 1);
        for (int j = 0; j <= M; j++) h[j] = g0[j];
        for (int j = 1; j <= M; j++) h[j] -= qq * g0[j - 1];
        for (int j = 2; j <= M; j++) h[j] += g0[j - 2] - p2 * g1[j - 2];
    }
    std::vector<Q> c(w, 0);
    const Q* G = &g[(T + 1) * w];
    logser(G, c.data());
    Q H = 0;
    for (int j = 1; j <= M; j++) H += W[j] * c[j];
    for (int n = 0; n < n2; n++) H -= W[0] * logq(1 + x[2 * n] / 2);
    if (grad) {
        // adjoint of c = log G: dH/dG_k = sum_j W_j [z^{j-k}] (1/G)
        std::vector<Q> inv(w, 0); inv[0] = 1;
        for (int k = 1; k <= M; k++) { Q s = 0; for (int i = 1; i <= k; i++) s -= G[i] * inv[k - i]; inv[k] = s; }
        std::vector<Q> ad((T + 2) * w, 0);
        for (int k = 1; k <= M; k++) { Q s = 0; for (int j = k; j <= M; j++) s += W[j] * inv[j - k]; ad[(T + 1) * w + k] = s; }
        grad->assign(L, 0);
        for (int s = T - 1; s >= 0; s--) {
            int n = n2 - 1 - s;
            const Q* h = &ad[(s + 2) * w];
            Q *a1 = &ad[s * w], *a0 = &ad[(s + 1) * w];
            const Q *g1 = &g[s * w], *g0 = &g[(s + 1) * w];
            Q qq = q(n), p2 = pp(n + 1), dq = 0, dp = 0;
            for (int j = 0; j <= M; j++) a0[j] += h[j];
            for (int j = 1; j <= M; j++) { a0[j - 1] -= qq * h[j]; dq -= g0[j - 1] * h[j]; }
            for (int j = 2; j <= M; j++) { a0[j - 2] += h[j]; a1[j - 2] -= p2 * h[j]; dp -= g1[j - 2] * h[j]; }
            if (n >= 0 && n < n2) (*grad)[2 * n + 1] += dq;
            if (n + 1 >= 0 && n + 1 < n2) (*grad)[2 * (n + 1)] += dp * (1 + x[2 * (n + 1)] / 2);
        }
        for (int n = 0; n < n2; n++) (*grad)[2 * n] -= W[0] / (2 + x[2 * n]);
    }
    return H;
}

struct C { Q r, i; };
static inline C cm(C a, C b) { return {a.r * b.r - a.i * b.i, a.r * b.i + a.i * b.r}; }
static inline C cj(C a) { return {a.r, -a.i}; }

// circle: x = (re, im) interleaved, length 2L
static Q H_circle(const V& x, V* grad) {
    int w = M + 1;
    std::vector<C> a((L + 1) * w, C{0, 0}), b((L + 1) * w, C{0, 0});
    a[0] = {1, 0};
    for (int s = 0; s < L; s++) {
        int n = L - 1 - s;
        C al = {x[2 * n], x[2 * n + 1]}, ac = cj(al);
        for (int j = 0; j <= M; j++) {
            C t = cm(al, a[s * w + j]);
            if (j) { t.r += b[s * w + j - 1].r; t.i += b[s * w + j - 1].i; }
            b[(s + 1) * w + j] = t;
            C u = a[s * w + j];
            if (j) { C v = cm(ac, b[s * w + j - 1]); u.r += v.r; u.i += v.i; }
            a[(s + 1) * w + j] = u;
        }
    }
    const C* G = &a[L * w];
    std::vector<C> c(w, C{0, 0});
    for (int k = 1; k <= M; k++) {
        C s = {k * G[k].r, k * G[k].i};
        for (int i = 1; i < k; i++) { C t = cm(c[i], G[k - i]); s.r -= i * t.r; s.i -= i * t.i; }
        c[k] = {s.r / k, s.i / k};
    }
    Q H = 0;
    for (int j = 1; j <= M; j++) H += 2 * W[j] * c[j].r;
    for (int n = 0; n < L; n++) H -= W[0] * logq(1 - x[2 * n] * x[2 * n] - x[2 * n + 1] * x[2 * n + 1]);
    if (grad) {
        std::vector<C> inv(w, C{0, 0}); inv[0] = {1, 0};
        for (int k = 1; k <= M; k++) { C s = {0, 0}; for (int i = 1; i <= k; i++) { C t = cm(G[i], inv[k - i]); s.r -= t.r; s.i -= t.i; } inv[k] = s; }
        // H = Re sum_j 2 W_j c_j ; complex-linear adjoint: lam_k = d(sum 2W_j c_j)/dG_k
        std::vector<C> A(w, C{0, 0}), B(w, C{0, 0});
        for (int k = 1; k <= M; k++) for (int j = k; j <= M; j++) { A[k].r += 2 * W[j] * inv[j - k].r; A[k].i += 2 * W[j] * inv[j - k].i; }
        grad->assign(2 * L, 0);
        for (int s = L - 1; s >= 0; s--) {
            int n = L - 1 - s;
            C al = {x[2 * n], x[2 * n + 1]}, ac = cj(al);
            std::vector<C> A2(w, C{0, 0}), B2(w, C{0, 0});
            C da = {0, 0}, dac = {0, 0};
            for (int j = 0; j <= M; j++) {
                // b' = al a_j + b_{j-1},  a' = a_j + ac b_{j-1}
                C t = cm(B[j], a[s * w + j]); da.r += t.r; da.i += t.i;
                t = cm(B[j], al); A2[j].r += t.r + A[j].r; A2[j].i += t.i + A[j].i;
                if (j) {
                    B2[j - 1].r += B[j].r; B2[j - 1].i += B[j].i;
                    t = cm(A[j], b[s * w + j - 1]); dac.r += t.r; dac.i += t.i;
                    t = cm(A[j], ac); B2[j - 1].r += t.r; B2[j - 1].i += t.i;
                }
            }
            // d Re(F) = Re(da * d al + dac * conj(d al))
            Q den = 1 - al.r * al.r - al.i * al.i;
            (*grad)[2 * n] = da.r + dac.r + 2 * W[0] * al.r / den;
            (*grad)[2 * n + 1] = -da.i + dac.i + 2 * W[0] * al.i / den;
            A = A2; B = B2;
        }
    }
    return H;
}

static Q Nfun(const V& x, V* grad) {
    int cdim = line ? 1 : 2, d = (int)filt.size() - 1;
    Q s2 = 0, sp = 0;
    if (grad) grad->assign(x.size(), 0);
    for (int comp = 0; comp < cdim; comp++)
        for (int j = -d; j < L; j++) {
            Q v = 0;
            for (int k = 0; k <= d; k++) if (j + k >= 0 && j + k < L) v += filt[k] * x[cdim * (j + k) + comp];
            s2 += v * v;
            if (grad) for (int k = 0; k <= d; k++) if (j + k >= 0 && j + k < L) (*grad)[cdim * (j + k) + comp] += 2 * v * filt[k];
        }
    for (int j = 0; j < L; j++) {
        Q a2 = 0;
        for (int comp = 0; comp < cdim; comp++) a2 += x[cdim * j + comp] * x[cdim * j + comp];
        Q pw = 1;
        for (int i = 0; i < m; i++) pw *= a2;
        sp += pw * a2;
        if (grad) for (int comp = 0; comp < cdim; comp++) (*grad)[cdim * j + comp] += (2 * m + 2) * pw * x[cdim * j + comp];
    }
    return s2 + sp;
}

// objective log(H/N) in the variables y, |x_j| = delta |y_j|/sqrt(1+|y_j|^2) (componentwise for the line, modulus for the circle)
static void y2x(const V& y, V& x) {
    x.resize(y.size());
    int cd = line ? 1 : 2;
    for (int j = 0; j < L; j++) {
        Q a = 0;
        for (int c = 0; c < cd; c++) a += y[cd * j + c] * y[cd * j + c];
        Q f = delta / sqrtq(1 + a);
        for (int c = 0; c < cd; c++) x[cd * j + c] = f * y[cd * j + c];
    }
}
static Q lastH, lastN;
static Q obj(const V& y, V& g) {
    V x, gh, gn;
    y2x(y, x);
    Q H = line ? H_line(x, &gh) : H_circle(x, &gh);
    Q Nm = Nfun(x, &gn);
    lastH = H; lastN = Nm;
    int cd = line ? 1 : 2;
    g.resize(y.size());
    for (int j = 0; j < L; j++) {
        Q a = 0, dot = 0;
        Q gx[2] = {0, 0};
        for (int c = 0; c < cd; c++) { a += y[cd * j + c] * y[cd * j + c]; gx[c] = gh[cd * j + c] / H - gn[cd * j + c] / Nm; dot += gx[c] * y[cd * j + c]; }
        Q r = sqrtq(1 + a), f = delta / r;
        for (int c = 0; c < cd; c++) g[cd * j + c] = f * gx[c] - f / (r * r) * dot * y[cd * j + c];
    }
    if (H <= 0) return 1e10Q;
    return logq(H / Nm);
}

static Q dotp(const V& a, const V& b) { Q s = 0; for (size_t i = 0; i < a.size(); i++) s += a[i] * b[i]; return s; }

static Q lbfgs(V& y, int iters) {
    const int mem = 12;
    std::vector<V> S, Yv;
    V g, gn;
    Q f = obj(y, g);
    for (int it = 0; it < iters; it++) {
        V d = g;
        std::vector<Q> al(S.size());
        for (int i = (int)S.size() - 1; i >= 0; i--) { al[i] = dotp(S[i], d) / dotp(S[i], Yv[i]); for (size_t k = 0; k < d.size(); k++) d[k] -= al[i] * Yv[i][k]; }
        if (!S.empty()) { Q ga = dotp(S.back(), Yv.back()) / dotp(Yv.back(), Yv.back()); for (auto& v : d) v *= ga; }
        for (size_t i = 0; i < S.size(); i++) { Q be = dotp(Yv[i], d) / dotp(S[i], Yv[i]); for (size_t k = 0; k < d.size(); k++) d[k] += (al[i] - be) * S[i][k]; }
        Q gd = -dotp(g, d);
        if (gd >= 0) { S.clear(); Yv.clear(); d = g; gd = -dotp(g, g); }
        Q t = 1, fn = 0; V yn(y.size());
        bool ok = false;
        for (int ls = 0; ls < 40; ls++) {
            for (size_t k = 0; k < y.size(); k++) yn[k] = y[k] - t * d[k];
            fn = obj(yn, gn);
            if (fn <= f + 1e-4Q * t * gd) { ok = true; break; }
            t /= 2;
        }
        if (!ok) { if (S.empty()) break; S.clear(); Yv.clear(); continue; }
        V s(y.size()), yy(y.size());
        for (size_t k = 0; k < y.size(); k++) { s[k] = yn[k] - y[k]; yy[k] = gn[k] - g[k]; }
        if (dotp(s, yy) > 0) { S.push_back(s); Yv.push_back(yy); if ((int)S.size() > mem) { S.erase(S.begin()); Yv.erase(Yv.begin()); } }
        Q df = f - fn;
        y = yn; g = gn; f = fn;
        if (df < 1e-12Q && it > 50) break;
    }
    return f;
}

int main(int argc, char** argv) {
    line = std::string(argv[1]) == "line";
    m = atoi(argv[2]); NN = atoi(argv[3]); L = atoi(argv[4]); delta = atof(argv[5]);
    int seeds = atoi(argv[6]), iters = atoi(argv[7]);
    const char* outf = argc > 8 ? argv[8] : nullptr;
    std::vector<double> st;
    int dup = 1, dil = 1;
    if (argc > 11) {
        FILE* fp = fopen(argv[9], "r"); double v; while (fscanf(fp, "%lf", &v) == 1) st.push_back(v); fclose(fp);
        dup = atoi(argv[10]); dil = atoi(argv[11]);
        L = (int)st.size() / (line ? 1 : 2) * dup * dil;
    }
    if (line) L += L % 2;
    setup();
    int cd = line ? 1 : 2;
    printf("%s m=%d N=%d length=%d delta=%g ; linear value of H/N: %g\n", argv[1], m, NN, L, D(delta), line ? 0.5 : D(W[0]) > 0 ? 1.0 / (1 << m) : 0.0);
    // gradient test
    {
        std::mt19937 R(5); std::normal_distribution<double> nd;
        V y(cd * L), g, g2;
        for (auto& v : y) v = nd(R);
        Q f = obj(y, g); (void)f;
        double worst = 0;
        for (int t = 0; t < 5; t++) {
            int k = R() % y.size(); Q h = 1e-10Q; V z = y; z[k] += h; Q fp = obj(z, g2); z[k] -= 2 * h; Q fm = obj(z, g2);
            Q fd = (fp - fm) / (2 * h); worst = std::max(worst, D(fabsq(fd - g[k]) / (fabsq(g[k]) + 1e-20Q)));
        }
        printf("  gradient test, worst relative error %.1e\n", worst);
    }
    double best = 1e9;
    std::vector<std::pair<double, int>> all;
    V bestx;
    for (int sd = 0; sd < seeds; sd++) {
        std::mt19937 R(1000 + sd);
        std::uniform_real_distribution<double> U(0, 1);
        std::normal_distribution<double> nd;
        V y(cd * L, 0);
        int type = sd % 6;
        double amp0 = pow(10.0, -1.2 * U(R));
        const double pi = 3.14159265358979;
        for (int j = 0; j < L; j++) for (int c = 0; c < cd; c++) y[cd * j + c] = 1e-3 * nd(R);
        int packets = 1 + (int)(U(R) * 6);
        for (int p = 0; p < packets; p++) {
            double cen = L * U(R), wid = L * pow(10.0, -0.3 - 1.5 * U(R)), am = amp0 * pow(10.0, -0.7 * U(R)) * (U(R) < 0.5 ? -1 : 1);
            double fr = (type == 1 ? 6.0 / wid * nd(R) : type == 2 ? 0.6 * nd(R) : 0), ph = 2 * pi * U(R), chirp = (type == 3 ? 3 / wid / wid * nd(R) : 0);
            int om = (int)(U(R) * (line ? 2 : NN));
            for (int j = 0; j < L; j++) {
                double u = (j - cen) / wid, env = type == 4 ? (fabs(u) < 1 ? 1 : exp(-8 * (fabs(u) - 1))) : type == 5 ? 1 / cosh(2 * u) / cosh(2 * u) : exp(-u * u);
                double phase = ph + fr * (j - cen) + chirp * (j - cen) * (j - cen);
                if (line) y[j] += am * env * cos(phase) * ((om && (j & 1)) ? -1 : 1);
                else { double q = phase + 2 * pi * om * j / NN; y[2 * j] += am * env * cos(q); y[2 * j + 1] += am * env * sin(q); }
            }
        }
        if (!st.empty()) {  // restart from a profile
            int l0 = (int)st.size() / cd;
            double pert = sd == 0 ? 0 : 0.02 * pow(10.0, -1.0 + 1.5 * U(R));
            double mx = 0; for (double v : st) mx = std::max(mx, fabs(v));
            for (int j = 0; j < L; j++) for (int c = 0; c < cd; c++) {
                double t = (double)(j % (l0 * dil)) / dil; int i0 = (int)t; double w = t - i0;
                // linear interpolation between sites of the same parity class would lose the pi-component, so smooth data only
                double v = (1 - w) * st[cd * i0 + c] + w * (i0 + 1 < l0 ? st[cd * (i0 + 1) + c] : 0);
                v /= line ? dil * dil : dil;
                v += pert * mx / (line ? dil * dil : dil) * nd(R);
                double dd = D(delta); v = std::max(-0.999 * dd, std::min(0.999 * dd, v));
                y[cd * j + c] = v / sqrt(dd * dd - v * v);
            }
        }
        V g; Q f0 = obj(y, g);
        double r0 = D(expq(f0));
        Q f = lbfgs(y, iters);
        double r = D(expq(f));
        all.push_back({r, sd});
        V x; y2x(y, x);
        if (r < best) { best = r; bestx = x; }
        if (sd < 12) { Q mx = 0; for (auto v : x) mx = std::max(mx, fabsq(v)); printf("  seed %d type %d: start %.4f  end %.6f  |x|_oo=%.3f\n", sd, type, r0, r, D(mx)); fflush(stdout); }
    }
    if (outf) { FILE* fp = fopen(outf, "w"); for (auto v : bestx) fprintf(fp, "%.17g\n", D(v)); fclose(fp); }
    std::sort(all.begin(), all.end());
    printf("  smallest values over %d seeds:", seeds);
    for (int i = 0; i < (int)all.size() && i < 6; i++) printf(" %.6f(seed %d)", all[i].first, all[i].second);
    printf("\n  profile of the best x (every %d-th site):", std::max(1, L / 24));
    for (int j = 0; j < L; j += std::max(1, L / 24)) { if (line) printf(" %.3f", D(bestx[j])); else printf(" %.3f%+.3fi", D(bestx[2 * j]), D(bestx[2 * j + 1])); }
    printf("\n");
    return 0;
}
