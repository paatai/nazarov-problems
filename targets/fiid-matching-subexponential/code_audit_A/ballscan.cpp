// Curated by Paata Ivanisvili
// Hostile audit A of N196: structured attack on Lemma 4.  C = B(o,R) (all vertices of the last sphere have the same parity of
// the distance to o, which in a bipartite graph makes one colour class dominate and gives A-D contacts at every depth), and
// random perturbations of the last layers.  Reported: contact depth as a function of R; Lemma 4 says it is bounded if G is
// not bipartite.  usage: ballscan patch seed trials
#include "ge.hpp"
#include <cmath>
int main(int argc, char** argv) {
    Patch P = read_patch(argv[1]); std::mt19937_64 rng(atoi(argv[2])); int T = atoi(argv[3]);
    auto U = [&]() { return std::uniform_real_distribution<double>(0, 1)(rng); };
    printf("|patch|=%d:", P.n);
    for (int R = 2; R <= P.R - 1; R++) {
        int best = 0, best0 = 0;
        for (int t = 0; t <= T; t++) {
            Matcher M(P.g); double p = t ? U() : 0, q = t ? U() * 0.5 : 0; vector<int> V;
            for (int v = 0; v < P.n; v++) if (P.dist[v] <= R) { double z = 0; if (P.dist[v] == R) z = q; if (P.dist[v] == R - 1) z = p * p; if (U() >= z) { M.in[v] = 1; V.push_back(v); } }
            M.maximum(V); vector<char> lab(P.n, 0); M.gallai_edmonds(V, lab); vector<int> dep; depth_of(P, M.in, dep); int b = 0;
            for (int v : V) if (lab[v] == 1) for (int w : P.g[v]) if (M.in[w] && lab[w] == 2) b = std::max(b, std::min(dep[v], dep[w]));
            best = std::max(best, b); if (t == 0) best0 = b;
        }
        printf(" R=%d:%d/%d", R, best0, best); fflush(stdout);
    }
    printf("\n");
}
