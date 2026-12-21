// Exact maximum matching (Edmonds' blossom algorithm) and Gallai-Edmonds D-test.
// Input (stdin), repeated blocks:  n m k  /  m lines "a b"  /  k vertex ids (k = -1: test every vertex).
// Output per block:
//   line 1: nu
//   line 2: mate[0..n-1] of a maximum matching (-1 = exposed)
//   line 3: for each tested vertex v: 1 if v is in D (some maximum matching misses v), else 0
//   then, if k >= 0, for each tested v in D: a line with mate[] of a matching of G - v of size nu (witness).
// A tested v matched to u is in D iff G - v has an augmenting path from u w.r.t. M - {uv}
// (every such path must start at u, because M is maximum in G).
#include <cstdio>
#include <vector>
#include <queue>
using namespace std;

static int n;
static vector<vector<int>> g;
static vector<int> mt, par, base_;
static vector<char> used, blossom, removed_;

static int lca(int a, int b) {
    vector<char> u(n, 0);
    while (true) { a = base_[a]; u[a] = 1; if (mt[a] == -1) break; a = par[mt[a]]; }
    while (true) { b = base_[b]; if (u[b]) return b; b = par[mt[b]]; }
}
static void mark_path(int v, int b, int child) {
    while (base_[v] != b) {
        blossom[base_[v]] = blossom[base_[mt[v]]] = 1;
        par[v] = child; child = mt[v]; v = par[mt[v]];
    }
}
static int find_path(int root) {
    used.assign(n, 0); par.assign(n, -1);
    for (int i = 0; i < n; i++) base_[i] = i;
    used[root] = 1;
    queue<int> q; q.push(root);
    while (!q.empty()) {
        int v = q.front(); q.pop();
        for (int to : g[v]) {
            if (removed_[to]) continue;
            if (base_[v] == base_[to] || mt[v] == to) continue;
            if (to == root || (mt[to] != -1 && par[mt[to]] != -1)) {
                int cb = lca(v, to);
                blossom.assign(n, 0);
                mark_path(v, cb, to); mark_path(to, cb, v);
                for (int i = 0; i < n; i++)
                    if (blossom[base_[i]]) { base_[i] = cb; if (!used[i]) { used[i] = 1; q.push(i); } }
            } else if (par[to] == -1) {
                par[to] = v;
                if (mt[to] == -1) return to;
                int w = mt[to]; used[w] = 1; q.push(w);
            }
        }
    }
    return -1;
}
static void augment(int v) {
    while (v != -1) { int pv = par[v], ppv = mt[pv]; mt[v] = pv; mt[pv] = v; v = ppv; }
}

int main() {
    int m, k;
    while (scanf("%d %d %d", &n, &m, &k) == 3) {
        g.assign(n, {});
        for (int i = 0; i < m; i++) { int a, b; scanf("%d %d", &a, &b); if (a == b) continue; g[a].push_back(b); g[b].push_back(a); }
        vector<int> tests;
        if (k >= 0) { tests.resize(k); for (int i = 0; i < k; i++) scanf("%d", &tests[i]); }
        else { for (int i = 0; i < n; i++) tests.push_back(i); }
        mt.assign(n, -1); par.assign(n, -1); base_.assign(n, 0); removed_.assign(n, 0);
        for (int v = 0; v < n; v++) if (mt[v] == -1) for (int to : g[v]) if (mt[to] == -1) { mt[v] = to; mt[to] = v; break; }
        for (int v = 0; v < n; v++) if (mt[v] == -1) { int e = find_path(v); if (e != -1) augment(e); }
        int nu = 0; for (int v = 0; v < n; v++) if (mt[v] > v) nu++;
        printf("%d\n", nu);
        for (int v = 0; v < n; v++) printf("%d ", mt[v]); printf("\n");
        vector<int> M0 = mt;
        vector<char> inD(tests.size(), 0);
        vector<vector<int>> wit;
        for (size_t i = 0; i < tests.size(); i++) {
            int v = tests[i];
            mt = M0;
            if (mt[v] == -1) { inD[i] = 1; if (k >= 0) wit.push_back(mt); continue; }
            int u = mt[v]; mt[u] = -1; mt[v] = -1; removed_[v] = 1;
            int e = find_path(u);
            if (e != -1) { inD[i] = 1; augment(e); if (k >= 0) wit.push_back(mt); }
            removed_[v] = 0;
        }
        mt = M0;
        for (size_t i = 0; i < tests.size(); i++) printf("%d ", (int)inD[i]); printf("\n");
        for (auto &w : wit) { for (int v = 0; v < n; v++) printf("%d ", w[v]); printf("\n"); }
        fflush(stdout);
    }
    return 0;
}
