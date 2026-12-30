// Curated by Paata Ivanisvili
// Stand-alone verifier (interval arithmetic only, no search).
// usage: ./verify N1 N2 ../cert/cmp.txt ../cert/cells/c_*.txt
// For every certificate file: all cells belong to one group n..u of dimensions, every cell is proved (p/a<1 in pass 1, Psi^+_r(p/a)<1 in pass 2), and the closed
// cells of each pass cover {0<=r<=.19} x {0<=h<=1}.  At the end: every integer N in [N1,N2] belongs to a proved group.  Exit code 0 only if everything holds.
#include "certio.hpp"
#include <set>
#include <ctime>

// exact test on the integer grid: over every elementary r-interval the h-intervals must cover [0,400]
static bool covers(const std::vector<const Rec *> &v) {
  std::set<double> R;
  for (auto *z : v) { R.insert(z->ra); R.insert(z->rb); }
  std::vector<double> g(R.begin(), R.end());
  if (g.empty() || g.front() > 0 || g.back() < 19000) return false;
  for (size_t i = 0; i + 1 < g.size(); i++) {
    std::vector<std::pair<double, double>> h;
    for (auto *z : v) if (z->ra <= g[i] && z->rb >= g[i + 1]) h.push_back({z->ha, z->hb});
    std::sort(h.begin(), h.end());
    double t = 0;
    for (auto &q : h) if (q.first <= t) t = std::max(t, q.second);
    if (t < 400) return false;
  }
  return true;
}

static bool check_file(const char *name, std::set<int> &dims, size_t &ncells) {
  FILE *f = fopen(name, "r");
  if (!f) { printf("cannot open %s\n", name); return false; }
  std::vector<Rec> R;
  bool ok = true;
  try { Rec r; while (get_rec(f, r)) R.push_back(r); } catch (std::exception &e) { printf("%s: %s\n", name, e.what()); ok = false; }
  fclose(f);
  if (!ok || R.empty()) { printf("%s: no valid certificate\n", name); return false; }
  int n = R[0].n, u = R[0].u;
  double w[3] = {0, 0, 0};
  std::vector<const Rec *> P[3];
  for (auto &z : R) {
    double s = 9;
    if (z.n != n || z.u != u) { ok = false; printf("   %s: mixed groups\n", name); break; }
    try { s = prove_rec(z, nullptr); } catch (std::exception &e) { printf("   %s: r[%g,%g] h[%g,%g] pass %d\n", e.what(), z.ra, z.rb, z.ha, z.hb, z.pass); }
    if (!(s < 1)) { ok = false; printf("   cell fails: r[%g,%g] h[%g,%g] pass %d value %g\n", z.ra, z.rb, z.ha, z.hb, z.pass, s); }
    w[z.pass] = std::max(w[z.pass], s);
    P[z.pass].push_back(&z);
  }
  bool c1 = covers(P[1]), c2 = covers(P[2]);
  if (!c1 || !c2) printf("   %s: the cells of pass %d do not cover the rectangle\n", name, c1 ? 2 : 1);
  ok = ok && c1 && c2;
  printf("n=%d-%d: %s   pass 1: %zu cells, p/a<=%.9f   pass 2: %zu cells, score<=%.9f\n", n, u, ok ? "PROVED" : "NOT PROVED", P[1].size(), w[1], P[2].size(), w[2]);
  fflush(stdout);
  if (ok) for (int N = n; N <= u; N++) dims.insert(N);
  ncells += R.size();
  return ok;
}

int main(int argc, char **argv) {
  if (argc < 5) { printf("usage: ./verify N1 N2 ../cert/cmp.txt ../cert/cells/c_*.txt\n"); return 2; }
  fesetround(FE_UPWARD);
  int N1 = atoi(argv[1]), N2 = atoi(argv[2]), bad = 0;
  size_t ncells = 0;
  std::set<int> dims;
  clock_t t0 = clock();
  try { self_test(); load_cmp(argv[3]); } catch (std::exception &e) { printf("%s\n", e.what()); return 2; }
  printf("Curated by Paata Ivanisvili\n");
  for (int a = 4; a < argc; a++) if (!check_file(argv[a], dims, ncells)) bad++;
  std::vector<int> miss;
  for (int N = N1; N <= N2; N++) if (!dims.count(N)) miss.push_back(N);
  printf("files %d, failures %d, cells %zu, distinct rows %zu, cpu %.1f s\n", argc - 4, bad, ncells, rowok.size(), double(clock() - t0) / CLOCKS_PER_SEC);
  if (N1 <= N2 && miss.empty() && !bad) printf("EVERY integer N in [%d,%d] belongs to a proved group.\n", N1, N2);
  else { printf("NOT COMPLETE: missing dimensions"); for (int N : miss) printf(" %d", N); printf("\n"); }
  return bad || !miss.empty() || N1 > N2 ? 1 : 0;
}
