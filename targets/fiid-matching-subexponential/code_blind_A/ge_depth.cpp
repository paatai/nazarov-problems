// Curated by Paata Ivanisvili
// Test of Lemma 4 (depth of the Gallai-Edmonds set A inside a finite region F) and of the growth
// inequality of Lemma 3.  For random and hill-climbed regions F we print max_{a in A(F)} dist(a, F^c).
// Lemma 4 predicts a bound that does not depend on the size of F when the lattice is non-bipartite.
// Usage: ge_depth <seed> <rounds> <climb steps>
#include "ge_common.h"

struct Result {
  int depth, sizeA, sizeD, def, nF;
};

static Result analyse(const Adj& g, const std::vector<char>& inF, bool check, int d, long& viol, long& tight) {
  std::vector<int> vs, idx;
  Adj h = induced(g, inF, vs, idx);
  Blossom B(h);
  B.solve();
  std::vector<int> lab = B.gallai_edmonds();
  std::vector<int> out;
  for (size_t v = 0; v < g.size(); v++)
    if (!inF[v]) out.push_back((int)v);
  std::vector<int> dist = bfs(g, out);
  Result r{0, 0, 0, 0, (int)vs.size()};
  // components of D
  std::vector<int> comp(h.size(), -1), csize;
  for (size_t i = 0; i < h.size(); i++)
    if (lab[i] == 0 && comp[i] < 0) {
      int c = (int)csize.size();
      csize.push_back(0);
      std::vector<int> st = {(int)i};
      comp[i] = c;
      while (!st.empty()) {
        int v = st.back();
        st.pop_back();
        csize[c]++;
        for (int w : h[v])
          if (lab[w] == 0 && comp[w] < 0) {
            comp[w] = c;
            st.push_back(w);
          }
      }
    }
  int nA = 0;
  for (size_t i = 0; i < h.size(); i++) {
    if (lab[i] == 1) {
      nA++;
      r.depth = std::max(r.depth, dist[vs[i]]);
    }
    if (lab[i] == 0) r.sizeD++;
    if (B.match[i] == -1) r.def++;
  }
  r.sizeA = nA;
  // consistency: deficiency = c(D) - |A|, components of D odd, and the global count of Lemma 3
  if ((int)csize.size() - nA != r.def) viol++;
  for (int s : csize)
    if (s % 2 == 0) viol++;
  if (check) {
    // sum_K (|dK| - d) + 2e(A) + e(A, V \ (A u D)) + d def = e(D, F^c)
    long lhs = (long)d * r.def, rhs = 0;
    std::vector<long> bd(csize.size(), 0);
    for (size_t i = 0; i < h.size(); i++) {
      int v = vs[i];
      for (int w : g[v]) {
        int j = inF[w] ? idx[w] : -1;
        if (lab[i] == 0) {
          if (j < 0) rhs++;
          if (j < 0 || lab[j] != 0) bd[comp[i]]++;
        }
        if (lab[i] == 1 && (j < 0 || lab[j] != 0)) lhs++;
      }
    }
    for (size_t c = 0; c < bd.size(); c++) {
      lhs += bd[c] - d;
      if (bd[c] < d) viol++;                       // Lemma 2(a)
      if (csize[c] > 1 && bd[c] < d + 1) tight++;  // Lemma 2(b), possible only for the exceptional lattice
    }
    if (lhs != rhs) viol++;
  }
  return r;
}

int main(int argc, char** argv) {
  int seed = argc > 1 ? atoi(argv[1]) : 1, rounds = argc > 2 ? atoi(argv[2]) : 20,
      climb = argc > 3 ? atoi(argv[3]) : 200;
  std::mt19937 rng(seed);
  for (auto& L : lattices()) {
    int per = L.m;
    int N = per == 1 ? 40 : (per <= 3 ? 26 : 20);
    Adj g = torus(L, N);
    int d = (int)g[0].size();
    printf("== %s: torus with %zu vertices, degree %d\n", L.name.c_str(), g.size(), d);
    int c0 = (N / 2 * N + N / 2) * L.m;
    std::vector<int> dc = bfs(g, {c0});
    for (int n : {4, 7, 10, 13}) {
      int best = 0, bestclimb = 0;
      long viol = 0, tight = 0;
      double meanA = 0;
      for (int t = 0; t < rounds; t++) {
        double p = std::vector<double>{0.0, 0.01, 0.03, 0.06, 0.1, 0.2, 0.3}[t % 7];
        std::vector<char> in(g.size(), 0);
        for (size_t v = 0; v < g.size(); v++)
          if (dc[v] <= n && std::uniform_real_distribution<>(0, 1)(rng) >= p) in[v] = 1;
        Result r = analyse(g, in, true, d, viol, tight);
        best = std::max(best, r.depth);
        meanA += r.nF ? (double)r.sizeA / r.nF : 0;
      }
      // hill climbing on the depth of A, then on |A|
      std::vector<char> in(g.size(), 0);
      for (size_t v = 0; v < g.size(); v++)
        if (dc[v] <= n) in[v] = 1;
      Result cur = analyse(g, in, true, d, viol, tight);
      bestclimb = cur.depth;
      std::vector<int> ball;
      for (size_t v = 0; v < g.size(); v++)
        if (dc[v] <= n) ball.push_back((int)v);
      int steps = n <= 7 ? climb : climb / 4;
      for (int t = 0; t < steps; t++) {
        std::vector<char> in2 = in;
        int k = 1 + rng() % 3;
        for (int i = 0; i < k; i++) {
          int v = ball[rng() % ball.size()];
          in2[v] ^= 1;
        }
        Result r = analyse(g, in2, false, d, viol, tight);
        long s1 = 1000L * r.depth + r.sizeA, s0 = 1000L * cur.depth + cur.sizeA;
        if (s1 >= s0) {
          cur = r;
          in = in2;
          bestclimb = std::max(bestclimb, r.depth);
        }
      }
      printf("  n=%2d  random F: max depth of A = %d, mean |A|/|F| = %.3f | hill-climbed: max depth %d, |A|=%d of |F|=%d, def %d | violations %ld, tight non-trivial K %ld\n",
             n, best, meanA / rounds, bestclimb, cur.sizeA, cur.nF, cur.def, viol, tight);
      fflush(stdout);
    }
  }
  return 0;
}
