// N = 4, configurations close to the degenerate ones (all points in two small clusters at antipodal places): which maps occur?
// The pair (degrees of G, degrees of K) distinguishes the maps with M = 2:
//   digon with: two leaves at one vertex on one side (4,2,1,1),(6,2); on both sides (4,2,1,1),(4,4); a path at one vertex (3,2,2,1),(6,2);
//   one leaf at each vertex, same side (3,3,1,1),(6,2), different sides (3,3,1,1),(4,4); triangle with leaf (3,2,2,1),(5,3); 4-cycle (2,2,2,2),(4,4)
#include "skel.hpp"
#include <map>
int main(int argc, char** argv) {
    long n = argc > 1 ? atol(argv[1]) : 2000; std::mt19937_64 R(argc > 2 ? atoi(argv[2]) : 1); std::normal_distribution<double> G; std::uniform_real_distribution<double> u(0, 1);
    std::map<std::string, long> cnt; std::map<std::string, std::string> first; long bad = 0;
    auto c = [&]() { return cd(G(R), G(R)); };
    for (long i = 0; i < n; i++) {
        double t = 0.03 * std::pow(12.0, u(R)); std::vector<cd> z; bool inf = false; double r = 1;
        if (i % 2) { cd b = t * c(), g = t * c(), d = t * t * 1.5 * c(), e = t * t * 1.5 * c(); z = {d + b, d - b, 1.0 / (e + g), 1.0 / (e - g)}; }
        else { cd a = c(), b = c(), s = (a + b) / 3.0; a -= s; b -= s; cd d = t * t * 2.0 * c(); z = {t * a + d, t * b + d, -t * (a + b) + t * (a + b) - t * a - t * b + d}; inf = true; r = std::sqrt(3.0); }
        Pot P; for (cd x : z) P.a.push_back(lift(x)); if (inf) P.a.push_back({0, 0, 1}); P.w.assign(4, 1.0);
        std::vector<V3> ex; for (int j = 0; j < 72; j++) for (double q : {0.93, 1.0, 1.07}) ex.push_back(lift(std::polar(q * r, 2 * M_PI * j / 72)));
        for (int a = 0; a < 4; a++) for (int b = 0; b < a; b++) { V3 d = P.a[a] - P.a[b], k = cross(P.a[a], d); double L = nrm(d); for (double q : {.2, .5, .8}) for (double h : {-.4, 0., .4}) ex.push_back(unit(P.a[b] + q * d + (h * L / (nrm(k) + 1e-300)) * k)); }
        Graph g = skeleton(P, 60, ex); if (!g.ok) { bad++; continue; }
        std::string s = degs(g) + " multi=" + std::to_string(multi(g)) + " loops=" + std::to_string(loops(g));
        if (!cnt[s]++) { char b[400]; int m = 0; for (auto& p : P.a) { cd y = chart(p); m += snprintf(b + m, 400 - m, " (%.5g,%.5g)", y.real(), y.imag()); } first[s] = b; }
    }
    printf("targeted configurations of 4 points: %ld, discarded: %ld\n", n, bad); for (auto& x : cnt) printf("  %8ld  %-62s e.g.%s\n", x.second, x.first.c_str(), first[x.first].c_str());
}
