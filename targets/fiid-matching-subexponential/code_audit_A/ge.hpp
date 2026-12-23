// Curated by Paata Ivanisvili
// Hostile audit A of N196: maximum matching in an induced subgraph and the Gallai-Edmonds decomposition.
// The vertex set of the big graph is 0..n-1; `in[v]` says whether v belongs to the current finite set C.
#pragma once
#include <vector>
#include <deque>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
using std::vector;

struct Matcher {
    int n; const vector<vector<int>>& g; vector<char> in; vector<int> mate, p, base; vector<char> used, blos, mk; vector<int> q;
    vector<int> touched;
    Matcher(const vector<vector<int>>& g_) : n(g_.size()), g(g_), in(n, 0), mate(n, -1), p(n, -1), base(n), used(n, 0), blos(n, 0), mk(n, 0) {}
    int lca(int a, int b) {
        vector<int> tr; int r = -1;
        for (;;) { a = base[a]; mk[a] = 1; tr.push_back(a); if (mate[a] == -1) break; a = p[mate[a]]; }
        for (;;) { b = base[b]; if (mk[b]) { r = b; break; } if (mate[b] == -1) break; b = p[mate[b]]; }
        for (int x : tr) mk[x] = 0;
        return r;                       // -1: different trees
    }
    void mark_path(int v, int b, int ch) {
        while (base[v] != b) { blos[base[v]] = blos[base[mate[v]]] = 1; p[v] = ch; ch = mate[v]; v = p[mate[v]]; }
    }
    // alternating forest from the given roots (exposed vertices); returns the exposed end of an augmenting path or -1.
    // If roots = all exposed vertices and the matching is maximum, used[] is the Gallai-Edmonds set D.
    int forest(const vector<int>& roots, const vector<int>& verts) {
        for (int v : verts) { used[v] = 0; p[v] = -1; base[v] = v; blos[v] = 0; }
        q.clear(); for (int r : roots) { used[r] = 1; q.push_back(r); }
        for (size_t h = 0; h < q.size(); h++) {
            int v = q[h];
            for (int to : g[v]) {
                if (!in[to] || base[v] == base[to] || mate[v] == to) continue;
                bool even = (mate[to] == -1) ? used[to] : (p[mate[to]] != -1);
                if (even) {
                    int cb = lca(v, to);
                    if (cb == -1) { fprintf(stderr, "augmenting edge between two trees: matching not maximum\n"); exit(1); }
                    for (int x : verts) blos[x] = 0;
                    mark_path(v, cb, to); mark_path(to, cb, v);
                    for (int x : verts) if (blos[base[x]]) { base[x] = cb; if (!used[x]) { used[x] = 1; q.push_back(x); } }
                } else if (p[to] == -1) {
                    p[to] = v;
                    if (mate[to] == -1) return to;
                    used[mate[to]] = 1; q.push_back(mate[to]);
                }
            }
        }
        return -1;
    }
    // try to match the exposed vertex r by an augmenting path; the changed vertices are appended to *chg if given
    bool augment(int r, const vector<int>& verts, vector<int>* chg = nullptr) {
        int v = forest({r}, verts); if (v == -1) return false;
        while (v != -1) { int pv = p[v], ppv = mate[pv]; mate[v] = pv; mate[pv] = v; if (chg) { chg->push_back(v); chg->push_back(pv); } v = ppv; }
        return true;
    }
    void maximum(const vector<int>& verts) {
        for (int v : verts) if (mate[v] == -1) for (int w : g[v]) if (in[w] && mate[w] == -1) { mate[v] = w; mate[w] = v; break; }
        for (int v : verts) if (mate[v] == -1) augment(v, verts);
    }
    // labels: 1 = D, 2 = A, 3 = C(H)
    void gallai_edmonds(const vector<int>& verts, vector<char>& lab) {
        vector<int> roots; for (int v : verts) if (mate[v] == -1) roots.push_back(v);
        int e = forest(roots, verts); assert(e == -1);
        for (int v : verts) lab[v] = used[v] ? 1 : 3;
        for (int v : verts) if (lab[v] == 1) for (int w : g[v]) if (in[w] && lab[w] == 3) lab[w] = 2;
    }
};

// patch file: n d rho-neighbour lists ("-1" = outside of the patch), one line per vertex: dist nb_1 ... nb_d
struct Patch { int n, d; vector<vector<int>> g; vector<int> dist; vector<char> full; int R; };
inline Patch read_patch(const char* fn) {
    Patch P; FILE* f = fopen(fn, "r"); assert(f); assert(fscanf(f, "%d %d", &P.n, &P.d) == 2);
    P.g.resize(P.n); P.dist.resize(P.n); P.full.assign(P.n, 1); P.R = 0;
    for (int i = 0; i < P.n; i++) {
        assert(fscanf(f, "%d", &P.dist[i]) == 1); P.R = std::max(P.R, P.dist[i]);
        for (int j = 0; j < P.d; j++) { int w; assert(fscanf(f, "%d", &w) == 1); if (w >= 0) P.g[i].push_back(w); else P.full[i] = 0; }
    }
    fclose(f); return P;
}
// distance to the complement of C (0 outside)
inline void depth_of(const Patch& P, const vector<char>& in, vector<int>& dep) {
    vector<int> q; dep.assign(P.n, -1);
    for (int v = 0; v < P.n; v++) if (!in[v]) { dep[v] = 0; q.push_back(v); }
    for (size_t h = 0; h < q.size(); h++) { int v = q[h]; for (int w : P.g[v]) if (dep[w] < 0) { dep[w] = dep[v] + 1; q.push_back(w); } }
}
