// Curated by Paata Ivanisvili
// Hostile audit A of N196: attack on Lemma 4.
// Lemma 4 is equivalent to: there is r(G) such that for every finite C no edge (y,a) with y in D(G[C]), a in A(G[C]) has both
// ends at distance >= r from V-C ("contact depth" < r).  This program tries to make the contact depth large:
//   selftest            Gallai-Edmonds labels against brute force (deletion of vertices)
//   climb  seeds steps  simulated annealing over C inside the patch, objective = contact depth (with a smooth secondary term)
// and, on every C with a contact deep enough, it runs the exploration of the proof with r1 = r1* (from lemma23_cuts.py) and
// checks steps (1)-(4) literally: parameters  r1 r0.
#include "explore.hpp"

static std::mt19937_64 rng(1);
static double U() { return std::uniform_real_distribution<double>(0, 1)(rng); }

int main(int argc, char** argv) {
    std::string mode = argv[1]; Patch P = read_patch(argv[2]); rng.seed(atoi(argv[3]));
    if (mode == "selftest") {
        long bad = 0, tests = 0; vector<int> cand; for (int v = 0; v < P.n; v++) if (P.dist[v] <= std::min(P.R - 1, 3)) cand.push_back(v);
        for (int t = 0; t < 400; t++) {
            State S(P); double q = 0.3 + 0.6 * U(); for (int v : cand) if (U() < q) S.M.in[v] = 1; S.rebuild_verts(); S.M.maximum(S.verts); S.eval();
            int nu = 0; for (int v : S.verts) if (S.M.mate[v] >= 0) nu++; vector<int> V = S.verts;
            for (int v : V) { State T(P); T.M.in = S.M.in; T.M.in[v] = 0; T.rebuild_verts(); T.M.maximum(T.verts); int m = 0; for (int x : T.verts) if (T.M.mate[x] >= 0) m++; tests++; if ((m == nu) != (S.lab[v] == 1)) bad++; }
        }
        printf("selftest: %ld vertices tested, %ld wrong labels\n", tests, bad); return 0;
    }
    int seeds = atoi(argv[4]); long steps = atol(argv[5]); int r1 = atoi(argv[6]), r0 = atoi(argv[7]); int Rin = argc > 8 ? atoi(argv[8]) : P.R - 1;
    bool bip = r0 < 0; if (bip) r0 = 1;
    vector<int> cand; for (int v = 0; v < P.n; v++) if (P.dist[v] <= Rin) { cand.push_back(v); if (!P.full[v]) { printf("patch too small\n"); return 1; } }
    int best = 0; vector<int> hist(64, 0); Report R; long evals = 0; int deepun = 0;
    for (int s = 0; s < seeds; s++) {
        State S(P); double q = U() < 0.5 ? 1.0 : 0.7 + 0.3 * U(); int rad = std::max(2, (int)(Rin * (0.5 + 0.5 * U()) + 0.5));
        for (int v : cand) if (P.dist[v] <= rad && U() < q) S.M.in[v] = 1;
        S.rebuild_verts(); S.M.maximum(S.verts); Eval e = S.eval(); int sbest = e.depth; best = std::max(best, sbest); double T0 = 1.0, T1 = 0.02;
        for (long k = 0; k < steps; k++) {
            double T = T0 * pow(T1 / T0, (double)k / steps); int v = cand[rng() % cand.size()], v2 = -1;
            if (U() < 0.3) { v2 = P.g[v][rng() % P.g[v].size()]; if (P.dist[v2] > Rin || v2 == v) v2 = -1; }
            S.toggle(v); if (v2 >= 0) S.toggle(v2);
            Eval e2 = S.eval(); evals++;
            double g1 = log(1 + e.f), g2 = log(1 + e2.f);
            if (g2 >= g1 || U() < exp((g2 - g1) / T)) { e = e2; if (e.depth >= sbest) { sbest = e.depth; if (e.depth > r1 + 1 && (k % 7 == 0 || e.depth > best)) { explore(S, e.ya, e.a0, r1, r0, bip, R); } } if (e.depth > best) best = e.depth; }
            else { if (v2 >= 0) S.toggle(v2); S.toggle(v); }
        }
        hist[sbest]++;
        // number of unmatched vertices of one component of the depth->=best+1 part (Lemma 4: at most one)
        S.eval(); vector<int> c(P.n, -1); int nc = 0;
        for (int v : S.verts) if (S.dep[v] > best && c[v] < 0) { vector<int> qq{v}; c[v] = nc; int un = 0; for (size_t h = 0; h < qq.size(); h++) { if (S.M.mate[qq[h]] == -1) un++; for (int w : P.g[qq[h]]) if (S.M.in[w] && S.dep[w] > best && c[w] < 0) { c[w] = nc; qq.push_back(w); } } deepun = std::max(deepun, un); nc++; }
    }
    printf("evals %ld; largest contact depth %d; per seed:", evals, best); for (int i = 0; i < 64; i++) if (hist[i]) printf(" %d:%d", i, hist[i]);
    printf("; max # unmatched in one component beyond it: %d", deepun);
    printf("; explorations %ld (max j-steps %ld), violations (1)%ld (2)%ld (3)%ld (4)%ld, |E^a|=d cases %ld, min growth %.3f\n", R.runs, R.jmax, R.bad1, R.bad2, R.bad3, R.bad4, R.eqs, R.runs ? R.ming : 0.0);
}
