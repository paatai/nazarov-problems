// Curated by Paata Ivanisvili
// Test of Lemma 3 on finite quotients of amenable groups of exponential growth (and of Z^2 as a control).
// Given a matching M with a few uncovered vertices, a join J of the uncovered vertices and a slowly decaying
// theta, we build x = theta w + (1-theta) M + corrections along odd closed walks and compute exactly
// min x_e, max |x(dv)-1| and the minimum odd cut min_{|S| odd} x(dS) (Padberg-Rao: it is attained at a
// fundamental cut of a Gomory-Hu tree).  The lemma predicts min odd cut >= 1 for small eta.
// On a finite graph with an even number of vertices, S and its complement are both odd, and bonds are cuts
// with both sides connected, so the proof of Lemma 3 applies verbatim.
// Usage: fraction_test
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <functional>
#include <map>
#include <queue>
#include <random>
#include <string>
#include <vector>
using namespace std;

struct Graph {
  string name;
  vector<vector<int>> g;          // adjacency (sorted, simple)
  vector<vector<int>> walk;       // an odd closed walk through every vertex: v, v1, ..., v
};

static Graph make(const string& name, int n, function<vector<int>(int)> nb, function<vector<int>(int)> wk) {
  Graph G{name, vector<vector<int>>(n), vector<vector<int>>(n)};
  for (int v = 0; v < n; v++) {
    G.g[v] = nb(v);
    sort(G.g[v].begin(), G.g[v].end());
    G.g[v].erase(unique(G.g[v].begin(), G.g[v].end()), G.g[v].end());
    G.walk[v] = wk(v);
  }
  return G;
}

// BS(1,2) quotient Z/(2^n-1) x| Z/n, right multiplication by a, t; relation t a t^-1 = a^2.
static Graph bs(int n) {
  int q = (1 << n) - 1;
  auto id = [=](long x, int i) { x = ((x % q) + q) % q; i = ((i % n) + n) % n; return (int)(i * q + x); };
  auto A = [=](int v, int s) { int i = v / q; long x = v % q; return id(x + (long)s * (1L << i), i); };
  auto T = [=](int v, int s) { int i = v / q; long x = v % q; return id(x, i + s); };
  return make("BS(1,2) mod (2^" + to_string(n) + "-1), S={a,t}^+-", q * n,
              [=](int v) { return vector<int>{A(v, 1), A(v, -1), T(v, 1), T(v, -1)}; },
              [=](int v) { vector<int> w = {v}; w.push_back(T(w.back(), 1)); w.push_back(A(w.back(), 1));
                           w.push_back(T(w.back(), -1)); w.push_back(A(w.back(), -1)); w.push_back(A(w.back(), -1)); return w; });
}
// Sol lattice quotient (Z/N)^2 x| Z/m, matrix [[2,1],[1,1]] of order m mod N; t e2 t^-1 = e1 e2.
static Graph sol(int N) {
  vector<vector<int>> P = {{1, 0, 0, 1}};
  for (;;) {
    auto p = P.back();
    vector<int> r = {(2 * p[0] + p[2]) % N, (2 * p[1] + p[3]) % N, (p[0] + p[2]) % N, (p[1] + p[3]) % N};
    if (r == P[0]) break;
    P.push_back(r);
  }
  int m = (int)P.size();
  auto id = [=](int x, int y, int i) { x = ((x % N) + N) % N; y = ((y % N) + N) % N; i = ((i % m) + m) % m; return (i * N + x) * N + y; };
  auto E = [=](int v, int a, int b) { int y = v % N, x = v / N % N, i = v / N / N; auto& p = P[i];
                                      return id(x + p[0] * a + p[1] * b, y + p[2] * a + p[3] * b, i); };
  auto T = [=](int v, int s) { int y = v % N, x = v / N % N, i = v / N / N; return id(x, y, i + s); };
  return make("Sol lattice mod " + to_string(N) + ", order of t: " + to_string(m), N * N * m,
              [=](int v) { return vector<int>{E(v, 1, 0), E(v, -1, 0), E(v, 0, 1), E(v, 0, -1), T(v, 1), T(v, -1)}; },
              [=](int v) { vector<int> w = {v}; w.push_back(T(w.back(), 1)); w.push_back(E(w.back(), 0, 1));
                           w.push_back(T(w.back(), -1)); w.push_back(E(w.back(), 0, -1)); w.push_back(E(w.back(), -1, 0)); return w; });
}
static Graph tri(int N) {
  auto id = [=](int x, int y) { return ((x % N + N) % N) * N + (y % N + N) % N; };
  return make("triangular torus N=" + to_string(N), N * N,
              [=](int v) { int x = v / N, y = v % N; return vector<int>{id(x + 1, y), id(x - 1, y), id(x, y + 1), id(x, y - 1), id(x + 1, y + 1), id(x - 1, y - 1)}; },
              [=](int v) { int x = v / N, y = v % N; return vector<int>{v, id(x + 1, y), id(x + 1, y + 1), v}; });
}

// Negative control: long cylinder C_N x K_3 (locally two-ended, slices of odd size).  Here the graph metric is
// not adapted to the small bonds (two far apart cross-sections form one bond), and violations are expected.
static Graph cyl(int N) {
  auto id = [=](int i, int j) { return ((i % N + N) % N) * 3 + (j % 3 + 3) % 3; };
  return make("NEGATIVE CONTROL cylinder C_" + to_string(N) + " x K_3", 3 * N,
              [=](int v) { int i = v / 3, j = v % 3; return vector<int>{id(i + 1, j), id(i - 1, j), id(i, j + 1), id(i, j + 2)}; },
              [=](int v) { int i = v / 3, j = v % 3; return vector<int>{v, id(i, j + 1), id(i, j + 2), v}; });
}

// ---- matching by the blossom algorithm ----
struct Blossom {
  const vector<vector<int>>& g; int n; vector<int> match, p, base; vector<char> used, bl;
  explicit Blossom(const vector<vector<int>>& G) : g(G), n(G.size()), match(n, -1), p(n), base(n), used(n), bl(n) {}
  int lca(int a, int b) { vector<char> u(n, 0); for (;;) { a = base[a]; u[a] = 1; if (match[a] < 0) break; a = p[match[a]]; }
    for (;;) { b = base[b]; if (u[b]) return b; b = p[match[b]]; } }
  void mark(int v, int b, int c) { while (base[v] != b) { bl[base[v]] = bl[base[match[v]]] = 1; p[v] = c; c = match[v]; v = p[match[v]]; } }
  int find(int r) { fill(used.begin(), used.end(), 0); fill(p.begin(), p.end(), -1); for (int i = 0; i < n; i++) base[i] = i;
    used[r] = 1; queue<int> q; q.push(r);
    while (!q.empty()) { int v = q.front(); q.pop();
      for (int to : g[v]) { if (base[v] == base[to] || match[v] == to) continue;
        if (to == r || (match[to] >= 0 && p[match[to]] >= 0)) { int cb = lca(v, to); fill(bl.begin(), bl.end(), 0); mark(v, cb, to); mark(to, cb, v);
          for (int i = 0; i < n; i++) if (bl[base[i]]) { base[i] = cb; if (!used[i]) { used[i] = 1; q.push(i); } } }
        else if (p[to] < 0) { p[to] = v; if (match[to] < 0) return to; used[match[to]] = 1; q.push(match[to]); } } }
    return -1; }
  bool augment(int r) { int v = find(r); if (v < 0) return false; while (v >= 0) { int pv = p[v], w = match[pv]; match[v] = pv; match[pv] = v; v = w; } return true; }
};

// ---- max flow (Dinic, undirected, real capacities) ----
struct Flow {
  struct E { int to; double c; }; vector<E> e; vector<vector<int>> a; vector<double> cap0; vector<int> lev, it;
  explicit Flow(int n) : a(n), lev(n), it(n) {}
  void add(int u, int v, double c) { a[u].push_back(e.size()); e.push_back({v, c}); a[v].push_back(e.size()); e.push_back({u, c}); cap0.push_back(c); cap0.push_back(c); }
  bool bfs(int s, int t) { fill(lev.begin(), lev.end(), -1); lev[s] = 0; queue<int> q; q.push(s);
    while (!q.empty()) { int v = q.front(); q.pop(); for (int i : a[v]) if (e[i].c > 1e-12 && lev[e[i].to] < 0) { lev[e[i].to] = lev[v] + 1; q.push(e[i].to); } } return lev[t] >= 0; }
  double dfs(int v, int t, double f) { if (v == t) return f; for (int& k = it[v]; k < (int)a[v].size(); k++) { int i = a[v][k];
      if (e[i].c > 1e-12 && lev[e[i].to] == lev[v] + 1) { double d = dfs(e[i].to, t, min(f, e[i].c)); if (d > 1e-12) { e[i].c -= d; e[i ^ 1].c += d; return d; } } } return 0; }
  double run(int s, int t, vector<char>& side) { for (size_t i = 0; i < e.size(); i++) e[i].c = cap0[i]; double f = 0;
    while (bfs(s, t)) { fill(it.begin(), it.end(), 0); double d; while ((d = dfs(s, t, 1e18)) > 1e-12) f += d; }
    side.assign(a.size(), 0); for (size_t v = 0; v < a.size(); v++) side[v] = lev[v] >= 0; return f; }
};

static double min_odd_cut(int n, const vector<array<int, 2>>& E, const vector<double>& x, int& size) {
  Flow F(n); for (size_t i = 0; i < E.size(); i++) F.add(E[i][0], E[i][1], max(0.0, x[i]));
  vector<int> p(n, 0); vector<double> fl(n, 0); vector<char> side;
  for (int s = 1; s < n; s++) { int t = p[s]; double f = F.run(s, t, side); fl[s] = f;
    for (int i = 0; i < n; i++) if (i != s && side[i] && p[i] == t) p[i] = s;
    if (side[p[t]] ) { p[s] = p[t]; p[t] = s; fl[s] = fl[t]; fl[t] = f; } }
  // subtree sets
  vector<vector<int>> ch(n); int root = -1; for (int v = 0; v < n; v++) if (p[v] == v) root = v; else ch[p[v]].push_back(v);
  if (root < 0) root = 0;
  vector<int> order, tin(n), tout(n), sz(n, 1); vector<pair<int, int>> st = {{root, 0}}; int T = 0; tin[root] = T++;
  while (!st.empty()) { auto& [v, k] = st.back(); if (k < (int)ch[v].size()) { int c = ch[v][k++]; tin[c] = T++; st.push_back({c, 0}); } else { tout[v] = T; int s = tout[v] - tin[v]; sz[v] = s; st.pop_back(); } }
  double best = 1e9; for (int v = 0; v < n; v++) if (v != root && sz[v] % 2 == 1) { double c = 0;
      for (size_t i = 0; i < E.size(); i++) { bool A = tin[E[i][0]] >= tin[v] && tin[E[i][0]] < tout[v], B = tin[E[i][1]] >= tin[v] && tin[E[i][1]] < tout[v]; if (A != B) c += x[i]; }
      if (c < best) { best = c; size = min(sz[v], n - sz[v]); } }
  return best;
}

int main() {
  mt19937 rng(7);
  vector<Graph> Gs = {bs(4), bs(6), sol(4), sol(5), tri(18), cyl(60)};
  for (auto& G : Gs) {
    int n = G.g.size(), d = G.g[0].size(); bool ok = n % 2 == 0; for (auto& v : G.g) ok &= (int)v.size() == d;
    vector<array<int, 2>> E; map<pair<int, int>, int> id; for (int v = 0; v < n; v++) for (int w : G.g[v]) if (v < w) { id[{v, w}] = E.size(); E.push_back({v, w}); }
    auto eid = [&](int a, int b) { return id.at({min(a, b), max(a, b)}); };
    printf("== %s: %d vertices, degree %d, odd walk length %zu%s\n", G.name.c_str(), n, d, G.walk[0].size() - 1, ok ? "" : "  (skipped: odd order or not simple)"); if (!ok) continue;
    int sz0 = 0; double w0 = min_odd_cut(n, E, vector<double>(E.size(), 1.0 / d), sz0); printf("   w = 1/d: min odd cut %.4f\n", w0);
    for (int u0 : {2, 6}) {
      Blossom B(G.g); vector<int> ord(n); for (int i = 0; i < n; i++) ord[i] = i; shuffle(ord.begin(), ord.end(), rng);
      for (int v : ord) if (B.match[v] < 0) { vector<int> c; for (int w : G.g[v]) if (B.match[w] < 0) c.push_back(w); if (!c.empty()) { int w = c[rng() % c.size()]; B.match[v] = w; B.match[w] = v; } }
      int unc = 0; for (int v = 0; v < n; v++) unc += B.match[v] < 0; for (int v : ord) if (unc > u0 && B.match[v] < 0 && B.augment(v)) unc -= 2;
      // join J inside a breadth first search tree
      vector<int> par(n, -1), bo = {0}; vector<char> seen(n, 0); seen[0] = 1; for (size_t i = 0; i < bo.size(); i++) for (int w : G.g[bo[i]]) if (!seen[w]) { seen[w] = 1; par[w] = bo[i]; bo.push_back(w); }
      vector<int> odd(n); for (int v = 0; v < n; v++) odd[v] = B.match[v] < 0; vector<char> Y(n, 0); int nJ = 0; for (int i = n - 1; i > 0; i--) if (odd[bo[i]] & 1) { Y[bo[i]] = Y[par[bo[i]]] = 1; odd[par[bo[i]]]++; nJ++; }
      vector<int> dist(n, -1); queue<int> q; for (int v = 0; v < n; v++) if (Y[v]) { dist[v] = 0; q.push(v); } while (!q.empty()) { int v = q.front(); q.pop(); for (int w : G.g[v]) if (dist[w] < 0) { dist[w] = dist[v] + 1; q.push(w); } }
      for (double eta : {0.02, 0.05, 0.1, 0.2, 0.4}) { double beta = 0.02; vector<double> th(n), x(E.size()), b(n, 1.0); for (int v = 0; v < n; v++) th[v] = max(beta, exp(-eta * dist[v]));
        double outM = 0; for (size_t i = 0; i < E.size(); i++) { int a = E[i][0], c = E[i][1]; double t = max(th[a], th[c]); x[i] = t / d + (1 - t) * (B.match[a] == c); b[a] -= x[i]; b[c] -= x[i]; }
        for (int v = 0; v < n; v++) for (size_t i = 1; i < G.walk[v].size(); i++) x[eid(G.walk[v][i - 1], G.walk[v][i])] += (i % 2 ? 0.5 : -0.5) * b[v];
        double mn = 1e9, dev = 0; vector<double> s(n, 0); for (size_t i = 0; i < E.size(); i++) { mn = min(mn, x[i]); s[E[i][0]] += x[i]; s[E[i][1]] += x[i]; if (B.match[E[i][0]] != E[i][1]) outM += x[i]; }
        for (double v : s) dev = max(dev, fabs(v - 1)); int sz = 0; double moc = mn < -1e-9 ? -1 : min_odd_cut(n, E, x, sz);
        printf("   uncovered %d, |J|=%3d, eta=%.2f: min x_e = %+.4f, max|x(dv)-1| = %.1e, min odd cut = %.6f (|S|=%d), mass outside M / n = %.3f\n", unc, nJ, eta, mn, dev, moc, sz, outM / n); fflush(stdout); }
    }
  }
}
