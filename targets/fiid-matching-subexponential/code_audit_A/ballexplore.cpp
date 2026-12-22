// Curated by Paata Ivanisvili
// Hostile audit A of N196: steps (1)-(4) of the proof of Lemma 4, checked literally on C = B(o,R) for every contact edge (y,a0)
// that is deep enough for J >= Jmin steps (all sets E^a then lie inside C).   usage: ballexplore patch r1 r0 Jmin maxedges
#include "explore.hpp"
int main(int argc, char** argv) {
    Patch P = read_patch(argv[1]); int r1 = atoi(argv[2]), r0 = atoi(argv[3]), Jmin = atoi(argv[4]), cap = atoi(argv[5]); bool bip = r0 < 0; if (bip) r0 = 1;
    for (int R = 4; R <= P.R - 1; R++) {
        State S(P); for (int v = 0; v < P.n; v++) if (P.dist[v] <= R) S.M.in[v] = 1; S.rebuild_verts(); S.M.maximum(S.verts); S.eval();
        Report Q; int done = 0; vector<std::pair<int, int>> E;
        for (int v : S.verts) if (S.lab[v] == 1) for (int w : P.g[v]) if (S.M.in[w] && S.lab[w] == 2 && (r1 + 1) * Jmin < S.dep[w]) E.push_back({v, w});
        std::mt19937_64 rng(R); std::shuffle(E.begin(), E.end(), rng);
        for (auto& e : E) { if (done++ >= cap) break; explore(S, e.first, e.second, r1, r0, bip, Q); }
        if (Q.runs) printf("R=%d |C|=%zu: contact edges with J>=%d: %zu, explored %ld, max J %ld, violations (1)%ld (2)%ld (3)%ld (4)%ld, |E^a|=d in %ld cases, smallest |I_{j+1}|/|I_j| %.3f\n",
                           R, S.verts.size(), Jmin, E.size(), Q.runs, Q.jmax, Q.bad1, Q.bad2, Q.bad3, Q.bad4, Q.eqs, Q.ming);
    }
}
