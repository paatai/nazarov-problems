// Own program for the blind reconstruction: critical points and separatrices of
// U(x) = sum_i w_i log|x-a_i| on the unit sphere; zero graph G and skeleton K.
#pragma once
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <random>
#include <vector>
#include <algorithm>
#include <string>
typedef std::array<double, 3> V3; typedef std::complex<double> cd;
inline V3 operator+(V3 a, V3 b) { return {a[0] + b[0], a[1] + b[1], a[2] + b[2]}; }
inline V3 operator-(V3 a, V3 b) { return {a[0] - b[0], a[1] - b[1], a[2] - b[2]}; }
inline V3 operator*(double s, V3 a) { return {s * a[0], s * a[1], s * a[2]}; }
inline double dot(V3 a, V3 b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
inline double nrm(V3 a) { return std::sqrt(dot(a, a)); }
inline V3 unit(V3 a) { return (1 / nrm(a)) * a; }
inline V3 cross(V3 a, V3 b) { return {a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]}; }
inline V3 lift(cd z) { double n = std::norm(z); return {2 * z.real() / (1 + n), 2 * z.imag() / (1 + n), (n - 1) / (1 + n)}; }  // 0 -> south pole
inline cd chart(V3 x) { return cd(x[0], x[1]) / (1 - x[2]); }

struct Crit { V3 x; int type; double lam[2]; V3 dir[2]; double val; };     // type 1: maximum, 0: saddle; dir[0]: ascending, dir[1]: descending

struct Pot {
    std::vector<V3> a; std::vector<double> w;
    double U(V3 x) const { double s = 0; for (size_t i = 0; i < a.size(); i++) s += w[i] * std::log(nrm(x - a[i])); return s; }
    V3 grad(V3 x) const {
        V3 g = {0, 0, 0};
        for (size_t i = 0; i < a.size(); i++) { V3 d = x - a[i]; double q = dot(d, d), c = 1 - q / 2; g = g - (w[i] / q) * (a[i] - c * x); }
        return g;
    }
    void hess(V3 x, V3 e, V3 f, double H[3]) const {
        H[0] = H[1] = H[2] = 0;
        for (size_t i = 0; i < a.size(); i++) {
            V3 d = x - a[i]; double q = dot(d, d), c = 1 - q / 2, f1 = -1 / q, f2 = -2 / (q * q), u = dot(a[i], e), v = dot(a[i], f);
            H[0] += w[i] * (f2 * u * u - c * f1); H[1] += w[i] * f2 * u * v; H[2] += w[i] * (f2 * v * v - c * f1);
        }
    }
    static void frame(V3 x, V3& e, V3& f) { V3 h = std::fabs(x[0]) < 0.6 ? V3{1, 0, 0} : V3{0, 1, 0}; e = unit(h - dot(h, x) * x); f = cross(x, e); }
    double sep(V3 x) const { double m = 9; for (auto& p : a) m = std::min(m, nrm(x - p)); return m; }

    std::vector<Crit> critical(int starts, std::vector<V3> extra = {}) const {
        std::vector<Crit> C; std::vector<V3> S = extra; double ga = M_PI * (3 - std::sqrt(5.0));
        for (int i = 0; i < starts; i++) { double z = 1 - 2 * (i + .5) / starts, r = std::sqrt(1 - z * z); S.push_back({r * std::cos(ga * i), r * std::sin(ga * i), z}); }
        for (V3 x : S) {
            bool ok = false;
            for (int it = 0; it < 80; it++) {
                V3 g = grad(x), e, f; frame(x, e, f); double H[3]; hess(x, e, f, H); double D = H[0] * H[2] - H[1] * H[1], g1 = dot(g, e), g2 = dot(g, f);
                double s1 = -(H[2] * g1 - H[1] * g2) / D, s2 = -(-H[1] * g1 + H[0] * g2) / D, L = std::hypot(s1, s2), lim = 0.3 * std::min(1.0, sep(x));
                if (!(L < 1e9)) break;
                if (L > lim) { s1 *= lim / L; s2 *= lim / L; }
                x = unit(x + s1 * e + s2 * f); if (L < 1e-13) { ok = true; break; }
            }
            if (!ok || nrm(grad(x)) > 1e-7 * (1 + 1 / sep(x))) continue;
            bool dup = false; for (auto& c : C) if (nrm(c.x - x) < 1e-7 * std::min(1.0, 1e3 * sep(x))) dup = true;
            if (dup) continue;
            Crit c; c.x = x; c.val = U(x); V3 e, f; frame(x, e, f); double H[3]; hess(x, e, f, H);
            double tr = H[0] + H[2], di = std::sqrt((H[0] - H[2]) * (H[0] - H[2]) + 4 * H[1] * H[1]); c.lam[0] = (tr + di) / 2; c.lam[1] = (tr - di) / 2; c.type = c.lam[0] < 0;
            double th = 0.5 * std::atan2(2 * H[1], H[0] - H[2]); c.dir[0] = std::cos(th) * e + std::sin(th) * f; c.dir[1] = -std::sin(th) * e + std::cos(th) * f; C.push_back(c);
        }
        return C;
    }
    // follow sgn*grad U from x; returns index of the sink (sgn=-1) or of the maximum (sgn=+1), -1 if undecided; path optional
    int follow(V3 x, int sgn, const std::vector<Crit>& C, std::vector<V3>* path = nullptr) const {
        for (long it = 0; it < 400000; it++) {
            double d = sep(x);
            if (sgn < 0) for (size_t i = 0; i < a.size(); i++) if (nrm(x - a[i]) == d) {
                V3 g = {0, 0, 0}; for (size_t j = 0; j < a.size(); j++) if (j != i) g = g + (w[j] / nrm(x - a[j])) * V3{1, 0, 0};
                if (d * g[0] < 0.2 * w[i] && d < 0.2) { if (path) path->push_back(a[i]); return i; } }
            if (sgn > 0) for (size_t i = 0; i < C.size(); i++) if (C[i].type == 1 && nrm(C[i].x - x) < 1e-3 * std::min(1.0, sep(C[i].x))) { if (path) path->push_back(C[i].x); return i; }
            double m = 9; for (auto& c : C) m = std::min(m, nrm(c.x - x)); double h = std::min(0.02, 0.05 * d); h = std::min(h, std::max(0.1 * m, 1e-9));
            auto F = [&](V3 y) { y = unit(y); V3 g = grad(y); return (sgn / nrm(g)) * g; };
            V3 k1 = F(x), k2 = F(x + (h / 2) * k1), k3 = F(x + (h / 2) * k2), k4 = F(x + h * k3); x = unit(x + (h / 6) * (k1 + 2.0 * k2 + 2.0 * k3 + k4));
            if (path) path->push_back(x);
        }
        return -1;
    }
};

struct Graph { int N, M, S; bool ok; std::vector<std::pair<int, int>> G, K; std::vector<Crit> C; std::vector<int> degK; };

inline Graph skeleton(const Pot& P, int starts = 400, std::vector<V3> extra = {}) {
    Graph g; g.N = P.a.size(); g.C = P.critical(starts, extra); g.M = g.S = 0; for (auto& c : g.C) (c.type ? g.M : g.S)++;
    g.ok = g.S == g.N + g.M - 2; g.degK.assign(g.C.size(), 0);
    for (auto& c : g.C) if (!c.type) {
        double e = 1e-4 * std::min(1.0, P.sep(c.x)); int r[4];
        for (int s = 0; s < 2; s++) { double q = s ? -e : e; r[s] = P.follow(unit(c.x + q * c.dir[1]), -1, g.C); r[2 + s] = P.follow(unit(c.x + q * c.dir[0]), 1, g.C); }
        for (int i = 0; i < 4; i++) if (r[i] < 0) g.ok = false;
        g.G.push_back({std::min(r[0], r[1]), std::max(r[0], r[1])}); g.K.push_back({std::min(r[2], r[3]), std::max(r[2], r[3])});
        if (r[2] >= 0) g.degK[r[2]]++; if (r[3] >= 0) g.degK[r[3]]++;
    }
    return g;
}
inline std::string degs(const Graph& g) {
    std::vector<int> d(g.N, 0), k; for (auto& e : g.G) { if (e.first >= 0) d[e.first]++; if (e.second >= 0) d[e.second]++; }
    for (size_t i = 0; i < g.C.size(); i++) if (g.C[i].type) k.push_back(g.degK[i]);
    std::sort(d.rbegin(), d.rend()); std::sort(k.rbegin(), k.rend()); std::string s = "M=" + std::to_string(g.M) + " degG=(";
    for (int x : d) s += std::to_string(x) + ","; s.back() = ')'; s += " degK=("; for (int x : k) s += std::to_string(x) + ","; s.back() = ')'; return s;
}
inline int multi(const Graph& g) { auto E = g.G; std::sort(E.begin(), E.end()); int m = 0; for (size_t i = 1; i < E.size(); i++) if (E[i] == E[i - 1] && E[i].first != E[i].second) m++; return m; }
inline int loops(const Graph& g) { int m = 0; for (auto& e : g.G) m += e.first == e.second; return m; }
