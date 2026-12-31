// Curated by Paata Ivanisvili
// Lemma 17 (window) through a deep stop.  Base curve: separatrix with a slow stop t1 (rho(t1) large) that then leaves s1.
// Direction g in the box: Im V_g(t1)=0.  th = kap*e^{-rho(t1)}.  Integrate (7.7) for omega with the base curve; the initial value omega(0)
// is taken from the true separatrix of f+th g.  Report sup |omega|/(|th| e^{rho}) and sup |e^{-2rho}omega - th Im V|/th^2 on [0,r_f].
// Control: generic g (Im V_g(t1)=O(1)) for the same th.
#include "sep.h"
#include <array>
typedef std::array<C, 5> S5;  // z, omega, sigma, Vg, Vga (only V used)
int main(int argc, char** argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 3;
    std::mt19937_64 gen(argc > 2 ? atoi(argv[2]) : 5);
    std::normal_distribution<double> nd(0, 1);
    int found = 0;
    for (int it = 0; it < 20000 && found < nmax; ++it) {
        Fn f; R sc = 1;
        for (int k = 0; k <= 45; ++k) { if (k) sc /= std::sqrt((R)k); f.a.push_back(C((R)nd(gen) * sc, 0)); }
        Fn g2 = gef(gen, 45), ga = gef(gen, 45), gb = gef(gen, 45);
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
                ++found;
                C e0(dir, 0);
                printf("\n#%d F(s)=%.2Lf F(s1)=%.2Lf\n", found, F0, F1);
                for (R off : {1e-6L, 1e-9L}) {
                    Fn b = comb(f, g2, off);
                    C st(s, 0); newton(b, st);
                    C e = unst(b, st); if ((e * std::conj(e0)).real() < 0) e = -e;
                    // base state: start at distance 1e-6, clock at .05
                    Path P = run(b, st + (R)1e-6L * e, 0, 60, [&](R, C z) { return std::abs(z - st) > 0.05L; }, 1, 1e-17L, 0.005L);
                    C z0 = P.z.back(); R t0 = P.t.back();
                    // V(0) for ga, gb: integrate e^{-2u} h' X on the initial piece (Simpson)
                    auto dV = [&](const Fn& w, C z, R r) { C X = b.X(z); C bv = b.val(z); C wv = w.val(z);
                        C b1 = 0, w1 = 0; { C ff = 0; for (int k = 45; k >= 0; --k) { b1 = b1 * z + ff; ff = ff * z + b.a[k]; } ff = 0; for (int k = 45; k >= 0; --k) { w1 = w1 * z + ff; ff = ff * z + w.a[k]; } }
                        return std::exp(-2 * r) * (w1 / bv - wv * b1 / (bv * bv)) * X; };
                    auto V0 = [&](const Fn& w) { R lm = 1 + std::abs(b.F(st)); C S = dV(w, P.z[0], P.t[0] - t0) / (lm - 2); for (size_t k = 0; k + 1 < P.t.size(); ++k) { R d = P.t[k + 1] - P.t[k], er; C zm = gbs(b, P.z[k], d / 2, er);
                            S += d / 6 * (dV(w, P.z[k], P.t[k] - t0) + (R)4 * dV(w, zm, P.t[k] - t0 + d / 2) + dV(w, P.z[k + 1], P.t[k + 1] - t0)); } return S; };
                    // integrate base curve + V to the stop
                    auto march = [&](const Fn& w, R th, C om0, R rstop, bool findstop, C Vstart, R& supom, R& supq, R& rs, R& xs, C& Vs, R& rend) {
                        S5 y = {z0, om0, 0, Vstart, 0};
                        auto rhs = [&](R r, const S5& y) {
                            C z = y[0]; R om = y[1].real(); C X = b.X(z), F = b.F(z); R x = std::abs(X); C c = F * X * X / (x * x);
                            S5 d; d[0] = X; d[3] = dV(w, z, r);
                            if (th != 0) {
                                Fn const& B = b; C Z = z + I * om * X;
                                // X_th(Z)
                                C bv = 0, b1 = 0, wv = 0, w1 = 0; for (int k = 45; k >= 0; --k) { b1 = b1 * Z + bv; bv = bv * Z + B.a[k]; w1 = w1 * Z + wv; wv = wv * Z + w.a[k]; }
                                C XX = Z - std::conj((b1 + th * w1) / (bv + th * wv));
                                C e1 = (XX - X - I * om * X * ((R)1 + std::conj(c))) / X, e2 = std::conj(e1);
                                C ep = e1 + e2, em = e1 - e2; C s1 = (1 - om * c.imag()) / (1 + om * c.imag() + ep / (R)2);
                                d[1] = -om * (1 - c.real()) + s1 * (om * (1 + c.real()) + em / ((R)2 * I)); d[2] = s1 - (R)1;
                            } else d[1] = d[2] = 0;
                            d[4] = 0; return d; };
                        R r = 0, dt = 0.0015L; supom = supq = 0; rs = -1; R cold = 1;
                        while (r < rstop) {
                            C X = b.X(y[0]), F = b.F(y[0]); R x = std::abs(X), cR = (F * X * X).real() / (x * x), rho = r - std::log(x);
                            if (findstop && r > 0.3L && x < 0.1L && cold > 0 && cR <= 0) { rs = r; xs = x; Vs = y[3]; }
                            cold = cR;
                            if (th != 0) { R q = std::exp(-2 * rho) * y[1].real(); supom = std::max(supom, std::abs(y[1].real()) / (std::abs(th) * std::exp(rho))); supq = std::max(supq, std::abs(q - th * y[3].imag()) / (th * th)); }
                            if (b.size(y[0]) < 0.1L || (rs > 0 && x > 0.5L)) break;
                            S5 k1 = rhs(r, y), t; for (int m = 0; m < 5; ++m) t[m] = y[m] + dt / 2 * k1[m];
                            S5 k2 = rhs(r + dt / 2, t); for (int m = 0; m < 5; ++m) t[m] = y[m] + dt / 2 * k2[m];
                            S5 k3 = rhs(r + dt / 2, t); for (int m = 0; m < 5; ++m) t[m] = y[m] + dt * k3[m];
                            S5 k4 = rhs(r + dt, t); for (int m = 0; m < 5; ++m) y[m] += dt / 6 * (k1[m] + (R)2 * k2[m] + (R)2 * k3[m] + k4[m]);
                            r += dt;
                        }
                        rend = r;
                    };
                    R a1, a2, rs, xs, rend; C Va, Vb;
                    C Va0 = V0(ga), Vb0 = V0(gb);
                    march(ga, 0, 0, 40, true, Va0, a1, a2, rs, xs, Va, rend);
                    if (rs < 0) { printf("  no stop\n"); continue; }
                    march(gb, 0, 0, 40, true, Vb0, a1, a2, rs, xs, Vb, rend);
                    R rho = rs - std::log(xs), lam = -Va.imag() / Vb.imag();
                    Fn g = comb(ga, gb, lam);
                    printf(" base: stop at r=%.3Lf x=%.1Le rho=%.2Lf, run to r=%.2Lf;  Im V_ga(t1)=%.3Lf Im V_gb(t1)=%.3Lf\n", rs, xs, rho, rend, Va.imag(), Vb.imag());
                    for (int generic = 0; generic < 2; ++generic)
                        for (R kap : {0.1L, 0.01L, 0.001L}) {
                            const Fn& w = generic ? ga : g;
                            R th = kap * std::exp(-rho);
                            Fn q = comb(b, w, th);
                            // true omega(0)
                            C s2 = st; newton(q, s2); C ee = unst(q, s2); if ((ee * std::conj(e0)).real() < 0) ee = -ee;
                            C xa = b.X(z0), z = s2 + (R)1e-6L * ee; R dt = t0;
                            for (int k = 0; k < 40; ++k) { Path W = run(q, z, 0, std::abs(dt), [](R, C) { return false; }, dt > 0 ? 1 : -1, 1e-18L, 0.005L); z = W.z.back();
                                dt = -((z - z0) * std::conj(xa)).real() / (q.X(z) * std::conj(xa)).real(); if (std::abs(dt) < 1e-13L) { z += dt * q.X(z); break; } }
                            R om0 = ((z - z0) * std::conj(I * xa)).real() / std::norm(xa);
                            R so, sq, r1, x1, re; C V1; C Vst = generic ? Va0 : Va0 + lam * Vb0;
                            march(w, th, om0, rend, true, Vst, so, sq, r1, x1, V1, re);
                            printf("  %s th=%.1Le=%.0Le e^{-rho}: sup|omega|/(|th|e^rho)=%.3Le   sup|e^{-2rho}omega-th ImV|/th^2=%.3Le\n", generic ? "generic g" : "g in box ", th, kap, so, sq);
                        }
                }
                fflush(stdout);
            }
    }
}
