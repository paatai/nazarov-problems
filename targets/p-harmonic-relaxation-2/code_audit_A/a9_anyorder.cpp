// Audit A, test 9: Theorems 7 and 8 (constructor_A2.md): graphs G1 (one arm, data 0) and G2 (two arms, data 0 and 1), f_0 = 1 on I.
// Orders of the updates: rnd (uniform), cyc (fixed cyclic), desc (clique vertices always in decreasing order of their value, arms swept in between),
// greedy (largest decrease f(u) - Mf(u)), greedyK (largest d_u*(decrease)). For every order the proof claims, at all times,
//   Lemma 11: Y >= f(v0), #{v in K': f(v) > Y+mu} <= m'/10;  Lemma 12: Y(t) <= Y(t+B) + mu(t+B), B = floor(m'/5).
// Output: violations, and tau(eps)/(n^{2p/(p-1)} eps^{-rho}) (G2, p<2) or tau(eps)/(n^{2p/(p-1)} log(1/eps)) (G1).
// g++ -O2 -march=native -o a9 a9_anyorder.cpp ; nice -n 10 ./a9 p G1|G2 order secs n1 n2 ...
#include "relax.hpp"
#include <ctime>
std::mt19937_64 rng(5);
int main(int argc, char **argv) {
  double p = atof(argv[1]); std::string gr = argv[2], ord = argv[3]; double secs = atof(argv[4]); double rho = (2 - p) / (p - 1), ex = 2 * p / (p - 1);
  for (int a = 5; a < argc; a++) {
    int n = atoi(argv[a]), m, L; if (gr == "G1") { m = n / 2; L = n - m + 1; } else { m = n / 2; if ((n - m) % 2) m--; L = (n - m) / 2 + 1; }
    Graph g(n); for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) g.edge(i, j); // vertex 0 = v0
    int id = m; vector<vector<int>> arms; int na = gr == "G1" ? 1 : 2;
    for (int k = 0; k < na; k++) { vector<int> ar; int prev = 0; for (int j = 1; j < L; j++) { g.edge(prev, id); prev = id; ar.push_back(id++); } g.bd[prev].push_back({k == 0 ? 0.0 : 1.0, 1}); arms.push_back(ar); }
    vector<double> h(n, gr == "G1" ? 0.0 : 0.5); if (gr == "G2") for (int k = 0; k < 2; k++) for (int j = 1; j < L; j++) h[arms[k][j - 1]] = .5 + (k == 0 ? -1 : 1) * double(j) / (2 * L);
    double hr = 0; for (int u = 0; u < n; u++) hr = std::max(hr, std::fabs(h[u] - pmean(g, h, u, p)));
    int mp = m - 1, B = mp / 5; vector<double> eps = {0.5, 0.25, 0.1, 1e-2, 1e-3, 1e-4}; vector<double> tau(eps.size(), -1);
    vector<double> f(n, 1.0), Yh; vector<double> hist(B + 1, 1.0); size_t k = 0; unsigned long long t = 0; long v11a = 0, v11b = 0, v12 = 0, v0 = 0; double maxfrac = 0; clock_t c0 = clock(); bool lim = false;
    vector<int> cyc(n); for (int i = 0; i < n; i++) cyc[i] = i; int pos = 0; vector<int> plan; size_t pp = 0;
    double tolv = 1e-12;
    while (k < eps.size()) {
      int u;
      if (ord == "rnd") u = rng() % n; else if (ord == "cyc") { u = cyc[pos]; pos = (pos + 1) % n; }
      else if (ord == "desc") { if (pp >= plan.size()) { plan.clear(); pp = 0; plan.push_back(0); vector<int> o; for (int i = 1; i < m; i++) o.push_back(i); std::sort(o.begin(), o.end(), [&](int x, int y) { return f[x] > f[y]; }); for (int i = 0; i < (int)o.size(); i++) { plan.push_back(o[i]); if (i % 3 == 2) plan.push_back(0); } for (auto &ar : arms) for (int x : ar) plan.push_back(x); } u = plan[pp++]; }
      else { u = 0; double bs = -1; for (int w = 0; w < n; w++) { double s = (f[w] - pmean(g, f, w, p)) * (ord == "greedyK" ? g.nb[w].size() + g.bd[w].size() : 1.0); if (s > bs) { bs = s; u = w; } } }
      double y = pmean(g, f, u, p); if (y > f[u] + 1e-13) v0++; f[u] = std::min(y, f[u]); t++;
      double Y = 1e9; for (int i = 1; i < m; i++) Y = std::min(Y, f[i]);
      double Q = 0; for (auto &ar : arms) Q += phi(f[0] - (ar.empty() ? 0 : f[ar[0]]), p); if (Q < 0) Q = 0;
      double mu = std::pow(10 * Q / (double(mp) * mp), 1 / (p - 1)); int c = 0; for (int i = 1; i < m; i++) c += f[i] > Y + mu + tolv;
      if (Y < f[0] - tolv) v11a++; if (c > mp / 10.0) v11b++; maxfrac = std::max(maxfrac, double(c) / mp);
      if (t >= (unsigned long long)B && hist[(t - B) % (B + 1)] > Y + mu + tolv) v12++; hist[t % (B + 1)] = Y;
      double mx = 0; if ((t & 7) == 0 || true) for (int w = 0; w < n; w++) mx = std::max(mx, std::fabs(f[w] - h[w]));
      while (k < eps.size() && mx <= eps[k]) tau[k++] = t;
      if ((t & 1023) == 0 && double(clock() - c0) / CLOCKS_PER_SEC > secs) { lim = true; break; }
    }
    printf("p=%.2f %s %-7s n=%3d m=%d L=%d B=%d hres=%.0e steps=%llu%s viol: monot %ld, L11 %ld/%ld (max frac %.3f), L12 %ld | ", p, gr.c_str(), ord.c_str(), n, m, L, B, hr, t, lim ? " (time limit)" : "", v0, v11a, v11b, maxfrac, v12);
    for (size_t i = 0; i < eps.size(); i++) if (tau[i] >= 0) printf(" %g:%.4g", eps[i], tau[i] / (std::pow(n, ex) * (gr == "G2" ? std::pow(eps[i], -rho) : std::log(1 / eps[i]))));
    printf("\n"); fflush(stdout);
  }
}
