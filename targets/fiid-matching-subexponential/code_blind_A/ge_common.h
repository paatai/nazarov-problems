// Curated by Paata Ivanisvili
// Shared code: periodic lattices, maximum matching (blossom algorithm), Gallai-Edmonds sets.
#pragma once
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <queue>
#include <random>
#include <string>
#include <vector>

typedef std::vector<std::vector<int>> Adj;

// A Z^2-periodic graph: m vertices per cell; edge (i -> j, dx, dy).
struct Lattice {
  std::string name;
  int m;
  bool bipartite;
  std::vector<std::array<int, 4>> e;  // i, j, dx, dy (each undirected edge once)
};

inline std::vector<Lattice> lattices() {
  std::vector<Lattice> L;
  L.push_back({"square Z^2 (bipartite control)", 1, true, {{0, 0, 1, 0}, {0, 0, 0, 1}}});
  L.push_back({"triangular 3^6, d=6", 1, false, {{0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 1, 1}}});
  L.push_back({"king graph on Z^2, d=8", 1, false,
               {{0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 1, 1}, {0, 0, 1, -1}}});
  L.push_back({"Cay(Z^2; (1,0),(0,1),(2,1)), d=6 (bipartite control, all generators odd)", 1, true,
               {{0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 2, 1}}});
  L.push_back({"Cay(Z^2; (1,0),(0,1),(2,2)), d=6 (odd girth 5)", 1, false,
               {{0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 2, 2}}});
  L.push_back({"Cay(Z^2; (1,0),(0,1),(3,3)), d=6 (odd girth 7)", 1, false,
               {{0, 0, 1, 0}, {0, 0, 0, 1}, {0, 0, 3, 3}}});
  // kagome 3.6.3.6: vertices 0,1,2 = midpoints
  L.push_back({"kagome 3.6.3.6, d=4", 3, false,
               {{0, 1, 0, 0}, {1, 2, 0, 0}, {0, 2, 0, 0}, {1, 0, 1, 0}, {2, 0, 0, 1}, {2, 1, -1, 1}}});
  // 3.12.12: truncation of the hexagonal lattice, d=3, partitioned into triangles
  // triangles {0,1,2} (up) and {3,4,5} (down), external edges 0-3, 1-4, 2-5
  L.push_back({"3.12.12, d=3 (exceptional: partitioned into 3-cliques)", 6, false,
               {{0, 1, 0, 0}, {1, 2, 0, 0}, {0, 2, 0, 0}, {3, 4, 0, 0}, {4, 5, 0, 0}, {3, 5, 0, 0},
                {0, 3, 0, 0}, {1, 4, 1, 0}, {2, 5, 0, 1}}});
  // 3^3.4^2: rows of triangles and squares alternating, d=5
  L.push_back({"3^3.4^2, d=5", 2, false,
               {{0, 0, 1, 0}, {1, 1, 1, 0}, {0, 1, 0, 0}, {1, 0, 0, 1}, {1, 0, 1, 1}}});
  // Z^2 x C_5: five layers
  {
    Lattice P{"Z^2 x C_5, d=6 (shortest odd cycle 5)", 5, false, {}};
    for (int i = 0; i < 5; i++) {
      P.e.push_back({i, i, 1, 0});
      P.e.push_back({i, i, 0, 1});
      P.e.push_back({i, (i + 1) % 5, 0, 0});
    }
    L.push_back(P);
  }
  // Heisenberg-like growth is not Z^2-periodic; it is treated by a separate builder below.
  return L;
}

// Torus N x N of a lattice.
inline Adj torus(const Lattice& L, int N) {
  Adj g(N * N * L.m);
  auto id = [&](int x, int y, int i) {
    x = ((x % N) + N) % N;
    y = ((y % N) + N) % N;
    return (x * N + y) * L.m + i;
  };
  for (int x = 0; x < N; x++)
    for (int y = 0; y < N; y++)
      for (auto& e : L.e) {
        int a = id(x, y, e[0]), b = id(x + e[2], y + e[3], e[1]);
        g[a].push_back(b);
        g[b].push_back(a);
      }
  for (auto& v : g) {
    std::sort(v.begin(), v.end());
    v.erase(std::unique(v.begin(), v.end()), v.end());
  }
  return g;
}

// Heisenberg group mod N in all three coordinates, generators x, y and optionally z.
inline Adj heisenberg(int N, bool withz) {
  auto id = [&](int a, int b, int c) {
    a = ((a % N) + N) % N;
    b = ((b % N) + N) % N;
    c = ((c % N) + N) % N;
    return (a * N + b) * N + c;
  };
  Adj g(N * N * N);
  for (int a = 0; a < N; a++)
    for (int b = 0; b < N; b++)
      for (int c = 0; c < N; c++) {
        int v = id(a, b, c);
        std::vector<int> nb = {id(a + 1, b, c), id(a, b + 1, c + a)};
        if (withz) nb.push_back(id(a, b, c + 1));
        for (int w : nb) {
          g[v].push_back(w);
          g[w].push_back(v);
        }
      }
  for (auto& v : g) {
    std::sort(v.begin(), v.end());
    v.erase(std::unique(v.begin(), v.end()), v.end());
  }
  return g;
}

inline std::vector<int> bfs(const Adj& g, const std::vector<int>& src, int maxd = 1 << 29) {
  std::vector<int> d(g.size(), -1);
  std::queue<int> q;
  for (int s : src) {
    d[s] = 0;
    q.push(s);
  }
  while (!q.empty()) {
    int v = q.front();
    q.pop();
    if (d[v] >= maxd) continue;
    for (int w : g[v])
      if (d[w] < 0) {
        d[w] = d[v] + 1;
        q.push(w);
      }
  }
  return d;
}

// Maximum matching by Edmonds' algorithm, starting from a given matching.
struct Blossom {
  const Adj& g;
  int n;
  std::vector<int> match, p, base;
  std::vector<char> used, blos;
  explicit Blossom(const Adj& g_) : g(g_), n((int)g_.size()), match(n, -1), p(n), base(n), used(n), blos(n) {}
  int lca(int a, int b) {
    std::vector<char> u(n, 0);
    for (;;) {
      a = base[a];
      u[a] = 1;
      if (match[a] == -1) break;
      a = p[match[a]];
    }
    for (;;) {
      b = base[b];
      if (u[b]) return b;
      b = p[match[b]];
    }
  }
  void mark(int v, int b, int child) {
    while (base[v] != b) {
      blos[base[v]] = blos[base[match[v]]] = 1;
      p[v] = child;
      child = match[v];
      v = p[match[v]];
    }
  }
  // search from root; returns an exposed end or -1; `used` marks outer vertices
  int find(int root) {
    std::fill(used.begin(), used.end(), 0);
    std::fill(p.begin(), p.end(), -1);
    for (int i = 0; i < n; i++) base[i] = i;
    used[root] = 1;
    std::queue<int> q;
    q.push(root);
    while (!q.empty()) {
      int v = q.front();
      q.pop();
      for (int to : g[v]) {
        if (base[v] == base[to] || match[v] == to) continue;
        if (to == root || (match[to] != -1 && p[match[to]] != -1)) {
          int cb = lca(v, to);
          std::fill(blos.begin(), blos.end(), 0);
          mark(v, cb, to);
          mark(to, cb, v);
          for (int i = 0; i < n; i++)
            if (blos[base[i]]) {
              base[i] = cb;
              if (!used[i]) {
                used[i] = 1;
                q.push(i);
              }
            }
        } else if (p[to] == -1) {
          p[to] = v;
          if (match[to] == -1) return to;
          used[match[to]] = 1;
          q.push(match[to]);
        }
      }
    }
    return -1;
  }
  bool augment(int root) {
    int v = find(root);
    if (v < 0) return false;
    while (v != -1) {
      int pv = p[v], ppv = match[pv];
      match[v] = pv;
      match[pv] = v;
      v = ppv;
    }
    return true;
  }
  void solve() {
    for (int v = 0; v < n; v++)
      if (match[v] == -1)
        for (int w : g[v])
          if (match[w] == -1) {
            match[v] = w;
            match[w] = v;
            break;
          }
    for (int v = 0; v < n; v++)
      if (match[v] == -1) augment(v);
  }
  // Gallai-Edmonds labels: 0 = D, 1 = A, 2 = C (call after solve()).
  std::vector<int> gallai_edmonds() {
    std::vector<int> lab(n, 2);
    for (int v = 0; v < n; v++)
      if (match[v] == -1) {
        find(v);
        for (int i = 0; i < n; i++)
          if (used[i]) lab[i] = 0;
      }
    for (int v = 0; v < n; v++)
      if (lab[v] == 0)
        for (int w : g[v])
          if (lab[w] == 2) lab[w] = 1;
    return lab;
  }
};

// Induced subgraph on the vertices with in[v] = 1.
inline Adj induced(const Adj& g, const std::vector<char>& in, std::vector<int>& vs, std::vector<int>& idx) {
  vs.clear();
  idx.assign(g.size(), -1);
  for (size_t v = 0; v < g.size(); v++)
    if (in[v]) {
      idx[v] = (int)vs.size();
      vs.push_back((int)v);
    }
  Adj h(vs.size());
  for (size_t i = 0; i < vs.size(); i++)
    for (int w : g[vs[i]])
      if (in[w]) h[i].push_back(idx[w]);
  return h;
}
