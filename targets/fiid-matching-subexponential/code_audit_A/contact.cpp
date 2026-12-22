// Curated by Paata Ivanisvili
// Hostile audit A of N196: attack on Lemma 4.
// Lemma 4 is equivalent to: there is r(G) such that for every finite C no edge (y,a) with y in D(G[C]), a in A(G[C]) has both
// ends at distance >= r from V-C ("contact depth" < r).  This program tries to make the contact depth large:
//   selftest            Gallai-Edmonds labels against brute force (deletion of vertices)
//   climb  seeds steps  simulated annealing over C inside the patch, objective = contact depth (with a smooth secondary term)
// and, on every C with a contact deep enough, it runs the exploration of the proof with r1 = r1* (from lemma23_cuts.py) and
// checks steps (1)-(4) literally: parameters  r1 r0.
#include "ge.hpp"
#include <cmath>
#include <cstring>
#include <set>
#include <map>

static std::mt19937_64 rng(1);
static double U() { return std::uniform_real_distribution<double>(0, 1)(rng); }

struct Eval { int depth; double f; int ya, a0; int unm; };

struct State {
    const Patch& P; Matcher M; vector<int> verts, dep; vector<char> lab;
    State(const Patch& P_) : P(P_), M(P_.g), dep(P_.n, 0), lab(P_.n, 0) {}
    void rebuild_verts() { verts.clear(); for (int v = 0; v < P.n; v++) if (M.in[v]) verts.push_back(v); }
    void toggle(int v) {
        if (M.in[v]) { int w = M.mate[v]; M.in[v] = 0; M.mate[v] = -1; rebuild_verts(); if (w >= 0) { M.mate[w] = -1; M.augment(w, verts); } }
        else { M.in[v] = 1; M.mate[v] = -1; rebuild_verts(); M.augment(v, verts); }
        // one augmentation suffices: nu changes by at most 1 and an augmenting path must start at the new exposed vertex
    }
    Eval eval() {
        std::fill(lab.begin(), lab.end(), 0); M.gallai_edmonds(verts, lab); depth_of(P, M.in, dep);
        Eval e{0, 0, -1, -1, 0};
        for (int v : verts) { if (M.mate[v] == -1) e.unm++; if (lab[v] == 1) for (int w : P.g[v]) if (M.in[w] && lab[w] == 2) {
            int k = std::min(dep[v], dep[w]); e.f += pow(6.0, k); if (k > e.depth || (k == e.depth && dep[w] > dep[e.a0])) { e.depth = k; e.ya = v; e.a0 = w; } } }
        return e;
    }
};

// ---- exploration of the proof of Lemma 4 -------------------------------------------------------------------------------
struct Report { long runs = 0, jmax = 0, bad1 = 0, bad2 = 0, bad3 = 0, bad4 = 0, sing = 0; double ming = 1e9; long eqs = 0; };

static void bfs(const Patch& P, int s, int R, std::map<int, int>& d) {
    d.clear(); d[s] = 0; vector<int> q{s};
    for (size_t h = 0; h < q.size(); h++) { int v = q[h]; if (d[v] == R) continue; for (int w : P.g[v]) if (!d.count(w)) { d[w] = d[v] + 1; q.push_back(w); } }
}

static void explore(State& S, int y, int a0, int r1, int r0, bool bip, Report& R) {
    const Patch& P = S.P; Matcher& M = S.M; int d = P.d;
    vector<int> save = M.mate;
    // a maximum matching that misses y
    if (M.mate[y] != -1) { int w = M.mate[y]; M.mate[y] = M.mate[w] = -1; M.in[y] = 0; S.rebuild_verts(); bool ok = M.augment(w, S.verts); M.in[y] = 1; S.rebuild_verts(); if (!ok) { printf("y not in D ?!\n"); exit(1); } }
    vector<int> comp(P.n, -1); int nc = 0;
    for (int v : S.verts) if (S.lab[v] == 1 && comp[v] < 0) { vector<int> q{v}; comp[v] = nc; for (size_t h = 0; h < q.size(); h++) for (int w : P.g[q[h]]) if (M.in[w] && S.lab[w] == 1 && comp[w] < 0) { comp[w] = nc; q.push_back(w); } nc++; }
    vector<int> csize(nc, 0); for (int v : S.verts) if (comp[v] >= 0) csize[comp[v]]++;
    int Ku = comp[y]; std::map<int, int> D;
    auto Eset = [&](int K, int a) { std::set<std::pair<int, int>> E; bfs(P, a, r1, D);
        for (auto& kv : D) { int v = kv.first; for (int w : P.g[v]) { bool iv = (M.in[v] && comp[v] == K), iw = (M.in[w] && comp[w] == K); if (iv != iw) E.insert({std::min(v, w), std::max(v, w)}); } } return E; };
    int J = 0; while ((r1 + 1) * (J + 1) < S.dep[a0]) J++;          // j = 0..J-1 stay inside C
    if (J == 0) { M.mate = save; return; }
    R.runs++; R.jmax = std::max(R.jmax, (long)J);
    std::set<int> I{a0}; auto Eu = Eset(Ku, a0); int rho = r0 + r1 + 1;
    for (int j = 0; j < J; j++) {
        std::map<int, std::set<std::pair<int, int>>> E; std::set<std::pair<int, int>> all = Eu; size_t tot = Eu.size();
        for (int a : I) { int K = comp[M.mate[a]]; if (K == Ku) R.bad2++; E[a] = Eset(K, a); tot += E[a].size(); all.insert(E[a].begin(), E[a].end()); if ((int)E[a].size() < d) R.bad2++; if ((int)E[a].size() == d) { R.eqs++; if (csize[K] != 1) R.bad2++; } }
        if ((int)Eu.size() < d || ((int)Eu.size() == d && csize[Ku] != 1)) R.bad2++;
        if (all.size() != tot) R.bad3++;                              // disjointness
        std::set<int> I2 = I;
        for (auto& e : all) { int x = e.first, z = e.second; if (!M.in[x] || !M.in[z]) { R.bad1++; continue; } int A = (S.lab[x] == 2) ? x : z, Dv = (A == x) ? z : x; if (S.lab[A] != 2 || S.lab[Dv] != 1) R.bad1++; I2.insert(A); }
        long n1 = 0, n2 = 0; for (int a : I2) for (int w : P.g[a]) { if (I2.count(w)) { if (a < w) n2++; } else if (!all.count({std::min(a, w), std::max(a, w)})) n1++; }
        long X = (long)all.size() - d * (long)(I.size() + 1) + n1 + 2 * n2;
        if ((long)d * (long)I2.size() != d * (long)(I.size() + 1) + X || X < 0) R.bad3++;
        if (!bip) for (int a : I) { bfs(P, a, rho, D); bool ok = false;
            for (auto& kv : D) { int b = kv.first; if (I.count(b) && (int)E[b].size() > d) ok = true; if (b == a0 && (int)Eu.size() > d) ok = true;
                if (!ok && I2.count(b)) for (int w : P.g[b]) if (!all.count({std::min(b, w), std::max(b, w)})) { ok = true; break; } if (ok) break; }
            if (!ok) R.bad4++; }
        R.ming = std::min(R.ming, (double)I2.size() / I.size()); I = I2;
    }
    M.mate = save;
}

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
        S.rebuild_verts(); S.M.maximum(S.verts); Eval e = S.eval(); int sbest = e.depth; double T0 = 1.0, T1 = 0.02;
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
