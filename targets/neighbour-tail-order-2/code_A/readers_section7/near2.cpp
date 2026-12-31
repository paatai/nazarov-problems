// Curated by Paata Ivanisvili
// exact saddle connections: real entire f, real axis invariant; s (F<-1) -> s1 (F>1) along the real axis.
// complex perturbations th*g2; compare rho_theta(stop) with -1/2 log|phi(theta)| (Lemma 18(b)), and Lemma 14 at the stop.
#include "sep.h"
int main(int argc, char** argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 6;
    std::mt19937_64 gen(argc > 2 ? atoi(argv[2]) : 5);
    std::normal_distribution<double> nd(0, 1);
    int found = 0;
    for (int it = 0; it < 20000 && found < nmax; ++it) {
        Fn f;
        R sc = 1;
        for (int k = 0; k <= 45; ++k) {
            if (k) sc /= std::sqrt((R)k);
            f.a.push_back(C((R)nd(gen) * sc, 0));
        }
        Fn g2 = gef(gen, 45);
        // critical points on the real axis in [-2.5,2.5]
        vector<R> cp;
        R h = 0.01L, pv = 0;
        for (R x = -2.5L; x <= 2.5L; x += h) {
            R v = f.X(C(x, 0)).real();
            if (x > -2.5L && v * pv < 0 && std::abs(v) < 2 && std::abs(pv) < 2) {
                R lo = x - h, hi = x, vl = pv;
                for (int k = 0; k < 80; ++k) {
                    R m = (lo + hi) / 2, vm = f.X(C(m, 0)).real();
                    if (vm * vl > 0) lo = m;
                    else hi = m;
                }
                cp.push_back(lo);
            }
            pv = v;
        }
        for (size_t i = 0; i < cp.size() && found < nmax; ++i)
            for (int dir = -1; dir <= 1; dir += 2) {
                int j = (int)i + dir;
                if (j < 0 || j >= (int)cp.size()) continue;
                R s = cp[i], s1 = cp[j];
                R F0 = f.F(C(s, 0)).real(), F1 = f.F(C(s1, 0)).real();
                if (!(F0 < -1.05L && F1 > 1.02L && F1 < 4)) continue;
                bool zero = false;
                R sg = f.val(C(s, 0)).real();
                for (int k = 0; k <= 200; ++k) {
                    R x = s + (s1 - s) * k / 200;
                    if (f.val(C(x, 0)).real() * sg <= 0) zero = true;
                }
                if (zero || std::abs(s - s1) < 0.3L) continue;
                ++found;
                fprintf(stderr,"cand it=%d s=%.3Lf F=%.2Lf s1=%.3Lf F=%.2Lf\n",it,s,F0,s1,F1);
                C e0(dir, 0), sb(s, 0);
                R rad = 0.05L;
                // clock on base curve
                auto clock = [&](const Fn& q, C st, C e, R& t0) {
                    Path p = run(q, st + (R)1e-7L * e, 0, 60, [&](R, C z) { return std::abs(z - st) > rad; }, 1, 1e-17L, 0.02L);
                    size_t n = p.t.size();
                    R lo = 0, hi = p.t[n - 1] - p.t[n - 2], er;
                    for (int k = 0; k < 60; ++k) {
                        R m = (lo + hi) / 2;
                        if (std::abs(gbs(q, p.z[n - 2], m, er) - st) > rad) hi = m;
                        else lo = m;
                    }
                    t0 = p.t[n - 2] + hi;
                };
                R t0;
                clock(f, sb, e0, t0);
                fprintf(stderr,"clock ok t0=%.3Lf\n",t0);
                R lamp = F1 - 1;
                Path B = run(f, sb + (R)1e-7L * e0, 0, t0 + 3 + 20 / lamp, [&](R t, C z) { return t > t0 + 0.5L && std::abs(f.X(z)) < 1e-9L; }, 1, 1e-17L, 0.02L);
                fprintf(stderr,"base ok n=%zu\n",B.t.size());
                // r_a: x=0.02 on the final approach; r_2 : x=1e-9 or end
                size_t n = B.t.size(), ia = n - 1;
                while (ia > 0 && std::abs(f.X(B.z[ia])) < 0.05L) --ia;
                R ra = B.t[ia] - t0, r2 = B.t[n - 1] - t0;
                C pa = B.z[ia], p2 = B.z[n - 1], xa = f.X(pa);
                R rhoa = ra - std::log(std::abs(xa)), rho2 = r2 - std::log(std::abs(f.X(p2)));
                printf("\n#%d  F(s)=%.2Lf F(s1)=%.3Lf |s-s1|=%.2Lf  leg r_a=%.2Lf (rho %.2Lf)  r_2=%.2Lf (rho %.2Lf)\n", found, F0, F1, std::abs(s - s1), ra, rhoa, r2, rho2);
                auto cross = [&](const Fn& q, C z, R dt) {
                    for (int k = 0; k < 40; ++k) {
                        Path w = run(q, z, 0, std::abs(dt), [&](R, C zz) { return q.size(zz) < 0.02L || std::abs(zz) > 5; }, dt > 0 ? 1 : -1, 1e-18L, 0.02L);
                        if (q.size(w.z.back()) < 0.021L || std::abs(w.z.back()) > 4.9L) return (R)NAN;
                        z = w.z.back();
                        dt = -((z - pa) * std::conj(xa)).real() / (q.X(z) * std::conj(xa)).real();
                        if (std::abs(dt) < 1e-13L) {
                            z += dt * q.X(z);
                            break;
                        }
                    }
                    return ((z - pa) * std::conj(I * xa)).real() / std::norm(xa);
                };
                for (R th : {1e-3L, -1e-3L, 1e-4L, 1e-5L, -1e-6L, 1e-8L, 1e-10L, 1e-12L}) {
                    Fn q = comb(f, g2, th);
                    C st = sb;
                    newton(q, st);
                    C e = unst(q, st);
                    if ((e * std::conj(e0)).real() < 0) e = -e;
                    R om = cross(q, st + (R)1e-7L * e, t0 + ra);
                    R omW = cross(q, p2, -(r2 - ra));
                    R phi = std::exp(-2 * rhoa) * (om - omW);
                    R tq;
                    clock(q, st, e, tq);
                    Path Q = run(q, st + (R)1e-7L * e, 0, 80 + 40 / lamp, [&](R, C z) { return q.size(z) < 0.03L || std::abs(z) > 4.5L; }, 1, 1e-16L, 0.02L);
                    R cold = 1, rs = -1, xs = 0, I1 = 0, Ip = 0, dc = 0, mumax = -9;
                    bool after = false;
                    for (size_t k = 0; k + 1 < Q.t.size(); ++k) {
                        R r = Q.t[k] - tq;
                        if (r < ra - 0.05L) continue;
                        C X = q.X(Q.z[k]), F = q.F(Q.z[k]);
                        R x = std::abs(X);
                        C c = F * X * X / (x * x);
                        if (rs < 0 && cold > 0 && c.real() <= 0) {
                            rs = r, xs = x, after = true;
                            dc = -2 * c.imag() * c.imag() + (q.F1(Q.z[k]) * X * X * X / (x * x)).real();
                        }
                        cold = c.real();
                        if (x < 0.1L) mumax = std::max(mumax, (1 - std::abs(F)) / std::sqrt(x));
                        if (after) {
                            R dt = Q.t[k + 1] - Q.t[k];
                            I1 += dt * (1 + c.real());
                            Ip += dt * std::max((R)0, 1 + c.real());
                            if (x > 0.05L) after = false;
                        }
                    }
                    R rs_rho = rs - std::log(xs);
                    printf("  th=%8.0Le omega(r_a)=%9.2Le phi=%9.2Le | stop r=%6.2Lf x=%.1Le c_R'=%.2Lf rho=%.3Lf -.5log|phi|=%.3Lf diff=%.3Lf | int(1+c_R)=%.3Lf pos=%.3Lf | max(1-|c|)/x^.5=%.2Lf\n", th, om, phi, rs, xs, dc,
                           rs_rho, -0.5L * std::log(std::abs(phi)), rs_rho + 0.5L * std::log(std::abs(phi)), I1, Ip, mumax);
                }
                fflush(stdout);
            }
    }
}
