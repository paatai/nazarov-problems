// N = 4: the explicit family of Theorem 4 and a random survey of the zero graphs
#include "skel.hpp"
#include <map>
void show(const char* s, const Graph& g) {
    printf("%s: %s, saddles %d, index count %s, edges of G:", s, degs(g).c_str(), g.S, g.ok ? "ok" : "FAILS"); for (auto& e : g.G) printf(" %d-%d", e.first, e.second);
    printf("; edges of K:"); for (auto& e : g.K) printf(" %d-%d", e.first, e.second); printf("\n");
}
int main(int argc, char** argv) {
    long n = argc > 1 ? atol(argv[1]) : 2000;
    // weights (2,1,n2): p1 = t^2 d - it (weight 2), p2 = t^2 d + 2it (weight 1), infinity (weight n2); r*^2 = 3/n2, d = 4 cos(psi)/r*
    for (int n2 : {1, 2, 4}) for (double t : {0.03, 0.01, 0.003}) {
        double psi = n2 == 1 ? 0.35 : 0.6 / n2 + 0.1, rs = std::sqrt(3.0 / n2), d = 4 * std::cos(psi) / rs; Pot P; P.a = {lift(cd(t * t * d, -t)), lift(cd(t * t * d, 2 * t)), V3{0, 0, 1}}; P.w = {2, 1, (double)n2};
        std::vector<V3> ex; for (int i = 0; i < 60; i++) { ex.push_back(lift(std::polar(rs, 2 * M_PI * i / 60))); ex.push_back(lift(cd(0, t * (0.3 + 0.03 * i)))); }
        char b[99]; snprintf(b, 99, "weights (2,1,%d), t=%.2f, psi=%.3f", n2, t, psi); show(b, skeleton(P, 400, ex));
        if (n2 == 1) for (double e : {0.3, 0.1}) {                     // split p1 into p1 +- e t v; the legs arrive at p1 around the direction pi/4
            Pot Q; cd p1(t * t * d, -t), v = std::polar(1.0, M_PI / 4); Q.a = {lift(p1 + e * t * v), lift(p1 - e * t * v), P.a[1], P.a[2]}; Q.w = {1, 1, 1, 1};
            for (int i = -30; i <= 30; i++) ex.push_back(lift(p1 + cd(0.0, 1.0) * v * (e * t * i / 30.0))); ex.push_back(lift(p1));
            snprintf(b, 99, "   four simple points, t=%.2f, e=%.2f", t, e); show(b, skeleton(Q, 400, ex)); }
    }
    std::mt19937_64 R(5); std::normal_distribution<double> G; std::map<std::string, long> cnt; std::map<std::string, Pot> first; long bad = 0;
    for (long i = 0; i < n; i++) {
        Pot P; for (int j = 0; j < 4; j++) P.a.push_back(unit(V3{G(R), G(R), G(R)})); P.w = {1, 1, 1, 1}; Graph g = skeleton(P, 300);
        if (!g.ok) { bad++; continue; }
        std::string s = degs(g) + " multi=" + std::to_string(multi(g)) + " loops=" + std::to_string(loops(g)); if (!cnt[s]++) first[s] = P; }
    printf("random uniform configurations of 4 points: %ld, discarded (index count or undecided): %ld\n", n, bad);
    for (auto& c : cnt) { printf("  %8ld  %s   e.g.", c.second, c.first.c_str()); for (auto& p : first[c.first].a) { cd z = chart(p); printf(" (%.4f,%.4f)", z.real(), z.imag()); } printf("\n"); }
}
