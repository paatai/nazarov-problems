// Curated by Paata Ivanisvili
// Hostile audit A of N196: the construction of Section 6 of constructor_A.md, run on large finite quotients (tori).
// Stage n treats every pair x,y of unmatched vertices at distance <= 2^n (one after the other, which is one admissible order).
// For each pair the smallest s = r-1 is searched for which, with N = union of B(z,s) over a shortest path P and
// C = N + partners, the matching inside C can be improved so that x or y becomes matched (Lemma 5 claims: a bounded s works).
// Output per stage: density of unmatched vertices, 1/|B(2^(n-1))| (the bound of the proof), fraction of vertices whose partner
// changed during the stage (Borel-Cantelli needs a summable sequence), histogram of s.
#include "ge.hpp"
#include <cstring>
#include <map>

int main(int argc, char** argv) {
    Patch P = read_patch(argv[1]); std::mt19937_64 rng(atoi(argv[2])); int smax = argc > 3 ? atoi(argv[3]) : 8;
    int n = P.n; Matcher M(P.g); vector<int> mark(n, -1), dist(n, -1), par(n, -1), order(n);
    for (int i = 0; i < n; i++) order[i] = i;
    // ball sizes and diameter from vertex 0
    vector<int> q{0}; vector<int> d0(n, -1); d0[0] = 0; for (size_t h = 0; h < q.size(); h++) for (int w : P.g[q[h]]) if (d0[w] < 0) { d0[w] = d0[q[h]] + 1; q.push_back(w); }
    int diam = d0[q.back()]; vector<int> bs(diam + 1, 0); for (int v = 0; v < n; v++) bs[d0[v]]++; for (int k = 1; k <= diam; k++) bs[k] += bs[k - 1];
    printf("|V|=%d degree %d radius %d\n", n, P.d, diam);
    std::map<int, long> hist; double total = 0; int fails = 0;
    for (int st = 1; (1 << (st - 1)) <= diam; st++) {
        int L = 1 << st; vector<int> before = M.mate; std::shuffle(order.begin(), order.end(), rng); int sstage = 0; long pairs = 0;
        for (int x : order) {
            while (M.mate[x] == -1) {
                // nearest other unmatched vertex within distance L
                vector<int> bq{x}; dist[x] = 0; par[x] = -1; int y = -1;
                for (size_t h = 0; h < bq.size() && y < 0; h++) { int v = bq[h]; if (dist[v] == L) continue; for (int w : P.g[v]) if (dist[w] < 0) { dist[w] = dist[v] + 1; par[w] = v; bq.push_back(w); if (M.mate[w] == -1) { y = w; break; } } }
                vector<int> path; if (y >= 0) for (int v = y; v != -1; v = par[v]) path.push_back(v);
                for (int v : bq) dist[v] = -1;
                if (y < 0) break;
                pairs++; bool ok = false;
                for (int s = 0; s <= smax && !ok; s++) {
                    vector<int> C = path; for (int v : C) mark[v] = 0;
                    for (size_t h = 0; h < C.size(); h++) { int v = C[h]; if (mark[v] == s) continue; for (int w : P.g[v]) if (mark[w] < 0) { mark[w] = mark[v] + 1; C.push_back(w); } }
                    size_t m = C.size(); for (size_t h = 0; h < m; h++) { int w = M.mate[C[h]]; if (w >= 0 && mark[w] < 0) { mark[w] = s + 1; C.push_back(w); } }
                    for (int v : C) M.in[v] = 1;
                    if (M.augment(x, C) || M.augment(y, C)) { ok = true; hist[s]++; sstage = std::max(sstage, s); }
                    for (int v : C) { M.in[v] = 0; mark[v] = -1; }
                }
                if (!ok) { fails++; break; }
            }
        }
        long un = 0, ch = 0; for (int v = 0; v < n; v++) { if (M.mate[v] == -1) un++; if (M.mate[v] != before[v]) ch++; }
        int h = std::min(diam, L / 2); double bound = 1.0 / bs[h]; total += (double)ch / n;
        printf("  stage %d (L=%3d): unmatched %6ld = %.2e of all, bound 1/|B(%d)| = %.2e, changed %.4f, pairs %ld, largest s %d\n", st, L, un, (double)un / n, h, bound, (double)ch / n, pairs, sstage);
        if (un <= 1) break;
    }
    printf("  total change %.3f per vertex; failures (s > %d) %d; histogram of s:", total, smax, fails); for (auto& k : hist) printf(" %d:%ld", k.first, k.second); printf("\n");
}
