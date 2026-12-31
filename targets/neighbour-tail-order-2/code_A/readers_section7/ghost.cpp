// Curated by Paata Ivanisvili
// nearly degenerate channels ("ghost" of a merged saddle / local maximum on the real axis): |F| passes through 1 on the leg.
// checks Lemma 14 (i),(iii) and the relation rho(stop) = -1/2 log|phi| + O(1) there.
#include "sep.h"
int main(int argc, char** argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 4;
    std::mt19937_64 gen(argc > 2 ? atoi(argv[2]) : 5);
    std::normal_distribution<double> nd(0, 1);
    int found = 0;
    for (int it = 0; it < 40000 && found < nmax; ++it) {
        Fn f, p; R sc = 1;
        for (int k = 0; k <= 45; ++k) { if (k) sc /= std::sqrt((R)k); f.a.push_back(C((R)nd(gen) * sc, 0)); p.a.push_back(C((R)nd(gen) * sc, 0)); }
        Fn g2 = gef(gen, 45);
        vector<R> cp; R h = 0.01L, pv = 0;
        for (R x = -2.5L; x <= 2.5L; x += h) { R v = f.X(C(x, 0)).real(); if (x > -2.5L && v * pv < 0 && std::abs(v) < 2 && std::abs(pv) < 2) cp.push_back(x - h / 2); pv = v; }
        for (size_t i = 0; i < cp.size() && found < nmax; ++i)
            for (int dir = -1; dir <= 1; dir += 2) {
                int j = (int)i + dir, l = (int)i + 2 * dir;
                if (j < 0 || l < 0 || j >= (int)cp.size() || l >= (int)cp.size()) continue;
                R s = cp[i], s1 = cp[j], p1 = cp[l];
                if (!(f.F(C(s, 0)).real() < -1.05L && f.F(C(s1, 0)).real() > 1 && f.F(C(p1, 0)).real() < 1) || std::abs(s - s1) < 0.4L || std::abs(p1 - s1) > 0.8L) continue;
                R sg = f.val(C(s, 0)).real();
                R lo0 = s + dir * 0.4L * std::abs(s1 - s), hi0 = p1 + dir * 0.25L;
                auto mm = [&](R t, bool& ok) { Fn q = comb(f, p, t); R m = 1e9; ok = true; for (int k = 0; k <= 300; ++k) { R x = lo0 + (hi0 - lo0) * k / 300; if (q.val(C(x, 0)).real() * sg <= 0) ok = false; m = std::min(m, dir * q.X(C(x, 0)).real()); }
                    for (int k = 0; k <= 60; ++k) if (q.val(C(s + (hi0 - s) * k / 60, 0)).real() * sg <= 0) ok = false; return m; };
                bool ok; if (mm(0, ok) >= 0 || !ok) continue;
                R tg = 0; bool got = false;
                for (int k = 1; k <= 15 && !got; ++k) for (int q = -1; q <= 1; q += 2) { R t = q * 0.02L * k; if (mm(t, ok) > 0.02L && ok) { tg = t; got = true; break; } }
                if (!got) continue;
                R eps = 0.012L, lo = 0, hi = tg; for (int k = 0; k < 60; ++k) { R m = (lo + hi) / 2; bool o; if (mm(m, o) > eps) hi = m; else lo = m; }
                Fn b = comb(f, p, hi); C sb(s, 0); if (!newton(b, sb) || std::abs(sb - s) > 0.3L || b.F(sb).real() > -1.02L) continue;
                ++found; C e0(dir, 0);
                auto clock = [&](const Fn& q, C st, C e) { Path P = run(q, st + (R)1e-7L * e, 0, 60, [&](R, C z) { return std::abs(z - st) > 0.05L; }, 1, 1e-17L, 0.02L); size_t n = P.t.size(); R lo = 0, hi = P.t[n - 1] - P.t[n - 2], er;
                    for (int k = 0; k < 60; ++k) { R m = (lo + hi) / 2; if (std::abs(gbs(q, P.z[n - 2], m, er) - st) > 0.05L) hi = m; else lo = m; } return P.t[n - 2] + hi; };
                R t0 = clock(b, sb, e0);
                Path B = run(b, sb + (R)1e-7L * e0, 0, t0 + 200, [&](R, C z) { return z.real() * dir > hi0 * dir || b.size(z) < 0.03L; }, 1, 1e-17L, 0.02L);
                // where is x minimal, |F| there and at the end
                size_t n = B.t.size(), jm = 0; R mx = 9; for (size_t k = 0; k < n; ++k) if (B.t[k] > t0 + 0.4L) { R x = std::abs(b.X(B.z[k])); if (x < mx) mx = x, jm = k; }
                size_t ia = jm; while (ia > 0 && std::abs(b.X(B.z[ia])) < 0.06L) --ia;
                size_t i2 = std::min(n - 1, jm + (jm - ia)); 
                R ra = B.t[ia] - t0, r2 = B.t[i2] - t0; C pa = B.z[ia], p2 = B.z[i2], xa = b.X(pa); R rhoa = ra - std::log(std::abs(xa));
                printf("\n#%d F(s)=%.2Lf channel: min x=%.3Lf at r=%.2Lf; leg r_a=%.2Lf (|F|=%.3Lf) ... r_2=%.2Lf (|F|=%.3Lf), rho(r_2)=%.2Lf\n", found, b.F(sb).real(), mx, B.t[jm] - t0, ra, std::abs(b.F(pa)), r2, std::abs(b.F(p2)), r2 - std::log(std::abs(b.X(p2))));
                auto cross = [&](const Fn& q, C z, R dt) { for (int k = 0; k < 40; ++k) { Path w = run(q, z, 0, std::abs(dt), [&](R, C zz) { return q.size(zz) < 0.02L || std::abs(zz) > 5; }, dt > 0 ? 1 : -1, 1e-18L, 0.02L); z = w.z.back(); if (q.size(z) < 0.021L || std::abs(z) > 4.9L) return (R)NAN;
                        dt = -((z - pa) * std::conj(xa)).real() / (q.X(z) * std::conj(xa)).real(); if (std::abs(dt) < 1e-13L) { z += dt * q.X(z); break; } } return ((z - pa) * std::conj(I * xa)).real() / std::norm(xa); };
                for (R th : {1e-4L, 1e-6L, 1e-8L, 1e-10L, 1e-12L, 1e-14L}) {
                    Fn q = comb(b, g2, th); C st = sb; newton(q, st); C e = unst(q, st); if ((e * std::conj(e0)).real() < 0) e = -e;
                    R om = cross(q, st + (R)1e-7L * e, t0 + ra), omW = cross(q, p2, -(r2 - ra)), phi = std::exp(-2 * rhoa) * (om - omW), tq = clock(q, st, e);
                    Path Q = run(q, st + (R)1e-7L * e, 0, 200, [&](R, C z) { return q.size(z) < 0.03L || std::abs(z) > 4.5L; }, 1, 1e-16L, 0.02L);
                    R cold = 1, rs = -1, xs = 0, Fs = 0, I1 = 0, Ip = 0, wi = 0, mumax = -9; bool after = false;
                    for (size_t k = 0; k + 1 < Q.t.size(); ++k) {
                        R r = Q.t[k] - tq; if (r < ra - 0.05L) continue;
                        C X = q.X(Q.z[k]), F = q.F(Q.z[k]); R x = std::abs(X), cR = (F * X * X).real() / (x * x), mu = 1 - std::abs(F);
                        if (mu > 0) { R K3 = std::abs(q.F1(Q.z[k])); for (int rep = 0; rep < 3; ++rep) { R rr = mu / (2 * K3), K = K3; for (int a = 0; a < 12; ++a) K = std::max(K, std::abs(q.F1(Q.z[k] + rr * std::polar((R)1, (R)a * 0.5235987755983L)))); K3 = K; }
                            wi = std::max(wi, mu * mu / (8 * K3 * x)); mumax = std::max(mumax, mu); }
                        if (rs < 0 && cold > 0 && cR <= 0) rs = r, xs = x, Fs = std::abs(F), after = true;
                        cold = cR;
                        if (after) { R dt = Q.t[k + 1] - Q.t[k]; I1 += dt * (1 + cR); Ip += dt * std::max((R)0, 1 + cR); if (x > 0.15L) after = false; }
                    }
                    printf("  th=%.0Le phi=%9.2Le stop r=%6.2Lf x=%.3Lf |F|=%.3Lf rho=%.3Lf -.5log|phi|=%.3Lf | int(1+c_R) after stop=%.3Lf, pos.part %.3Lf | max mu=%.3Lf max mu^2/(8K3x)=%.3Lf\n", th, phi, rs, xs, Fs, rs - std::log(xs), -0.5L * std::log(std::abs(phi)), I1, Ip, mumax, wi);
                }
                fflush(stdout);
            }
    }
}
