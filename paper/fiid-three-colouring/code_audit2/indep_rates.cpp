// random d-regular graph: independent set A by a greedy rule with rates.  An undecided vertex with j undecided neighbours joins A at rate lam[j]
// (lam[j] < 0: at once, i.e. infinite rate); the rule stops at time H.  With bounded rates and H < infinity the rule is finitary on T_d
// (graphical construction).  If T_d - A has only finite clusters, A and a 2-colouring of the clusters give a proper 3-colouring.
// Evidence only, not a proof.
// usage: indep_rates d n seed H lam0 ... lamd
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <queue>
#include <random>
#include <vector>
using namespace std;
int main(int c, char **v) {
    int d = atoi(v[1]), n = atoi(v[2]); mt19937_64 rng(atoi(v[3])); vector<double> lam(d + 1); for (int j = 0; j <= d; j++) lam[j] = atof(v[5 + j]);
    double H = atof(v[4]);
    vector<int> p(n * (size_t)d); iota(p.begin(), p.end(), 0); shuffle(p.begin(), p.end(), rng);
    vector<vector<int>> g(n);
    for (size_t i = 0; i + 1 < p.size(); i += 2) { int a = p[i] / d, b = p[i + 1] / d; if (a != b) { g[a].push_back(b); g[b].push_back(a); } }
    exponential_distribution<double> ex(1.0);
    vector<char> st(n, 0); vector<int> und(n), ver(n, 0); for (int i = 0; i < n; i++) und[i] = g[i].size();
    typedef tuple<double, int, int> E; priority_queue<E, vector<E>, greater<E>> pq; double now = 0;
    auto push = [&](int x) { double l = lam[und[x]]; if (l == 0) return; pq.push(E(l < 0 ? now : now + ex(rng) / l, x, ver[x])); };
    for (int i = 0; i < n; i++) push(i);
    while (!pq.empty()) {
        auto [t, a, ve] = pq.top(); pq.pop(); if (t > H) break;
        if (st[a] || ve != ver[a]) continue;
        now = t; st[a] = 1; vector<int> touched;
        for (int w : g[a]) if (st[w] == 0) { st[w] = 2; for (int x : g[w]) if (st[x] == 0) { und[x]--; touched.push_back(x); } }
        sort(touched.begin(), touched.end()); touched.erase(unique(touched.begin(), touched.end()), touched.end());
        for (int x : touched) if (st[x] == 0) { ver[x]++; push(x); }
    }
    long A = 0, U = 0; for (char s : st) { A += s == 1; U += s == 0; }
    vector<char> seen(n, 0); vector<int> q; int big = 0; double sum2 = 0; long cn = 0, inner = 0;
    for (int i = 0; i < n; i++) if (st[i] != 1 && !seen[i]) {
        q.assign(1, i); seen[i] = 1; size_t h = 0;
        while (h < q.size()) { int a = q[h++]; for (int w : g[a]) if (st[w] != 1) { inner++; if (!seen[w]) { seen[w] = 1; q.push_back(w); } } }
        big = max(big, (int)q.size()); sum2 += (double)q.size() * q.size(); cn += q.size();
    }
    printf("d=%d n=%d H=%g rates", d, n, H); for (double l : lam) printf(" %g", l);
    printf(": density A %.4f undecided %.4f | complement: mean degree %.3f, mean cluster %.2f, largest %d\n", (double)A / n, (double)U / n, (double)inner / cn, sum2 / cn, big);
}
