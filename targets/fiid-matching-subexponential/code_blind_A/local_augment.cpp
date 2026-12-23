// Curated by Paata Ivanisvili
// Test of Lemma 5: a matching is made maximum inside every ball B_R(u) around every uncovered vertex u,
// for R = 1, 2, 3, ...  Lemma 5 (with Y a ball or a geodesic) predicts for non-bipartite lattices that two
// uncovered vertices then have distance >= R - const, so that their density is O(1/|B_{R/2}|).
// We print the density of uncovered vertices, the smallest distance between two of them, and the total
// density of vertices whose partner was changed so far.
// Usage: local_augment <seed> <Rmax>
#include <cmath>

#include "ge_common.h"

struct Global {
  const Adj& g;
  std::vector<int> M;
  long changed = 0;
  explicit Global(const Adj& g_) : g(g_), M(g_.size(), -1) {}
};

// make M maximum inside the ball B_R(u); returns true if something changed
static bool improve(Global& G, int u, int R, std::vector<int>& mark) {
  const Adj& g = G.g;
  std::vector<int> ball = {u};
  std::vector<int> dist = {0};
  mark[u] = 0;
  for (size_t i = 0; i < ball.size(); i++) {
    if (dist[i] >= R) continue;
    for (int w : g[ball[i]])
      if (mark[w] < 0) {
        mark[w] = (int)ball.size();
        ball.push_back(w);
        dist.push_back(dist[i] + 1);
      }
  }
  std::vector<int> F, idx(ball.size(), -1);
  for (size_t i = 0; i < ball.size(); i++) {
    int v = ball[i];
    if (G.M[v] < 0 || mark[G.M[v]] >= 0) {
      idx[i] = (int)F.size();
      F.push_back(v);
    }
  }
  int unc = 0;
  for (int v : F) unc += G.M[v] < 0;
  bool ch = false;
  if (unc >= 2) {
    Adj h(F.size());
    for (size_t i = 0; i < F.size(); i++)
      for (int w : g[F[i]])
        if (mark[w] >= 0 && idx[mark[w]] >= 0) h[i].push_back(idx[mark[w]]);
    Blossom B(h);
    for (size_t i = 0; i < F.size(); i++) B.match[i] = G.M[F[i]] < 0 ? -1 : idx[mark[G.M[F[i]]]];
    for (size_t i = 0; i < F.size(); i++)
      if (B.match[i] < 0 && B.augment((int)i)) ch = true;
    if (ch)
      for (size_t i = 0; i < F.size(); i++) {
        int nm = B.match[i] < 0 ? -1 : F[B.match[i]];
        if (nm != G.M[F[i]]) {
          G.changed++;
          G.M[F[i]] = nm;
        }
      }
  }
  for (int v : ball) mark[v] = -1;
  return ch;
}

static void run(const std::string& name, const Adj& g, int Rmax, std::mt19937& rng) {
  int n = (int)g.size();
  Global G(g);
  std::vector<int> ord(n);
  for (int i = 0; i < n; i++) ord[i] = i;
  std::shuffle(ord.begin(), ord.end(), rng);
  for (int v : ord)
    if (G.M[v] < 0) {
      std::vector<int> c;
      for (int w : g[v])
        if (G.M[w] < 0) c.push_back(w);
      if (!c.empty()) {
        int w = c[rng() % c.size()];
        G.M[v] = w;
        G.M[w] = v;
      }
    }
  std::vector<int> mark(n, -1), ballsize(Rmax + 1, 0);
  {
    std::vector<int> d = bfs(g, {0});
    for (int v = 0; v < n; v++)
      for (int r = std::max(0, d[v]); r <= Rmax; r++)
        if (d[v] >= 0 && d[v] <= r) ballsize[r]++;
  }
  printf("== %s: %d vertices, degree %zu\n", name.c_str(), n, g[0].size());
  printf("   R |B_R|  uncovered  density   density*|B_{R/2}|  min.dist  total changed/n\n");
  for (int R = 1; R <= Rmax; R++) {
    bool any = true;
    while (any) {
      any = false;
      std::vector<int> U;
      for (int v = 0; v < n; v++)
        if (G.M[v] < 0) U.push_back(v);
      std::shuffle(U.begin(), U.end(), rng);
      for (int u : U)
        if (G.M[u] < 0 && improve(G, u, R, mark)) any = true;
    }
    std::vector<int> U;
    for (int v = 0; v < n; v++)
      if (G.M[v] < 0) U.push_back(v);
    int md = 1 << 29;
    for (int u : U) {
      std::vector<int> d = bfs(g, {u}, std::min(md, 4 * Rmax));
      for (int v : U)
        if (v != u && d[v] > 0) md = std::min(md, d[v]);
    }
    printf("  %2d %5d  %8zu  %.6f   %.3f   %s  %.4f\n", R, ballsize[R], U.size(), (double)U.size() / n,
           (double)U.size() / n * ballsize[R / 2], md > 1000000 ? "  -" : std::to_string(md).c_str(),
           (double)G.changed / n);
    fflush(stdout);
    if (U.size() <= 1) break;
  }
}

int main(int argc, char** argv) {
  int seed = argc > 1 ? atoi(argv[1]) : 1, Rmax = argc > 2 ? atoi(argv[2]) : 12;
  std::mt19937 rng(seed);
  for (auto& L : lattices()) {
    int N = L.m == 1 ? 200 : (L.m == 2 ? 140 : (L.m == 3 ? 116 : 84));
    run(L.name, torus(L, N), Rmax, rng);
  }
  run("Heisenberg group mod 30, generators x,y,z (non-bipartite, growth n^4)", heisenberg(30, true), std::min(Rmax, 7), rng);
  return 0;
}
