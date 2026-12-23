// Curated by Paata Ivanisvili
// Hostile audit A of saw-maximal-paths-2, part 2: independent implementation of Lemma 4.1 (re-linking along the boundary of a
// domain R that is a union of blocks; R and its complement connected).  Mode (i): R finite, the path starts and ends outside R.
// Mode (ii): the complement of R is finite, the path starts and ends in R at depth >= 7.
// The result is checked against the statement of the lemma only.
// usage: domain_check seed cases side [patterns]      (side of the blocks 20..40; port patterns for each domain, negative: patterns only)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <map>
#include <queue>
#include <random>
#include <algorithm>
#include <string>
using namespace std;
typedef pair<int, int> Pt;
typedef vector<Pt> Path;
mt19937_64 rng;
int rnd(int n) { return (int)(rng() % n); }
string err;
bool fail(const string& s) { err = s; return false; }
const int DX[4] = {1, 0, -1, 0}, DY[4] = {0, 1, 0, -1};
Pt operator+(Pt a, Pt b) { return {a.first + b.first, a.second + b.second}; }
Pt operator-(Pt a, Pt b) { return {a.first - b.first, a.second - b.second}; }
Pt times(int k, Pt a) { return {k * a.first, k * a.second}; }
int A;                    // box [0,A)^2 that contains the path
vector<int> inR, depth_;  // inR: 1 if the site belongs to R; depth in R
bool box(Pt a) { return a.first >= 0 && a.second >= 0 && a.first < A && a.second < A; }
int& R(Pt a) { return inR[a.first * A + a.second]; }
int depth(Pt a) { return depth_[a.first * A + a.second]; }
bool isin(Pt a) { return box(a) && R(a); }

struct Ring {
  vector<Pt> g;             // depth 0 sites in cyclic order
  vector<int> type;         // 0 straight, 1 convex, 2 reflex
  vector<Pt> in;            // depth 1 neighbour (straight sites)
  map<Pt, int> pos;
};
bool make_ring(Ring& r, bool outer_infinite) {
  set<Pt> G;
  for (int x = 1; x + 1 < A; x++) for (int y = 1; y + 1 < A; y++) if (R({x, y}) && depth({x, y}) == 0) G.insert({x, y});
  if (G.empty()) return fail("empty ring");
  Pt a = *G.begin(), prev(-1, -1), cur = a;
  r.g.clear();
  do {
    r.g.push_back(cur);
    vector<Pt> nb;
    for (int k = 0; k < 4; k++) { Pt b = cur + Pt(DX[k], DY[k]); if (G.count(b)) nb.push_back(b); }
    if (nb.size() != 2) return fail("ring is not a cycle");
    Pt nx = nb[0] == prev ? nb[1] : nb[0];
    prev = cur; cur = nx;
  } while (cur != a);
  if (r.g.size() != G.size()) return fail("ring has several components");
  int L = r.g.size();
  r.type.assign(L, 0); r.in.assign(L, Pt(-1, -1)); r.pos.clear();
  for (int t = 0; t < L; t++) {
    r.pos[r.g[t]] = t;
    int out = 0;
    Pt o;
    for (int k = 0; k < 4; k++) { Pt b = r.g[t] + Pt(DX[k], DY[k]); if (!R(b)) { out++; o = Pt(DX[k], DY[k]); } }
    if (out == 2) r.type[t] = 1;
    else if (out == 0) r.type[t] = 2;
    else if (out == 1) { r.in[t] = r.g[t] - o; if (depth(r.in[t]) != 1) return fail("depth of the inner neighbour"); }
    else return fail("three outer neighbours");
  }
  return true;
}
struct Frame { Pt c, u, v; };  // local coordinates of a convex corner: ring order (0,5),...,(0,0),...,(5,0)
Pt loc(const Frame& f, int a, int b) { return f.c + times(a, f.u) + times(b, f.v); }
enum { S0, N0, S1, N1 };
bool letterS(int s) { return s == S0 || s == S1; }
bool digit1(int s) { return s == S1 || s == N1; }

bool realise(const Ring& r, const vector<int>& ports, const vector<int>& state, const set<Pt>& Ob, map<Pt, vector<Pt>>& adj) {
  int L = r.g.size(), n = ports.size();
  adj.clear();
  auto link = [&](Pt a, Pt b) { adj[a].push_back(b); adj[b].push_back(a); };
  vector<int> st(L), isport(L, -1), block(L, -1);
  for (int i = 0; i < n; i++) isport[ports[i]] = i;
  for (int i = 0; i < n; i++) for (int t = ports[i];;) { st[t] = state[i]; t = (t + 1) % L; if (t == ports[(i + 1) % n]) break; }
  vector<int> corners;
  for (int t = 0; t < L; t++) if (r.type[t] == 1) { corners.push_back(t); for (int i = -5; i <= 5; i++) { int s = (t + i + L) % L; if (block[s] != -1) return fail("corner blocks overlap"); if (i && r.type[s]) return fail("corner too close"); block[s] = t; } }
  // steps of the ring that are not inside a corner block
  for (int t = 0; t < L; t++) {
    int t2 = (t + 1) % L;
    if (block[t] != -1 && block[t] == block[t2]) continue;
    if (letterS(st[t])) link(r.g[t], r.g[t2]);
    if (digit1(st[t])) {
      if (r.type[t] == 2) {          // the step after a reflex corner: from the third additional site to in[t2]
        Pt q = r.g[t] + (r.in[t2] - r.g[t2]);
        link(q, r.in[t2]);
      } else if (r.type[t2] == 2) {  // the step before a reflex corner, and the three additional sites
        int t3 = (t2 + 1) % L;
        Pt a = r.g[t2] + (r.in[t] - r.g[t]), b = r.g[t2] + (r.in[t3] - r.g[t3]), d = a + (r.in[t3] - r.g[t3]);
        if (depth(a) != 1 || depth(b) != 1 || depth(d) != 1) return fail("second ring at a reflex corner");
        link(r.in[t], a); link(a, d); link(d, b);
      } else link(r.in[t], r.in[t2]);
    }
    if (block[t] == -1 && isport[t] != -1) {
      int bf = st[(t + L - 1) % L], af = st[t];
      if ((bf == N0 && af == N1) || (bf == N1 && af == N0)) link(r.g[t], r.in[t]);
    }
  }
  for (int t : corners) {
    Frame f{r.g[t], r.g[(t + 1) % L] - r.g[t], r.g[(t + L - 1) % L] - r.g[t]};
    vector<int> pj;  // positions of the ports in the block, -5..5
    for (int j = -5; j <= 5; j++) if (isport[(t + j + L) % L] != -1) pj.push_back(j);
    vector<int> s{st[(t - 6 + L) % L]};
    for (int j : pj) s.push_back(st[(t + j + L) % L]);
    auto bp = [&](int i) { return pj[i] < 0 ? Pt(0, -pj[i]) : Pt(pj[i], 0); };
    int m = pj.size();
    vector<pair<Pt, Pt>> lk;
    for (int i = 0; i <= m; i++) if (letterS(s[i])) lk.push_back({i ? bp(i - 1) : Pt(0, 5), i < m ? bp(i) : Pt(5, 0)});
    for (int i = 0; i <= m;) {
      if (!digit1(s[i])) { i++; continue; }
      int j = i;
      while (j < m && digit1(s[j + 1])) j++;
      lk.push_back({i ? bp(i - 1) : Pt(1, 5), j < m ? bp(j) : Pt(5, 1)});
      i = j + 1;
    }
    int bl[6][6] = {};
    for (int a = 0; a < 6; a++) for (int b = 0; b < 6; b++) { Pt x = loc(f, a, b); if (!isin(x)) return fail("corner block not in R"); if (Ob.count(x)) bl[a][b] = 1; }
    for (int i = 0; i < m; i++) bl[bp(i).first][bp(i).second] = 1;
    for (auto& e : lk) {
      if (bl[e.first.first][e.first.second] == 2 || bl[e.second.first][e.second.second] == 2) return fail("corner: end used twice");
      if (Ob.count(loc(f, e.first.first, e.first.second)) || Ob.count(loc(f, e.second.first, e.second.second))) return fail("corner: end is an obstacle");
      map<Pt, double> d;
      map<Pt, Pt> pr;
      priority_queue<pair<double, Pt>, vector<pair<double, Pt>>, greater<pair<double, Pt>>> q;
      d[e.first] = 0; q.push({0, e.first});
      while (!q.empty()) {
        auto [dd, a] = q.top(); q.pop();
        if (dd > d[a]) continue;
        if (a == e.second) break;
        for (int k = 0; k < 4; k++) {
          Pt b = a + Pt(DX[k], DY[k]);
          if (b.first < 0 || b.second < 0 || b.first > 5 || b.second > 5 || (bl[b.first][b.second] && b != e.second)) continue;
          double w = dd + 1 + 10 * min(b.first, b.second);
          if (!d.count(b) || w < d[b]) { d[b] = w; pr[b] = a; q.push({w, b}); }
        }
      }
      if (!d.count(e.second)) return fail("corner: no path");
      Pt b = e.second;
      bl[b.first][b.second] = 2;
      while (b != e.first) { Pt a = pr[b]; link(loc(f, a.first, a.second), loc(f, b.first, b.second)); b = a; bl[b.first][b.second] = 2; }
    }
  }
  return true;
}
// other[i]: port at the other end of the piece of the port i; -1 first site, -2 last site
bool matching(int n, const vector<int>& other, vector<int>& M, vector<int>& state) {
  int k = n / 2;
  M.assign(n, 0);
  for (int i = 0; i < k; i++) { M[2 * i] = 2 * i + 1; M[2 * i + 1] = 2 * i; }
  auto comp = [&](int a) {  // component of a in the graph with the edges M and other (union by search)
    set<int> C{a};
    vector<int> q{a};
    while (!q.empty()) { int v = q.back(); q.pop_back(); for (int w : {M[v], other[v]}) if (w >= 0 && C.insert(w).second) q.push_back(w); }
    return C;
  };
  vector<char> merger(k + 1, 0);
  for (int j = 1; j <= k - 1; j++) {
    int p = 2 * j - 1, q = 2 * j, r = 2 * j + 1;
    if (comp(p).count(q)) continue;
    int x = M[p];
    if (M[q] != r) return fail("pair missing");
    M[p] = q; M[q] = p; M[x] = r; M[r] = x; merger[j] = 1;
  }
  if ((int)comp(0).size() != n) return fail("not one component");
  state.assign(n, N0);
  for (int j = 1; j <= k;) {
    if (j < k && merger[j]) {
      int u = j, v = j;
      while (v + 1 < k && merger[v + 1]) v++;
      for (int i = 2 * u - 1; i <= 2 * v + 1; i++) state[i - 1] = i % 2 ? N1 : S1;
      if (M[2 * u - 2] != 2 * v + 1) return fail("outer pair");
      j = v + 2;
    } else { state[2 * j - 2] = S0; j++; }
  }
  return true;
}
bool follow(const map<Pt, vector<Pt>>& adj, Pt a, Path& out) {
  out = {a};
  Pt prev(-99, -99);
  while (true) {
    auto it = adj.find(out.back());
    if (it == adj.end()) return false;
    Pt nx;
    int c = 0;
    for (auto& b : it->second) if (b != prev) { nx = b; c++; }
    if (it->second.size() > 2) return false;
    if (c == 0) return true;
    if (c > 1) return false;
    prev = out.back();
    out.push_back(nx);
  }
}
struct Info { int S = 0, kept = 0, mergers = 0, convex = 0, reflex = 0; };
// lane: the two rows from the ring to depth 6 in the middle of a side; f = step from ring index tf to tf+1
bool relink(const Path& s, bool mode2, const Ring& r, int tf, const Path& rin, Path& res, set<Pt>& allowed, Info& info) {
  int n = s.size(), L = r.g.size();
  map<Pt, Frame> fr;
  for (int t = 0; t < L; t++) if (r.type[t] == 1) { fr[r.g[t]] = Frame{r.g[t], r.g[(t + 1) % L] - r.g[t], r.g[(t + L - 1) % L] - r.g[t]}; info.convex++; }
  else if (r.type[t] == 2) info.reflex++;
  set<Pt> Ob;
  vector<Pt> P;
  vector<Path> pieces;
  int pos = 0;
  bool started = !mode2;
  auto kept = [&](int i, int j) {
    if (j - i > 3) return false;
    for (auto& kv : fr) {
      const Frame& f = kv.second;
      set<Pt> X{loc(f, 0, 0), loc(f, 0, 1), loc(f, 1, 0), loc(f, 1, 1)}, Y{loc(f, 0, 0), loc(f, 0, 1), loc(f, 0, 2)}, Z{loc(f, 0, 0), loc(f, 1, 0), loc(f, 2, 0)};
      bool x = true, y = true, z = true;
      for (int t = i; t <= j; t++) { x &= X.count(s[t]) > 0; y &= Y.count(s[t]) > 0; z &= Z.count(s[t]) > 0; }
      if (x || y || z) return true;
    }
    return false;
  };
  int lastport = -1;
  for (int i = 0; i < n;) {
    if (!isin(s[i])) { i++; continue; }
    int j = i;
    while (j + 1 < n && isin(s[j + 1])) j++;
    if (i == 0 || j == n - 1) {  // half strand
      if (!mode2) return fail("path ends in R");
      if (i == 0) {
        int b = j;
        if (fr.count(s[b])) { Ob.insert(s[b]); b--; }
        P.push_back(s[b]); pos = b; started = true;
      } else {
        int a = i;
        if (fr.count(s[a])) { Ob.insert(s[a]); a++; }
        P.push_back(s[a]);
        pieces.push_back(Path(s.begin() + pos, s.begin() + a + 1));
        lastport = 1;
      }
    } else if (kept(i, j)) { info.kept++; for (int t = i; t <= j; t++) Ob.insert(s[t]); }
    else {
      int a = i, b = j;
      if (fr.count(s[a])) { Ob.insert(s[a]); a++; }
      if (fr.count(s[b])) { Ob.insert(s[b]); b--; }
      if (a >= b) return fail("effective ends coincide");
      info.S++;
      P.push_back(s[a]); P.push_back(s[b]);
      pieces.push_back(Path(s.begin() + pos, s.begin() + a + 1));
      pos = b;
    }
    i = j + 1;
  }
  if (!mode2) { if (!info.S) return fail("NOSTRAND"); pieces.push_back(Path(s.begin() + pos, s.end())); }
  else if (lastport != 1) return fail("NOSTRAND");
  set<Pt> PS(P.begin(), P.end());
  if (PS.size() != P.size()) return fail("(E1) equal ends");
  for (auto& x : P) { auto it = r.pos.find(x); if (it == r.pos.end() || r.type[it->second] || Ob.count(x)) return fail("(E1)"); }
  for (auto& kv : fr) {
    const Frame& f = kv.second;
    Pt p = loc(f, 0, 1), a = loc(f, 0, 2), q = loc(f, 1, 0), b = loc(f, 2, 0), d = loc(f, 1, 1);
    if (PS.count(p) && PS.count(a) && PS.count(q) && PS.count(b)) return fail("(E3)");
    if ((Ob.count(a) && !Ob.count(p)) || (Ob.count(b) && !Ob.count(q)) || (Ob.count(d) && !(Ob.count(p) && Ob.count(q)))) return fail("(E2)");
  }
  // cyclic order, f on the arc from port 0 to port 1
  vector<int> pr;
  for (auto& x : P) pr.push_back((r.pos.at(x) - tf - 1 + 2 * L) % L);  // position after the step f
  sort(pr.begin(), pr.end());
  vector<int> ports;
  ports.push_back((pr.back() + tf + 1) % L);
  for (size_t i = 0; i + 1 < pr.size(); i++) ports.push_back((pr[i] + tf + 1) % L);
  int m = ports.size();
  map<int, int> idx;
  for (int i = 0; i < m; i++) idx[ports[i]] = i;
  vector<int> other(m), piece(m);
  auto num = [&](Pt x) { return idx.at(r.pos.at(x)); };
  for (size_t i = 0; i < pieces.size(); i++) {
    bool h = !mode2 && i == 0, l = !mode2 && i + 1 == pieces.size();
    if (h) { other[num(pieces[i].back())] = -1; piece[num(pieces[i].back())] = i; }
    else if (l) { other[num(pieces[i].front())] = -2; piece[num(pieces[i].front())] = i; }
    else { int a = num(pieces[i].front()), b = num(pieces[i].back()); other[a] = b; other[b] = a; piece[a] = piece[b] = i; }
  }
  vector<int> M, state;
  if (!matching(m, other, M, state)) return false;
  for (int x : state) info.mergers += x == S1;
  map<Pt, vector<Pt>> adj;
  if (!realise(r, ports, state, Ob, adj)) return false;
  Pt u = r.g[tf], v = r.g[(tf + 1) % L], in = r.in[tf] - r.g[tf];
  if (state[0] == N1) { u = u + in; v = v + in; } else if (state[0] != S0) return fail("state of A_1");
  // walk around
  Path t;
  int start = 0, cur;
  if (!mode2) { for (int i = 0; i < m; i++) if (other[i] == -1) start = i; t = pieces[0]; }
  else t = {r.g[ports[0]]};
  cur = start;
  int steps = 0;
  while (true) {
    Path l;
    if (++steps > m) return fail("walk too long");
    if (!follow(adj, r.g[ports[cur]], l)) return fail("link is not a path");
    if (l.back() != r.g[ports[M[cur]]]) return fail("link has the wrong end");
    t.insert(t.end(), l.begin() + 1, l.end());
    int nx = M[cur];
    Path pc = pieces[piece[nx]];
    if (pc.front() != r.g[ports[nx]]) reverse(pc.begin(), pc.end());
    t.insert(t.end(), pc.begin() + 1, pc.end());
    if (!mode2 && other[nx] == -2) break;
    if (other[nx] < 0) return fail("wrong end of the walk");
    cur = other[nx];
    if (mode2 && cur == start) { t.pop_back(); break; }
  }
  size_t N = t.size(), i = 0;
  for (; i + 1 < N + (mode2 ? 1 : 0); i++) { Pt a = t[i], b = t[(i + 1) % N]; if ((a == u && b == v) || (a == v && b == u)) break; }
  if (i + 1 >= N + (mode2 ? 1 : 0)) return fail("access step not on the path");
  Path la, lb;  // rows from u, v up to depth 6
  for (Pt a = u + in; ; a = a + in) { la.push_back(a); if (depth(a) == 6) break; if (depth(a) > 6) return fail("row"); }
  for (Pt a = v + in; ; a = a + in) { lb.push_back(a); if (depth(a) == 6) break; if (depth(a) > 6) return fail("row"); }
  if (!mode2) {
    Path x(la.begin(), la.end() - 1);
    x.insert(x.end(), rin.begin(), rin.end());
    for (int k = (int)lb.size() - 2; k >= 0; k--) x.push_back(lb[k]);
    if (t[i] == v) reverse(x.begin(), x.end());
    res.assign(t.begin(), t.begin() + i + 1);
    res.insert(res.end(), x.begin(), x.end());
    res.insert(res.end(), t.begin() + i + 1, t.end());
  } else {
    rotate(t.begin(), t.begin() + (i + 1) % N, t.end());  // now t runs from one end of the removed step to the other
    if (t[0] == v) reverse(t.begin(), t.end());
    if (t[0] != u || t.back() != v) return fail("cycle opened at a wrong place");
    res.assign(la.rbegin(), la.rend());
    res.insert(res.end(), t.begin(), t.end());
    res.insert(res.end(), lb.begin(), lb.end());
  }
  return true;
}
typedef pair<Pt, Pt> Step;
Step st(Pt a, Pt b) { return a < b ? Step(a, b) : Step(b, a); }
bool check(const Path& s, const Path& t, bool mode2, const Path& r, Pt e1, Pt e2) {
  set<Pt> A1(s.begin(), s.end()), B1(t.begin(), t.end());
  if (B1.size() != t.size()) return fail("not self-avoiding");
  for (size_t i = 1; i < t.size(); i++) if (abs(t[i].first - t[i - 1].first) + abs(t[i].second - t[i - 1].second) != 1) return fail("not a path");
  set<Step> Ss, St;
  for (size_t i = 1; i < s.size(); i++) Ss.insert(st(s[i], s[i - 1]));
  for (size_t i = 1; i < t.size(); i++) St.insert(st(t[i], t[i - 1]));
  for (auto& x : A1) if (!isin(x) && !B1.count(x)) return fail("lost site outside R");
  for (auto& x : B1) if (!isin(x) && !A1.count(x)) return fail("new site outside R");
  for (auto& e : Ss) if (!(isin(e.first) && isin(e.second)) && !St.count(e)) return fail("lost step");
  for (auto& e : St) if (!(isin(e.first) && isin(e.second)) && !Ss.count(e)) return fail("new step");
  set<Pt> RS(r.begin(), r.end());
  if (!mode2) {
    if (t[0] != s[0] || t.back() != s.back()) return fail("ends");
    for (auto& x : B1) if (isin(x) && depth(x) >= 6 && !RS.count(x)) return fail("deep site that is not in r");
    for (auto& x : r) if (!B1.count(x)) return fail("r is not contained");
    for (size_t i = 1; i < r.size(); i++) if (!St.count(st(r[i], r[i - 1]))) return fail("step of r");
  } else {
    if (!((t[0] == e1 && t.back() == e2) || (t[0] == e2 && t.back() == e1))) return fail("ends e1, e2");
    for (auto& x : B1) if (isin(x) && depth(x) >= 6 && x != e1 && x != e2) return fail("deep site");
  }
  return true;
}
// abstract port patterns on the ring of a random domain: random ports, random obstacles at the convex corners, random connections
bool pattern(const Ring& r, bool mode2, long& ports_total) {
  int L = r.g.size();
  double dens = (rnd(100) + 1) / 100.0;
  set<int> P;
  set<Pt> Ob;
  for (int t = 0; t < L; t++) if (r.type[t] == 0 && rnd(1000) < 1000 * dens) P.insert(t);
  for (int t = 0; t < L; t++) if (r.type[t] == 1) {
    int p = (t + L - 1) % L, a = (t + L - 2) % L, q = (t + 1) % L, b = (t + 2) % L;
    if (P.count(a) && P.count(p) && P.count(q) && P.count(b)) { int z[4] = {a, p, q, b}; P.erase(z[rnd(4)]); }
    bool op = !P.count(p) && rnd(2), oq = !P.count(q) && rnd(2);
    if (rnd(2)) Ob.insert(r.g[t]);
    if (op) Ob.insert(r.g[p]);
    if (oq) Ob.insert(r.g[q]);
    if (op && !P.count(a) && rnd(2)) Ob.insert(r.g[a]);
    if (oq && !P.count(b) && rnd(2)) Ob.insert(r.g[b]);
    if (op && oq && rnd(2)) Ob.insert(r.g[p] + (r.g[q] - r.g[t]));
  }
  if (P.size() % 2) { auto i = P.begin(); advance(i, rnd(P.size())); P.erase(i); }
  if (P.empty()) return true;
  int tf;
  while (true) { tf = rnd(L); bool g = true; for (int e = -8; e <= 9; e++) g &= r.type[(tf + e + L) % L] == 0; if (g) break; }
  vector<int> pr, ports;
  for (int t : P) pr.push_back((t - tf - 1 + 2 * L) % L);
  sort(pr.begin(), pr.end());
  ports.push_back((pr.back() + tf + 1) % L);
  for (size_t i = 0; i + 1 < pr.size(); i++) ports.push_back((pr[i] + tf + 1) % L);
  int n = ports.size();
  ports_total += n;
  vector<int> perm(n), other(n);
  for (int i = 0; i < n; i++) perm[i] = i;
  if (rnd(3)) shuffle(perm.begin(), perm.end(), rng); else rotate(perm.begin(), perm.begin() + rnd(2), perm.end());
  if (mode2) for (int i = 0; i < n; i += 2) { other[perm[i]] = perm[i + 1]; other[perm[i + 1]] = perm[i]; }
  else { other[perm[0]] = -1; other[perm[n - 1]] = -2; for (int i = 1; i + 1 < n; i += 2) { other[perm[i]] = perm[i + 1]; other[perm[i + 1]] = perm[i]; } }
  vector<int> M, state;
  map<Pt, vector<Pt>> adj;
  if (!matching(n, other, M, state) || !realise(r, ports, state, Ob, adj)) return false;
  set<Pt> used, PS;
  for (int t : ports) PS.insert(r.g[t]);
  for (int i = 0; i < n; i++) {
    if (M[i] < i) continue;
    Path l;
    if (!follow(adj, r.g[ports[i]], l) || l.back() != r.g[ports[M[i]]]) return fail("link");
    for (size_t j = 0; j < l.size(); j++) {
      if (!isin(l[j]) || depth(l[j]) > 5 || Ob.count(l[j]) || !used.insert(l[j]).second) return fail("link site");
      if (PS.count(l[j]) && j && j + 1 < l.size()) return fail("link through a port");
      if (j && abs(l[j].first - l[j - 1].first) + abs(l[j].second - l[j - 1].second) != 1) return fail("link step");
    }
  }
  if (adj.size() != used.size()) return fail("a link that belongs to no pair");
  Pt u = r.g[tf], v = r.g[(tf + 1) % L], in = r.in[tf] - r.g[tf];
  if (state[0] == N1) { u = u + in; v = v + in; } else if (state[0] != S0) return fail("state of A_1");
  bool f = false;
  for (auto& x : adj[u]) f |= x == v;
  if (!f) return fail("access step");
  if (state[0] == S0 && (used.count(u + in) || used.count(v + in))) return fail("access blocked");
  return true;
}
int main(int argc, char** argv) {
  long seed = argc > 1 ? atol(argv[1]) : 1, cases = argc > 2 ? atol(argv[2]) : 50;
  int B = argc > 3 ? atoi(argv[3]) : 20;
  int npat = argc > 4 ? atoi(argv[4]) : 0;  // port patterns for each domain; a negative number: patterns only
  bool nopath = npat < 0;
  npat = abs(npat);
  long pok = 0, ptot = 0;
  rng.seed(seed);
  long ok[2] = {0, 0}, bad = 0, skipped = 0, mxS = 0, mer = 0, kp = 0, cv = 0, rf = 0;
  for (long it = 0; it < cases; it++) {
    // random union of blocks in a 5 x 5 array without holes and without checkerboard vertices
    const int G = 5;
    int want = 1 + rnd(9);
    vector<vector<int>> b(G + 2, vector<int>(G + 2, 0));
    int cx = 1 + rnd(G), cy = 1 + rnd(G);
    b[cx][cy] = 1;
    vector<Pt> cells{{cx, cy}};
    while ((int)cells.size() < want) {
      Pt c = cells[rnd(cells.size())];
      int k = rnd(4);
      Pt d = c + Pt(DX[k], DY[k]);
      if (d.first < 1 || d.second < 1 || d.first > G || d.second > G || b[d.first][d.second]) continue;
      b[d.first][d.second] = 1; cells.push_back(d);
    }
    // fill holes: complement of the infinite component of the complement
    vector<vector<int>> o(G + 2, vector<int>(G + 2, 0));
    vector<Pt> q{{0, 0}};
    o[0][0] = 1;
    while (!q.empty()) { Pt c = q.back(); q.pop_back(); for (int k = 0; k < 4; k++) { Pt d = c + Pt(DX[k], DY[k]); if (d.first < 0 || d.second < 0 || d.first > G + 1 || d.second > G + 1 || o[d.first][d.second] || b[d.first][d.second]) continue; o[d.first][d.second] = 1; q.push_back(d); } }
    int lo = 9, hi = -1, lo2 = 9, hi2 = -1;
    for (int i = 0; i < G + 2; i++) for (int j = 0; j < G + 2; j++) if (!o[i][j]) { lo = min(lo, i); hi = max(hi, i); lo2 = min(lo2, j); hi2 = max(hi2, j); }
    int mg = 12 + rnd(6);
    A = B * max(hi - lo + 1, hi2 - lo2 + 1) + 2 * mg;
    for (int mode = 0; mode < 2; mode++) {
      inR.assign(A * A, 0); depth_.assign(A * A, -1);
      for (int x = 0; x < A; x++) for (int y = 0; y < A; y++) {
        int i = x - mg < 0 ? -1 : (x - mg) / B + lo, j = y - mg < 0 ? -1 : (y - mg) / B + lo2;
        int in = i >= 0 && j >= 0 && i < G + 2 && j < G + 2 && !o[i][j];
        inR[x * A + y] = mode ? !in : in;
      }
      for (int x = 0; x < A; x++) for (int y = 0; y < A; y++) if (inR[x * A + y]) {
        int d = 1;
        for (;; d++) {
          bool hit = false;
          for (int e = -d; e <= d && !hit; e++) for (Pt z : {Pt(x + e, y - d), Pt(x + e, y + d), Pt(x - d, y + e), Pt(x + d, y + e)}) { bool r0 = box(z) ? R(z) : mode; if (!r0) { hit = true; break; } }
          if (hit || d > 12) break;
        }
        depth_[x * A + y] = d - 1;
      }
      Ring r;
      err = "";
      if (!make_ring(r, mode)) { bad++; printf("RING: %s\n", err.c_str()); continue; }
      int L = r.g.size();
      for (int e = 0; e < npat; e++) { err = ""; if (pattern(r, mode, ptot)) pok++; else { bad++; if (bad < 25) printf("PATTERN FAIL mode %d: %s\n", mode + 1, err.c_str()); } }
      if (nopath) continue;
      // random dense self-avoiding path in the box (backbite moves at both ends)
      // small boxes: grown from one site; large boxes: started from a path that fills the box row by row
      Path s;
      long mv = (long)A * A * (6 + rnd(30));
      if (A < 110 || rnd(2)) s.push_back({rnd(A), rnd(A)});
      else for (int x = 0; x < A; x++) for (int y = 0; y < A; y++) s.push_back({x, x % 2 ? A - 1 - y : y});
      mv = min(mv, (long)(6e9 / ((double)A * A)));
      vector<int> at(A * A, -1);
      for (size_t i = 0; i < s.size(); i++) at[s[i].first * A + s[i].second] = i;
      for (long e = 0; e < mv; e++) {
        if (rnd(997) == 0) { reverse(s.begin(), s.end()); for (size_t i = 0; i < s.size(); i++) at[s[i].first * A + s[i].second] = i; }
        int k = rnd(4);
        Pt c = s.back() + Pt(DX[k], DY[k]);
        if (!box(c)) continue;
        int& w = at[c.first * A + c.second];
        if (w < 0) { w = s.size(); s.push_back(c); }
        else { int j = w; reverse(s.begin() + j + 1, s.end()); for (size_t i = j + 1; i < s.size(); i++) at[s[i].first * A + s[i].second] = i; }
      }
      for (int sub = 0; sub < 4; sub++) {
        int n = s.size(), i = 0, j = n - 1;
        if (sub) { i = rnd(n); j = rnd(n); if (i > j) swap(i, j); }
        auto good = [&](Pt x) { return mode ? (isin(x) && depth(x) >= 7) : !isin(x); };
        while (i < j && !good(s[i])) i++;
        while (j > i && !good(s[j])) j--;
        if (i >= j) { skipped++; continue; }
        Path u(s.begin() + i, s.begin() + j + 1);
        // f: a step in the middle of a side
        int tf;
        while (true) {
          tf = rnd(L);
          bool g = true;
          for (int e = -8; e <= 9; e++) g &= r.type[(tf + e + L) % L] == 0;
          if (g) break;
        }
        Pt in = r.in[tf] - r.g[tf], e1 = r.g[tf] + times(6, in), e2 = r.g[(tf + 1) % L] + times(6, in);
        if (depth(e1) != 6 || depth(e2) != 6) { bad++; printf("e1, e2 have the wrong depth\n"); continue; }
        Path rr;
        if (!mode) {  // loop-erased random walk in D_R from e1 to e2
          map<Pt, int> w{{e1, 0}};
          rr = {e1};
          int far = rnd(60);
          while (true) {
            int k = rnd(4);
            Pt c = rr.back() + Pt(DX[k], DY[k]);
            if (!isin(c) || depth(c) < 6) continue;
            if (c == e2) { if (far > 0 && rr.size() < 8) { far--; continue; } rr.push_back(c); break; }
            if (w.count(c)) { while (rr.back() != c) { w.erase(rr.back()); rr.pop_back(); } }
            else { w[c] = rr.size(); rr.push_back(c); }
          }
        }
        Path t;
        set<Pt> dummy;
        Info inf;
        err = "";
        bool g = relink(u, mode, r, tf, rr, t, dummy, inf) && check(u, t, mode, rr, e1, e2);
        if (err == "NOSTRAND") { skipped++; continue; }
        if (g) ok[mode]++; else { bad++; if (bad < 25) printf("FAIL mode %d: %s (box %d, %zu sites, %d strands)\n", mode + 1, err.c_str(), A, u.size(), inf.S); }
        mxS = max(mxS, (long)inf.S); mer += inf.mergers; kp += inf.kept; cv += inf.convex; rf += inf.reflex;
      }
    }
  }
  printf("blocks of side %d: (i) %ld correct, (ii) %ld correct, %ld failures, %ld skipped (no strand to re-link); at most %ld strands not kept; mergers %ld, kept strands %ld, convex corners %ld, reflex corners %ld\n",
         B, ok[0], ok[1], bad, skipped, mxS, mer, kp, cv, rf);
  if (npat) printf("port patterns: %ld correct, %.1f ports on average\n", pok, (double)ptot / max(1L, pok));
  return bad != 0;
}
