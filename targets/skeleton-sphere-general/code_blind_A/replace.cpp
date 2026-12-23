// Theorem 1 as a statement on labelled graphs: random weighted configurations (a_j,n_j), random polynomials q_j, random angles phi_j.
// Prediction: every end of an edge of G_0 that arrives at a_j in the direction theta (chart centred at a_j) is attached to the zero of q_j
// to which the descending trajectory of log|q_j| from infinity in the direction theta - phi_j converges; plus the edges of T(q_j).
#include "skel.hpp"
struct Frame { V3 e, f, a; cd to(V3 x) const { return cd(dot(x, e), dot(x, f)) / (1 + dot(x, a)); }
    V3 from(cd z) const { double n = std::norm(z); return (1 / (1 + n)) * (2 * z.real() * e + 2 * z.imag() * f + (1 - n) * a); } };
int planar(const std::vector<cd>& b, cd z) {                       // descending trajectory of log|q| from z; index of the zero
    for (int it = 0; it < 200000; it++) {
        double d = 1e9, s = 1e9; int k = 0; for (size_t i = 0; i < b.size(); i++) if (std::abs(z - b[i]) < d) d = std::abs(z - b[i]), k = i;
        for (size_t i = 0; i < b.size(); i++) if ((int)i != k) s = std::min(s, std::abs(b[k] - b[i])); if (b.size() == 1 || d < 0.02 * s) return k;
        auto F = [&](cd y) { cd g = 0; for (cd c : b) g += 1.0 / (y - c); g = std::conj(g); return -g / std::abs(g); };
        double h = 0.02 * d; cd k1 = F(z), k2 = F(z + h / 2 * k1), k3 = F(z + h / 2 * k2), k4 = F(z + h * k3); z += h / 6 * (k1 + 2.0 * k2 + 2.0 * k3 + k4);
    }
    return -1;
}
std::vector<cd> critq(const std::vector<cd>& b) {                    // zeros of q'/q by Newton from many points
    std::vector<cd> c; for (int s = 0; s < 400 && c.size() + 1 < b.size(); s++) {
        cd z = std::polar(1.2 * std::sqrt((s + .5) / 400), 2.399963 * s); bool ok = false;
        for (int i = 0; i < 100; i++) { cd f = 0, g = 0; for (cd x : b) f += 1.0 / (z - x), g -= 1.0 / ((z - x) * (z - x)); cd st = f / g; if (std::abs(st) > .2) st *= .2 / std::abs(st); z -= st; if (std::abs(st) < 1e-14) { ok = true; break; } }
        if (!ok || std::abs(z) > 3) continue; bool dup = false; for (cd x : c) dup |= std::abs(x - z) < 1e-8; if (!dup) c.push_back(z); }
    return c;
}
int main(int argc, char** argv) {
    int trials = argc > 1 ? atoi(argv[1]) : 40; double T = argc > 2 ? atof(argv[2]) : 1e-3; std::mt19937_64 R(11); std::normal_distribution<double> G; std::uniform_real_distribution<double> u(0, 1);
    int good = 0, bad = 0, skip = 0, wrong = 0;
    for (int tr = 0; tr < trials; tr++) {
        int k = 2 + R() % 3; Pot P; for (int i = 0; i < k; i++) { P.a.push_back(unit(V3{G(R), G(R), G(R)})); P.w.push_back(1 + R() % 4); }
        Graph g0 = skeleton(P, 500); if (!g0.ok) { skip++; continue; }
        std::vector<Frame> fr(k); std::vector<std::vector<cd>> q(k); std::vector<int> off(k); std::vector<double> ph(k); int N = 0; bool ok = true; std::vector<std::pair<int, int>> pred; std::vector<V3> ex; double t = T;
        Pot Q; for (int j = 0; j < k; j++) {
            fr[j].a = P.a[j]; Pot::frame(P.a[j], fr[j].e, fr[j].f); int n = P.w[j]; off[j] = N; N += n; ph[j] = 2 * M_PI * u(R);
            if (n == 1) q[j] = {0}; else for (int i = 0; i < n; i++) q[j].push_back(std::polar(std::sqrt(u(R)), 2 * M_PI * u(R)));
            for (cd b : q[j]) { Q.a.push_back(n == 1 ? P.a[j] : fr[j].from(t * std::polar(1.0, ph[j]) * b)); Q.w.push_back(1); }
            if (n > 1) { auto c = critq(q[j]); if ((int)c.size() != n - 1) ok = false;
                for (cd z : c) { ex.push_back(fr[j].from(t * std::polar(1.0, ph[j]) * z)); cd h = 0; for (cd b : q[j]) h -= 1.0 / ((z - b) * (z - b)); cd dir = cd(0, 1) / std::sqrt(h); dir *= 1e-5 / std::abs(dir);   // descending direction: h dir^2 < 0
                    int x = planar(q[j], z + dir), y = planar(q[j], z - dir); pred.push_back({std::min(x, y) + off[j], std::max(x, y) + off[j]}); } } }
        for (auto& c : g0.C) { ex.push_back(c.x); if (!c.type) { int r[2]; for (int s = 0; s < 2; s++) { std::vector<V3> path; double e = s ? -1e-5 : 1e-5; int j = P.follow(unit(c.x + e * c.dir[1]), -1, g0.C, &path);
                V3 x = path[path.size() - 2]; for (int i = 0; i < 4000 && nrm(x - P.a[j]) > 1e-6; i++) { V3 g = P.grad(x); x = unit(x - (0.02 * nrm(x - P.a[j]) / nrm(g)) * g); }
                r[s] = off[j] + planar(q[j], 1e4 * std::polar(1.0, std::arg(fr[j].to(x)) - ph[j])); } pred.push_back({std::min(r[0], r[1]), std::max(r[0], r[1])}); } }
        if (!ok) { skip++; continue; }
        Graph g = skeleton(Q, 500, ex); auto A = g.G; std::sort(A.begin(), A.end()); std::sort(pred.begin(), pred.end());
        if (!g.ok) { bad++; continue; } if (A == pred && g.M == g0.M) good++; else { wrong++; printf("mismatch in trial %d: N=%d k=%d M0=%d M=%d\n", tr, N, k, g0.M, g.M); }
    }
    printf("t = %g, trials %d: labelled zero graph and number of maxima as predicted: %d, mismatches: %d, undecided: %d, skipped bases: %d\n", T, trials, good, wrong, bad, skip);
}
