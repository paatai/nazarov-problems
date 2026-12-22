// Curated by Paata Ivanisvili
// Hostile audit A of saw-maximal-paths-2: independent check of Lemma 5.5 (corner blocks).
// Every case: ports P' (subset of the ten sites (0,i),(i,0), 1<=i<=5, not containing all of a,p,q,b), obstacles Ob'
// (subset of {c,p,a,q,b,d}, disjoint from P', closed under a=>p, b=>q, d=>p,q), states of the arcs along (5.1).
// For every case disjoint paths are searched by Dijkstra with a cost that grows with the distance to the boundary
// (several orders and random costs if the first attempt fails), then by exhaustive backtracking.
// Each solution is verified by a separate function from the definition of the lemma.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <map>
#include <queue>
#include <algorithm>
#include <functional>
using namespace std;
typedef vector<int> VI;
const int N = 6;
int id(int x, int y) { return x * N + y; }
int X(int v) { return v / N; }
int Y(int v) { return v % N; }
int nb(int v, int k) {
  static const int dx[4] = {0, 0, 1, -1}, dy[4] = {1, -1, 0, 0};
  int x = X(v) + dx[k], y = Y(v) + dy[k];
  return (x < 0 || y < 0 || x >= N || y >= N) ? -1 : id(x, y);
}
struct Link { int s, t; };
struct Case { vector<int> ports; vector<int> ob; vector<int> st; };  // states: 0=S0 1=N0 2=S1 3=N1
bool letterS(int st) { return st == 0 || st == 2; }
bool digit1(int st) { return st == 2 || st == 3; }

vector<Link> links_of(const Case& c) {
  vector<Link> L;
  int r = c.ports.size();
  for (int i = 0; i <= r; i++)
    if (letterS(c.st[i])) L.push_back({i ? c.ports[i - 1] : id(0, 5), i < r ? c.ports[i] : id(5, 0)});
  for (int i = 0; i <= r;) {
    if (!digit1(c.st[i])) { i++; continue; }
    int j = i;
    while (j < r && digit1(c.st[j + 1])) j++;
    L.push_back({i ? c.ports[i - 1] : id(1, 5), j < r ? c.ports[j] : id(5, 1)});
    i = j + 1;
  }
  return L;
}
bool verify(const Case& c, const vector<Link>& L, const vector<VI>& sol) {
  if (sol.size() != L.size()) return false;
  set<int> ports(c.ports.begin(), c.ports.end()), ob(c.ob.begin(), c.ob.end()), used;
  for (size_t i = 0; i < L.size(); i++) {
    const VI& p = sol[i];
    if (p.empty() || p.front() != L[i].s || p.back() != L[i].t) return false;
    for (size_t j = 0; j < p.size(); j++) {
      if (used.count(p[j]) || ob.count(p[j])) return false;
      used.insert(p[j]);
      if (ports.count(p[j]) && j != 0 && j + 1 != p.size()) return false;
      if (j && abs(X(p[j]) - X(p[j - 1])) + abs(Y(p[j]) - Y(p[j - 1])) != 1) return false;
    }
  }
  return true;
}
double cost_[N * N];
bool route(const Link& l, vector<char>& blocked, VI& path) {
  // blocked: obstacles, ports and used sites; the ends of the own link are allowed if they are not used
  vector<double> d(N * N, 1e18);
  VI pr(N * N, -1);
  priority_queue<pair<double, int>, vector<pair<double, int>>, greater<pair<double, int>>> q;
  if (blocked[l.s] == 2 || blocked[l.t] == 2) return false;
  d[l.s] = 0; q.push({0, l.s});
  while (!q.empty()) {
    auto [dd, v] = q.top(); q.pop();
    if (dd > d[v]) continue;
    if (v == l.t) break;
    for (int k = 0; k < 4; k++) {
      int w = nb(v, k);
      if (w < 0 || (blocked[w] && w != l.t)) continue;
      double e = dd + cost_[w];
      if (e < d[w]) { d[w] = e; pr[w] = v; q.push({e, w}); }
    }
  }
  if (d[l.t] > 1e17) return false;
  path.clear();
  for (int v = l.t; v != -1; v = pr[v]) path.push_back(v);
  reverse(path.begin(), path.end());
  for (int v : path) blocked[v] = 2;
  return true;
}
bool exhaustive(const vector<Link>& L, size_t i, vector<char>& bl, vector<VI>& sol, long& budget) {
  if (i == L.size()) return true;
  if (bl[L[i].s] == 2 || bl[L[i].t] == 2) return false;
  VI path{L[i].s};
  char old = bl[L[i].s];
  bl[L[i].s] = 2;
  function<bool(int)> go = [&](int v) -> bool {
    if (--budget < 0) return false;
    if (v == L[i].t) { sol[i] = path; return exhaustive(L, i + 1, bl, sol, budget); }
    for (int k = 0; k < 4; k++) {
      int w = nb(v, k);
      if (w < 0 || (bl[w] && w != L[i].t) || bl[w] == 2) continue;
      char o = bl[w];
      bl[w] = 2; path.push_back(w);
      if (go(w)) return true;
      path.pop_back(); bl[w] = o;
    }
    return false;
  };
  if (go(L[i].s)) return true;
  bl[L[i].s] = old;
  return false;
}
int main() {
  const int c = id(0, 0), p = id(0, 1), a = id(0, 2), q = id(1, 0), b = id(2, 0), dd = id(1, 1);
  VI ten;
  for (int i = 5; i >= 1; i--) ten.push_back(id(0, i));
  for (int i = 1; i <= 5; i++) ten.push_back(id(i, 0));
  long cases = 0, first = 0, later = 0, exh = 0, fail = 0, bad = 0;
  map<int, long> by_links;
  VI obs{c, p, a, q, b, dd};
  for (int mask = 0; mask < 1024; mask++) {
    Case C;
    for (int i = 0; i < 10; i++) if (mask >> i & 1) C.ports.push_back(ten[i]);
    set<int> P(C.ports.begin(), C.ports.end());
    if (P.count(a) && P.count(p) && P.count(q) && P.count(b)) continue;
    for (int om = 0; om < 64; om++) {
      set<int> O;
      for (int i = 0; i < 6; i++) if (om >> i & 1) O.insert(obs[i]);
      bool ok = true;
      for (int v : O) if (P.count(v)) ok = false;
      if (O.count(a) && !O.count(p)) ok = false;
      if (O.count(b) && !O.count(q)) ok = false;
      if (O.count(dd) && !(O.count(p) && O.count(q))) ok = false;
      if (!ok) continue;
      C.ob.assign(O.begin(), O.end());
      int r = C.ports.size();
      vector<VI> seqs;
      for (int s0 = 0; s0 < 4; s0++) seqs.push_back({s0});
      for (int i = 0; i < r; i++) {
        vector<VI> nx;
        for (auto& s : seqs) {
          static const vector<VI> to{{1}, {0, 3}, {3}, {1, 2}};
          for (int t : to[s.back()]) { VI u = s; u.push_back(t); nx.push_back(u); }
        }
        seqs.swap(nx);
      }
      for (auto& s : seqs) {
        C.st = s;
        cases++;
        vector<Link> L = links_of(C);
        by_links[L.size()]++;
        vector<VI> sol(L.size());
        bool done = false;
        for (int att = 0; att < 60 && !done; att++) {
          for (int v = 0; v < N * N; v++) {
            int depth = min(X(v), Y(v));
            cost_[v] = 1 + (att == 0 ? 10.0 * depth : att == 1 ? 0.01 * depth : (rand() % 1000) / 50.0 + 3.0 * depth);
          }
          VI ord(L.size());
          for (size_t i = 0; i < L.size(); i++) ord[i] = i;
          if (att > 2) random_shuffle(ord.begin(), ord.end());
          vector<char> bl(N * N, 0);
          for (int v : C.ob) bl[v] = 1;
          for (int v : C.ports) bl[v] = 1;
          bool ok2 = true;
          for (int i : ord) if (!route(L[i], bl, sol[i])) { ok2 = false; break; }
          if (ok2) { done = true; (att == 0 ? first : later)++; }
        }
        if (!done) {
          vector<char> bl(N * N, 0);
          for (int v : C.ob) bl[v] = 1;
          for (int v : C.ports) bl[v] = 1;
          long budget = 200000000;
          if (exhaustive(L, 0, bl, sol, budget)) { done = true; exh++; }
          else {
            fail++;
            if (fail <= 20) {
              printf("FAIL (budget left %ld): ports", budget);
              for (int v : C.ports) printf(" (%d,%d)", X(v), Y(v));
              printf(" ob");
              for (int v : C.ob) printf(" (%d,%d)", X(v), Y(v));
              printf(" states");
              for (int t : C.st) printf(" %d", t);
              printf("\n");
            }
          }
        }
        if (done && !verify(C, L, sol)) bad++;
      }
    }
  }
  printf("cases %ld: solved at the first attempt %ld, with other costs or orders %ld, by exhaustive search %ld, failures %ld, wrong solutions %ld\n",
         cases, first, later, exh, fail, bad);
  for (auto& kv : by_links) printf("  %d links: %ld cases\n", kv.first, kv.second);
  return fail || bad;
}
