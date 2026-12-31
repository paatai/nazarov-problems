// Curated by Paata Ivanisvili
// Lemma 18(c): Im V^{f'}_{g'}(t') against Im V^{f}_{g'}(t) at a slow stop, f'=f+th*g ; relative change should be O(th*e^{rho(t)})
// Also (7.8) at the stop: e^{-2rho} omega_th = th Im V_g + O(th^2 ...)
#include "sep.h"
struct Out { R t, x, rho; C V; bool ok; C z; };
int main(int argc, char** argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 5;
    std::mt19937_64 gen(argc > 2 ? atoi(argv[2]) : 5);
    std::normal_distribution<double> nd(0, 1);
    int found = 0;
    for (int it = 0; it < 20000 && found < nmax; ++it) {
        Fn f;
        R sc = 1;
        for (int k = 0; k <= 45; ++k) { if (k) sc /= std::sqrt((R)k); f.a.push_back(C((R)nd(gen) * sc, 0)); }
        Fn g2 = gef(gen, 45), g = gef(gen, 45), gp = gef(gen, 45);
        vector<R> cp; R h = 0.01L, pv = 0;
        for (R x = -2.5L; x <= 2.5L; x += h) {
            R v = f.X(C(x, 0)).real();
            if (x > -2.5L && v * pv < 0 && std::abs(v) < 2 && std::abs(pv) < 2) {
                R lo = x - h, hi = x, vl = pv;
                for (int k = 0; k < 80; ++k) { R m = (lo + hi) / 2, vm = f.X(C(m, 0)).real(); if (vm * vl > 0) lo = m; else hi = m; }
                cp.push_back(lo);
            }
            pv = v;
        }
        for (size_t i = 0; i < cp.size() && found < nmax; ++i)
            for (int dir = -1; dir <= 1; dir += 2) {
                int j = (int)i + dir;
                if (j < 0 || j >= (int)cp.size()) continue;
                R s = cp[i], s1 = cp[j], F0 = f.F(C(s, 0)).real(), F1 = f.F(C(s1, 0)).real();
                if (!(F0 < -1.05L && F1 > 1.3L && F1 < 4) || std::abs(s - s1) < 0.3L) continue;
                R sg = f.val(C(s, 0)).real(); bool zero = false;
                for (int k = 0; k <= 200; ++k) if (f.val(C(s + (s1 - s) * k / 200, 0)).real() * sg <= 0) zero = true;
                if (zero) continue;
                C e0(dir, 0);
                // V up to the stop near s1, for function q, direction w
                auto toStop = [&](const Fn& q, const Fn& w) {
                    Out o; o.ok = false;
                    C st(s, 0); newton(q, st);
                    C e = unst(q, st); if ((e * std::conj(e0)).real() < 0) e = -e;
                    Path P = run(q, st + (R)1e-6L * e, 0, 60, [&](R, C z) { return q.size(z) < 0.03L || std::abs(z) > 4.5L; }, 1, 1e-17L, 0.004L);
                    // clock
                    R tq = -1; size_t i0 = 0;
                    for (size_t k = 1; k < P.t.size(); ++k) if (std::abs(P.z[k] - st) > 0.05L) {
                        R lo = 0, hi = P.t[k] - P.t[k - 1], er;
                        for (int m = 0; m < 60; ++m) { R mm = (lo + hi) / 2; if (std::abs(gbs(q, P.z[k - 1], mm, er) - st) > 0.05L) hi = mm; else lo = mm; }
                        tq = P.t[k - 1] + hi; i0 = k; break;
                    }
                    if (tq < 0) return o;
                    auto H = [&](C z) { return w.val(z) / q.val(z); };
                    // V(r) = e^{-2r}(h(r)-h(s)) + 2 int e^{-2u}(h-h(s)) du ; Simpson with midpoints
                    C hs = H(st); C S = 0;
                    R cold = 1;
                    for (size_t k = 0; k + 1 < P.t.size(); ++k) {
                        R r = P.t[k] - tq, dt = P.t[k + 1] - P.t[k], er;
                        C X = q.X(P.z[k]), F = q.F(P.z[k]); R x = std::abs(X);
                        R cR = (F * X * X).real() / (x * x);
                        if (r > 0.3L && x < 0.1L && cold > 0 && cR <= 0) {
                            // refine the stop between k-1 and k
                            R d0 = P.t[k] - P.t[k - 1], lo = 0, hi = d0;
                            for (int m = 0; m < 60; ++m) { R mm = (lo + hi) / 2; C z = gbs(q, P.z[k - 1], mm, er); C Y = q.X(z), FF = q.F(z); if ((FF * Y * Y).real() > 0) lo = mm; else hi = mm; }
                            C z = gbs(q, P.z[k - 1], hi, er);
                            // correct the integral: subtract part from t_stop to P.t[k]
                            R rs = P.t[k - 1] + hi - tq;
                            R d = P.t[k] - tq - rs; C zm = gbs(q, z, d / 2, er);
                            C part = d / 6 * (std::exp(-2 * rs) * (H(z) - hs) + (R)4 * std::exp(-2 * (rs + d / 2)) * (H(zm) - hs) + std::exp(-2 * r) * (H(P.z[k]) - hs));
                            o.t = rs; o.x = std::abs(q.X(z)); o.rho = rs - std::log(o.x); o.V = std::exp(-2 * rs) * (H(z) - hs) + (R)2 * (S - part); o.ok = true; o.z = z;
                            return o;
                        }
                        cold = cR;
                        C zm = gbs(q, P.z[k], dt / 2, er);
                        S += dt / 6 * (std::exp(-2 * r) * (H(P.z[k]) - hs) + (R)4 * std::exp(-2 * (r + dt / 2)) * (H(zm) - hs) + std::exp(-2 * (r + dt)) * (H(P.z[k + 1]) - hs));
                    }
                    return o;
                };
                bool any = false;
                for (R off : {1e-6L, 1e-8L, 1e-10L}) {
                    Fn b = comb(f, g2, off);
                    Out A = toStop(b, gp);
                    if (!A.ok) continue;
                    if (!any) { any = true; ++found; printf("\n#%d F(s)=%.2Lf F(s1)=%.2Lf\n", found, F0, F1); }
                    printf(" base offset %.0Le: stop r=%.3Lf x=%.2Le rho=%.3Lf  Im V_g'(t)=%.6Lf\n", off, A.t, A.x, A.rho, A.V.imag());
                    for (R rel : {1e-1L, 1e-2L, 1e-3L}) {
                        // g is generic, not in the box: Im V_g(t)=O(1), so the admissible size of th is e^{-2rho}*small
                        R th = rel * std::exp(-2 * A.rho);
                        Out B = toStop(comb(b, g, th), gp);
                        if (!B.ok) { printf("   th=%.1Le no stop\n", th); continue; }
                        printf("   th=%.1Le (=%.0Le e^{-2rho}): |t'-t|=%.1Le |rho'-rho|=%.1Le  Im V'(t')-Im V(t)=%.2Le   in units e^{-t-rho}: %.2Le\n", th, rel, std::abs(B.t - A.t), std::abs(B.rho - A.rho),
                               B.V.imag() - A.V.imag(), (B.V.imag() - A.V.imag()) * std::exp(A.t + A.rho));
                    }
                }
            }
    }
}
