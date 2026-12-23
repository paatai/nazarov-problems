// reads configurations: "N", then N lines "re im w" ("inf 0 w" for infinity); prints saddles with their edges, loops, degrees
#include "skel.hpp"
#include <cstring>
int main() {
    int N; while (scanf("%d", &N) == 1) {
        Pot P; std::vector<cd> z; char s[64]; double im, w;
        for (int i = 0; i < N; i++) { if (scanf("%63s %lf %lf", s, &im, &w) != 3) return 1; bool inf = !strcmp(s, "inf"); cd c(inf ? 1e300 : atof(s), im); z.push_back(c); P.a.push_back(inf ? V3{0, 0, 1} : lift(c)); P.w.push_back(w); }
        std::vector<V3> ex; for (int i = 0; i < N; i++) for (int j = 0; j < i; j++) {
            V3 d = P.a[i] - P.a[j], c = cross(P.a[i], d); double L = nrm(d); for (double q : {0.2, 0.5, 0.8}) for (double r : {-0.3, 0.0, 0.3}) ex.push_back(unit(P.a[j] + q * d + (r * L / (nrm(c) + 1e-300)) * c)); }
        for (int i = 0; i < 200; i++) ex.push_back(lift(std::polar(0.002 * std::pow(1.03, i), 0.7 * i)));
        for (double r : {0.7, 0.8, 0.866, 0.9, 1.0, 1.1, 1.22, 1.4, 1.6, 1.732}) for (int i = 0; i < 90; i++) ex.push_back(lift(std::polar(r, 2 * M_PI * i / 90)));
        Graph g = skeleton(P, 1500, ex); double W = 0; for (double x : P.w) W += x;
        printf("points %d (total weight %.0f), %s, saddles %d, index count %s, loops of G: %d, double edges: %d\n", N, W, degs(g).c_str(), g.S, g.ok ? "ok" : "FAILS", loops(g), multi(g));
        int e = 0; for (auto& c : g.C) if (!c.type) { auto E = g.G[e], K = g.K[e]; e++; cd q = chart(c.x); if (N <= 13 || E.first == E.second)
            printf("   saddle z=(%.6f,%.6f) eigenvalues %.3f %.3f: edge of G %d-%d, edge of K %d-%d%s\n", q.real(), q.imag(), c.lam[0], c.lam[1], E.first, E.second, K.first, K.second, E.first == E.second ? "  LOOP" : ""); }
    }
}
