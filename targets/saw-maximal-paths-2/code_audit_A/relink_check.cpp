// Curated by Paata Ivanisvili
// Hostile audit A of saw-maximal-paths-2: independent implementation of the construction in the proof of Lemma 5.1.
// Part 1: random dense self-avoiding paths (backbite moves with fixed first site) that visit D; the new path is built as in
//         Sections 5.2-5.6 and checked against the statement of the lemma only.
// Part 2: abstract port patterns: random sets P (even, no corner, not all of a,p,q,b at a corner), random obstacles Ob with the
//         closure rules of (E2), random pairings of the ports outside Q (planar or not); it is checked that the matching M gives
//         a single path and that all its pairs are joined by disjoint paths near the boundary.
// usage: relink_check seed paths patterns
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
int K, m;
bool inQ(Pt a) { return a.first >= 0 && a.second >= 0 && a.first < K && a.second < K; }
bool inD(Pt a) { return a.first >= 6 && a.second >= 6 && a.first <= K - 7 && a.second <= K - 7; }
int dist(Pt a, Pt b) { return abs(a.first - b.first) + abs(a.second - b.second); }
int ringpos(Pt a) {  // left side downwards, bottom to the right, right side upwards, top to the left
  int x = a.first, y = a.second;
  if (x == 0) return K - 1 - y;
  if (y == 0) return K - 1 + x;
  if (x == K - 1) return 2 * (K - 1) + y;
  if (y == K - 1) return 3 * (K - 1) + (K - 1 - x);
  return -1;
}
Pt ringsite(int t) {
  int L = 4 * (K - 1);
  t = ((t % L) + L) % L;
  if (t <= K - 1) return {0, K - 1 - t};
  if (t <= 2 * (K - 1)) return {t - (K - 1), 0};
  if (t <= 3 * (K - 1)) return {K - 1, t - 2 * (K - 1)};
  return {K - 1 - (t - 3 * (K - 1)), K - 1};
}
bool isCorner(Pt a) { return (a.first == 0 || a.first == K - 1) && (a.second == 0 || a.second == K - 1); }
// corner frames: local coordinates (u,v): the ring goes (0,5),...,(0,0),...,(5,0)
Pt fr(int c, int u, int v) {
  switch (c) {
    case 0: return {u, v};
    case 1: return {K - 1 - v, u};
    case 2: return {K - 1 - u, K - 1 - v};
    default: return {v, K - 1 - u};
  }
}
string err;
bool fail(const string& s) { err = s; return false; }

// joins the pairs of the matching by disjoint paths; state[i] is the state of the arc from port i to port i+1 (cyclically)
enum { S0, N0, S1, N1 };
bool letterS(int s) { return s == S0 || s == S1; }
bool digit1(int s) { return s == S1 || s == N1; }
bool realise(const vector<Pt>& ports, const vector<int>& state, const set<Pt>& Ob, map<Pt, vector<Pt>>& adj) {
  int L = 4 * (K - 1), n = ports.size();
  adj.clear();
  auto link = [&](Pt a, Pt b) { adj[a].push_back(b); adj[b].push_back(a); };
  map<Pt, int> pi;
  for (int i = 0; i < n; i++) pi[ports[i]] = i;
  vector<int> st(L);  // st[t] = state of the ring step from t to t+1
  for (int i = 0; i < n; i++) {
    int s = ringpos(ports[i]), e = ringpos(ports[(i + 1) % n]);
    for (int t = s; t != e; t = (t + 1) % L) st[t] = state[i];
  }
  auto inner = [&](int side, int i) -> Pt {  // site of the second ring next to the ring site (side, i), 1<=i<=K-2
    switch (side) {
      case 0: return {1, K - 1 - i};
      case 1: return {i, 1};
      case 2: return {K - 2, i};
      default: return {K - 1 - i, K - 2};
    }
  };
  for (int side = 0; side < 4; side++)
    for (int i = 5; i <= K - 6; i++) {
      int t = side * (K - 1) + i;
      if (i <= K - 7) {  // step from i to i+1, both between 5 and K-6
        if (letterS(st[t])) link(ringsite(t), ringsite(t + 1));
        if (digit1(st[t])) link(inner(side, i), inner(side, i + 1));
      }
      if (i >= 6 && i <= K - 7) {
        Pt x = ringsite(t);
        if (pi.count(x)) {
          int before = st[(t + L - 1) % L], after = st[t];
          if ((before == N0 && after == N1) || (before == N1 && after == N0)) link(x, inner(side, i));
        }
      }
    }
  for (int c = 0; c < 4; c++) {
    // boundary positions of the block in the frame of the corner c
    vector<pair<int, int>> bd;
    for (int v = 5; v >= 0; v--) bd.push_back({0, v});
    for (int u = 1; u <= 5; u++) bd.push_back({u, 0});
    vector<int> pidx;
    for (int j = 0; j < 11; j++) if (pi.count(fr(c, bd[j].first, bd[j].second))) pidx.push_back(j);
    int t0 = ringpos(fr(c, 0, 5));
    vector<int> s;  // states of the arcs in the block
    s.push_back(st[(t0 + L - 1) % L]);
    for (int j : pidx) s.push_back(st[(t0 + j) % L]);
    vector<pair<Pt, Pt>> lk;
    int r = pidx.size();
    auto bp = [&](int j) { return Pt(bd[pidx[j]].first, bd[pidx[j]].second); };
    for (int i = 0; i <= r; i++) if (letterS(s[i])) lk.push_back({i ? bp(i - 1) : Pt(0, 5), i < r ? bp(i) : Pt(5, 0)});
    for (int i = 0; i <= r;) {
      if (!digit1(s[i])) { i++; continue; }
      int j = i;
      while (j < r && digit1(s[j + 1])) j++;
      lk.push_back({i ? bp(i - 1) : Pt(1, 5), j < r ? bp(j) : Pt(5, 1)});
      i = j + 1;
    }
    int bl[6][6] = {};
    for (int u = 0; u < 6; u++) for (int v = 0; v < 6; v++) {
      Pt g = fr(c, u, v);
      if (Ob.count(g) || pi.count(g)) bl[u][v] = 1;
    }
    for (auto& e : lk) {
      vector<vector<double>> d(6, vector<double>(6, 1e18));
      map<Pt, Pt> pr;
      priority_queue<pair<double, Pt>, vector<pair<double, Pt>>, greater<pair<double, Pt>>> q;
      if (bl[e.first.first][e.first.second] == 2 || bl[e.second.first][e.second.second] == 2) return fail("corner: end used");
      if (Ob.count(fr(c, e.first.first, e.first.second)) || Ob.count(fr(c, e.second.first, e.second.second))) return fail("corner: end is an obstacle");
      d[e.first.first][e.first.second] = 0; q.push({0, e.first});
      while (!q.empty()) {
        auto [dd, a] = q.top(); q.pop();
        if (dd > d[a.first][a.second]) continue;
        if (a == e.second) break;
        const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
        for (int k = 0; k < 4; k++) {
          Pt b(a.first + dx[k], a.second + dy[k]);
          if (b.first < 0 || b.second < 0 || b.first > 5 || b.second > 5) continue;
          if (bl[b.first][b.second] && b != e.second) continue;
          double w = dd + 1 + 10 * min(b.first, b.second);
          if (w < d[b.first][b.second]) { d[b.first][b.second] = w; pr[b] = a; q.push({w, b}); }
        }
      }
      if (d[e.second.first][e.second.second] > 1e17) return fail("corner: no path");
      Pt b = e.second;
      bl[b.first][b.second] = 2;
      while (b != e.first) {
        Pt a = pr[b];
        link(fr(c, a.first, a.second), fr(c, b.first, b.second));
        b = a;
        bl[b.first][b.second] = 2;
      }
    }
  }
  return true;
}
// matching of 5.3. other[i] = port at the other end of the piece of port i, or -1 (first site), -2 (last site)
bool matching(int n, const vector<int>& other, vector<int>& M, vector<int>& state) {
  int k = n / 2;
  M.assign(n, 0);
  for (int i = 0; i < k; i++) { M[2 * i] = 2 * i + 1; M[2 * i + 1] = 2 * i; }
  auto component = [&](int a) {
    set<int> C;
    for (int dir = 0; dir < 2; dir++) {
      int v = a;
      bool useM = dir == 0;
      C.insert(v);
      while (true) {
        int w = useM ? M[v] : other[v];
        if (w < 0 || C.count(w)) { if (w < 0) break; if (w == a) break; v = w; useM = !useM; if (C.count(useM ? M[v] : (other[v] < 0 ? v : other[v]))) break; continue; }
        C.insert(w); v = w; useM = !useM;
      }
    }
    return C;
  };
  vector<char> merger(k, 0);
  for (int j = 1; j <= k - 1; j++) {
    int p = 2 * j - 1, q = 2 * j, r = 2 * j + 1;  // p_{2j}, p_{2j+1}, p_{2j+2}, zero based
    if (component(p).count(q)) continue;
    int x = M[p];
    if (M[q] != r) return fail("M_{j-1} does not contain p_{2j+1}p_{2j+2}");
    M[p] = q; M[q] = p; M[x] = r; M[r] = x;
    merger[j] = 1;
  }
  if ((int)component(0).size() != n) return fail("G(M) is not a single path");
  // states from the groups of mergers
  state.assign(n, N0);
  for (int j = 1; j <= k;) {  // pair number j = (p_{2j-1}, p_{2j}); mergers j joins the pairs j and j+1
    if (j < k && merger[j]) {
      int u = j, v = j;
      while (v + 1 < k && merger[v + 1]) v++;
      for (int i = 2 * u - 1; i <= 2 * v + 1; i++) state[i - 1] = (i % 2 == 0) ? S1 : N1;
      if (M[2 * u - 2] != 2 * v + 1) return fail("outer pair");
      for (int i = u; i <= v; i++) if (M[2 * i - 1] != 2 * i) return fail("inner pair");
      j = v + 2;
    } else {
      state[2 * j - 2] = S0;
      if (M[2 * j - 2] != 2 * j - 1) return fail("simple pair");
      j++;
    }
  }
  return true;
}
bool follow(const map<Pt, vector<Pt>>& adj, Pt a, Path& out) {
  out = {a};
  Pt prev(-99, -99);
  while (true) {
    auto it = adj.find(out.back());
    if (it == adj.end()) return false;
    const auto& nb = it->second;
    if (nb.size() > 2) return false;
    Pt nx(-99, -99);
    int c = 0;
    for (auto& b : nb) if (b != prev) { nx = b; c++; }
    if (c == 0) return true;
    if (c > 1) return false;
    prev = out.back();
    out.push_back(nx);
  }
}
struct Info { int strands = 0, S = 0, kept = 0, corners = 0, mergers = 0; bool caseI = false, lastinside = false; };
bool relink(const Path& s, const vector<Pt>& r_in, bool& caseb, Path& res, Info& info) {
  // strands
  struct Str { int i, j; bool full; };
  vector<Str> strs;
  int n = s.size();
  for (int i = 0; i < n;) {
    if (!inQ(s[i])) { i++; continue; }
    int j = i;
    while (j + 1 < n && inQ(s[j + 1])) j++;
    strs.push_back({i, j, j + 1 < n});
    i = j + 1;
  }
  info.strands = strs.size();
  auto kept = [&](const Str& t) {
    if (!t.full) return false;
    for (int c = 0; c < 4; c++) {
      set<Pt> A{fr(c, 0, 0), fr(c, 0, 1), fr(c, 1, 0), fr(c, 1, 1)}, B{fr(c, 0, 0), fr(c, 0, 1), fr(c, 0, 2)}, C{fr(c, 0, 0), fr(c, 1, 0), fr(c, 2, 0)};
      bool a = true, b = true, d = true;
      for (int i = t.i; i <= t.j; i++) { a &= A.count(s[i]) > 0; b &= B.count(s[i]) > 0; d &= C.count(s[i]) > 0; }
      if (a || b || d) return true;
    }
    return false;
  };
  vector<Str> S;
  set<Pt> Ob;
  bool lastopen = !strs.empty() && !strs.back().full;
  info.lastinside = lastopen;
  for (auto& t : strs) {
    if (!t.full) continue;
    if (kept(t)) { info.kept++; for (int i = t.i; i <= t.j; i++) Ob.insert(s[i]); }
    else S.push_back(t);
  }
  info.S = S.size();
  if (S.empty()) {
    info.caseI = true;
    caseb = true;
    if (!lastopen) return fail("case I but the last strand is full");
    int i = strs.back().i;
    while (i < n && !inD(s[i])) i++;
    if (i == n) return fail("case I: D not visited");
    res.assign(s.begin(), s.begin() + i);
    // a path in D that starts at s[i]: random walk without intersections
    Pt a = s[i];
    set<Pt> used;
    while (true) {
      res.push_back(a); used.insert(a);
      vector<Pt> nb;
      const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
      for (int k = 0; k < 4; k++) { Pt b(a.first + dx[k], a.second + dy[k]); if (inD(b) && !used.count(b)) nb.push_back(b); }
      if (nb.empty() || rnd(200) == 0) break;
      a = nb[rnd(nb.size())];
    }
    return true;
  }
  caseb = false;
  int nhat = lastopen ? strs.back().i : n;
  // effective ends and pieces
  vector<Pt> P;
  vector<Path> pieces;
  int pos = 0;
  for (auto& t : S) {
    int a = t.i, b = t.j;
    if (isCorner(s[a])) { Ob.insert(s[a]); a++; info.corners++; }
    if (isCorner(s[b])) { Ob.insert(s[b]); b--; info.corners++; }
    if (a >= b) return fail("effective ends coincide");
    pieces.push_back(Path(s.begin() + pos, s.begin() + a + 1));
    P.push_back(s[a]); P.push_back(s[b]);
    pos = b;
  }
  pieces.push_back(Path(s.begin() + pos, s.begin() + nhat));
  // (E1)-(E3)
  set<Pt> PS(P.begin(), P.end());
  if (PS.size() != P.size()) return fail("(E1) equal effective ends");
  for (auto& x : P) if (ringpos(x) < 0 || isCorner(x) || Ob.count(x)) return fail("(E1)");
  for (int c = 0; c < 4; c++) {
    Pt cc = fr(c, 0, 0), p = fr(c, 0, 1), a = fr(c, 0, 2), q = fr(c, 1, 0), b = fr(c, 2, 0), d = fr(c, 1, 1);
    if (PS.count(a) && PS.count(p) && PS.count(q) && PS.count(b)) return fail("(E3)");
    if ((Ob.count(a) && !Ob.count(p)) || (Ob.count(b) && !Ob.count(q)) || (Ob.count(d) && !(Ob.count(p) && Ob.count(q)))) return fail("(E2)");
  }
  for (auto& x : Ob) {
    bool ok = false;
    for (int c = 0; c < 4; c++) for (Pt l : {Pt(0, 0), Pt(0, 1), Pt(0, 2), Pt(1, 0), Pt(2, 0), Pt(1, 1)}) ok |= fr(c, l.first, l.second) == x;
    if (!ok) return fail("(E2) site");
  }
  // cyclic order; the step {(0,m),(0,m+1)} lies on the arc from port 0 to port 1
  vector<Pt> ports(PS.begin(), PS.end());
  int L = 4 * (K - 1), t1 = ringpos({0, m + 1});
  sort(ports.begin(), ports.end(), [&](Pt a, Pt b) { return (t1 - ringpos(a) + L) % L < (t1 - ringpos(b) + L) % L; });
  // ports[0] = the last port at or before t1; the others must follow in increasing order after it
  vector<Pt> ord{ports[0]};
  for (int i = (int)ports.size() - 1; i >= 1; i--) ord.push_back(ports[i]);
  ports = ord;
  map<Pt, int> pi;
  for (size_t i = 0; i < ports.size(); i++) pi[ports[i]] = i;
  vector<int> other(ports.size()), piece(ports.size());
  for (size_t i = 0; i < pieces.size(); i++) {
    if (i == 0) { other[pi[pieces[i].back()]] = -1; piece[pi[pieces[i].back()]] = i; }
    else if (i + 1 == pieces.size()) { other[pi[pieces[i].front()]] = -2; piece[pi[pieces[i].front()]] = i; }
    else {
      int a = pi[pieces[i].front()], b = pi[pieces[i].back()];
      other[a] = b; other[b] = a; piece[a] = piece[b] = i;
    }
  }
  vector<int> M, state;
  if (!matching(ports.size(), other, M, state)) return false;
  for (int x : state) info.mergers += x == S1;
  map<Pt, vector<Pt>> adj;
  if (!realise(ports, state, Ob, adj)) return false;
  // assemble
  Path t = pieces[0];
  int cur = pi[pieces[0].back()];
  while (true) {
    Path l;
    if (!follow(adj, ports[cur], l)) return fail("link is not a path");
    if (l.back() != ports[M[cur]]) return fail("link has the wrong end");
    t.insert(t.end(), l.begin() + 1, l.end());
    int nx = M[cur];
    Path pc = pieces[piece[nx]];
    if (pc.front() != ports[nx]) reverse(pc.begin(), pc.end());
    t.insert(t.end(), pc.begin() + 1, pc.end());
    if (other[nx] == -2) break;
    if (other[nx] == -1) return fail("returned to the start");
    cur = other[nx];
  }
  // access
  Pt u(0, m), v(0, m + 1);
  if (state[0] == N1) { u.first = v.first = 1; } else if (state[0] != S0) return fail("state of A_1");
  size_t i = 0;
  for (; i + 1 < t.size(); i++) if ((t[i] == u && t[i + 1] == v) || (t[i] == v && t[i + 1] == u)) break;
  if (i + 1 >= t.size()) return fail("access step not on the path");
  Path ins;
  for (int x = u.first + 1; x <= 5; x++) ins.push_back({x, m});
  for (auto& x : r_in) ins.push_back(x);
  for (int x = 5; x > u.first; x--) ins.push_back({x, m + 1});
  if (t[i] == v) reverse(ins.begin(), ins.end());
  res.assign(t.begin(), t.begin() + i + 1);
  res.insert(res.end(), ins.begin(), ins.end());
  res.insert(res.end(), t.begin() + i + 1, t.end());
  return true;
}
bool check(const Path& s, const Path& t, const Path& r, bool caseb) {
  if (t.empty() || t[0] != s[0]) return fail("first site");
  set<Pt> A(s.begin(), s.end()), B(t.begin(), t.end());
  if (B.size() != t.size()) return fail("not self-avoiding");
  for (size_t i = 1; i < t.size(); i++) if (dist(t[i], t[i - 1]) != 1) return fail("not a path");
  set<Pt> oa, ob, da;
  int shell = 0;
  for (auto& x : A) if (!inQ(x)) oa.insert(x);
  for (auto& x : B) { if (!inQ(x)) ob.insert(x); if (inD(x)) da.insert(x); if (inQ(x) && !inD(x)) shell++; }
  if (oa != ob) return fail("sites outside Q");
  if (shell > 24 * K) return fail("too many sites in the shell");
  set<pair<Pt, Pt>> E;
  for (size_t i = 1; i < t.size(); i++) { E.insert({t[i], t[i - 1]}); E.insert({t[i - 1], t[i]}); }
  size_t outs = 0, outt = 0;
  for (size_t i = 1; i < s.size(); i++) if (!inQ(s[i]) && !inQ(s[i - 1])) { outs++; if (!E.count({s[i], s[i - 1]})) return fail("lost step"); }
  for (size_t i = 1; i < t.size(); i++) if (!inQ(t[i]) && !inQ(t[i - 1])) outt++;
  if (outs != outt) return fail("new step outside Q");
  if (!inQ(s.back()) && t.back() != s.back()) return fail("last site");
  if (!caseb) {
    if (da != set<Pt>(r.begin(), r.end())) return fail("intersection with D");
    size_t i = 0;
    while (i < t.size() && !inD(t[i])) i++;
    Path x(t.begin() + i, t.begin() + i + r.size());
    Path y = r;
    if (x != y) { reverse(y.begin(), y.end()); if (x != y) return fail("r is not inserted as one block"); }
  } else {
    size_t i = 0;
    while (i < t.size() && !inD(t[i])) i++;
    for (; i < t.size(); i++) if (!inD(t[i])) return fail("case (b): leaves D");
  }
  return true;
}
Path random_r() {  // loop-erased random walk in D from e_1 to e_2
  Pt a(6, m), b(6, m + 1);
  Path p{a};
  map<Pt, int> at{{a, 0}};
  // go away first, so that r is not only the step e_1 e_2
  int far = rnd(3 * K);
  while (true) {
    const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
    int k = rnd(4);
    Pt c(p.back().first + dx[k], p.back().second + dy[k]);
    if (!inD(c)) continue;
    if (c == b) { if (far > 0 && (int)p.size() < 8) { far--; continue; } p.push_back(c); return p; }
    if (at.count(c)) { while (p.back() != c) { at.erase(p.back()); p.pop_back(); } }
    else { at[c] = p.size(); p.push_back(c); }
  }
}
int main(int argc, char** argv) {
  long seed = argc > 1 ? atol(argv[1]) : 1, npaths = argc > 2 ? atol(argv[2]) : 200, npat = argc > 3 ? atol(argv[3]) : 20000;
  rng.seed(seed);
  long ok = 0, bad = 0, ci = 0, li = 0, maxstr = 0, tot = 0, km = 0, kc = 0, kk = 0;
  for (long it = 0; it < npaths; it++) {
    K = 20 + rnd(12); m = K / 2;
    int W = 1 + rnd(6);
    int A = K + 2 * W;
    // start site: any site outside Q in the frame; start with a short path and grow by backbite moves
    Pt o;
    do { o = Pt(rnd(A) - W, rnd(A) - W); } while (inQ(o));
    Path s{o};
    map<Pt, int> at{{o, 0}};
    long moves = (long)A * A * (5 + rnd(40));
    for (long mv = 0; mv < moves; mv++) {
      const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
      int k = rnd(4);
      Pt c(s.back().first + dx[k], s.back().second + dy[k]);
      if (c.first < -W || c.second < -W || c.first >= K + W || c.second >= K + W) continue;
      auto f = at.find(c);
      if (f == at.end()) { at[c] = s.size(); s.push_back(c); }
      else {
        int j = f->second;
        reverse(s.begin() + j + 1, s.end());
        for (size_t i = j + 1; i < s.size(); i++) at[s[i]] = i;
      }
    }
    for (int sub = 0; sub < 6; sub++) {
      // cut the path at a random place in order to vary the position of the last site
      Path u = s;
      if (sub) u.resize(1 + rnd(s.size()));
      bool vis = false;
      for (auto& x : u) vis |= inD(x);
      if (!vis) continue;
      Path r = random_r(), t;
      bool cb = false;
      Info inf;
      tot++;
      err = "";
      bool g = relink(u, r, cb, t, inf) && check(u, t, r, cb);
      if (g) ok++; else { bad++; if (bad < 20) printf("FAIL: %s (K = %d, length %zu)\n", err.c_str(), K, u.size()); }
      ci += inf.caseI; li += inf.lastinside; maxstr = max(maxstr, (long)inf.strands); km += inf.mergers; kc += inf.corners; kk += inf.kept;
    }
  }
  printf("paths: %ld tested, %ld correct, %ld failures; case (b) %ld, last site in Q %ld, at most %ld strands, kept strands %ld, corner ends %ld, mergers %ld\n",
         tot, ok, bad, ci, li, maxstr, kk, kc, km);
  long pok = 0, pbad = 0, dense = 0;
  for (long it = 0; it < npat; it++) {
    K = 20 + rnd(6); m = K / 2;
    int L = 4 * (K - 1);
    double dens = (rnd(100) + 1) / 100.0;
    set<Pt> P, Ob;
    for (int t = 0; t < L; t++) { Pt x = ringsite(t); if (!isCorner(x) && rnd(1000) < 1000 * dens) P.insert(x); }
    for (int c = 0; c < 4; c++) {
      Pt cc = fr(c, 0, 0), p = fr(c, 0, 1), a = fr(c, 0, 2), q = fr(c, 1, 0), b = fr(c, 2, 0), d = fr(c, 1, 1);
      if (P.count(a) && P.count(p) && P.count(q) && P.count(b)) { Pt z[4] = {a, p, q, b}; P.erase(z[rnd(4)]); }
      if (rnd(2)) Ob.insert(cc);
      bool op = !P.count(p) && rnd(2), oq = !P.count(q) && rnd(2);
      if (op) Ob.insert(p);
      if (oq) Ob.insert(q);
      if (op && !P.count(a) && rnd(2)) Ob.insert(a);
      if (oq && !P.count(b) && rnd(2)) Ob.insert(b);
      if (op && oq && rnd(2)) Ob.insert(d);
    }
    if (P.size() % 2) { auto i = P.begin(); advance(i, rnd(P.size())); P.erase(i); }
    if (P.empty()) continue;
    vector<Pt> ports;
    int t1 = ringpos({0, m + 1});
    for (int k = 0; k < L; k++) { Pt x = ringsite(t1 - k); if (P.count(x)) { ports.push_back(x); break; } }
    for (int k = 1; k < L; k++) { Pt x = ringsite(ringpos(ports[0]) + k); if (P.count(x)) ports.push_back(x); }
    int n = ports.size();
    vector<int> perm(n), other(n);
    for (int i = 0; i < n; i++) perm[i] = i;
    if (rnd(3)) shuffle(perm.begin(), perm.end(), rng);  // otherwise neighbouring ports are joined outside
    else { int sh = rnd(2); rotate(perm.begin(), perm.begin() + sh, perm.end()); }
    other[perm[0]] = -1; other[perm[n - 1]] = -2;
    for (int i = 1; i + 1 < n; i += 2) { other[perm[i]] = perm[i + 1]; other[perm[i + 1]] = perm[i]; }
    vector<int> M, state;
    map<Pt, vector<Pt>> adj;
    err = "";
    bool g = matching(n, other, M, state) && realise(ports, state, Ob, adj);
    if (g) {
      set<Pt> used;
      for (int i = 0; i < n && g; i++) {
        if (M[i] < i) continue;
        Path l;
        if (!follow(adj, ports[i], l) || l.back() != ports[M[i]]) { g = fail("link"); break; }
        for (size_t j = 0; j < l.size(); j++) {
          if (!inQ(l[j]) || inD(l[j]) || Ob.count(l[j]) || used.count(l[j])) { g = fail("link site"); break; }
          if (P.count(l[j]) && j && j + 1 < l.size()) { g = fail("link through a port"); break; }
          if (j && dist(l[j], l[j - 1]) != 1) { g = fail("link step"); break; }
          used.insert(l[j]);
        }
      }
      if (g && adj.size() != used.size()) g = fail("a link that belongs to no pair");
      if (g && state[0] != S0 && state[0] != N1) g = fail("A_1");
      Pt a(state[0] == S0 ? 0 : 1, m), b(state[0] == S0 ? 0 : 1, m + 1);
      if (g) { bool f = false; for (auto& x : adj[a]) f |= x == b; if (!f) g = fail("access step"); }
      if (g && state[0] == S0 && (used.count({1, m}) || used.count({1, m + 1}))) g = fail("access blocked");
    }
    if (g) pok++; else { pbad++; if (pbad < 20) printf("PATTERN FAIL: %s\n", err.c_str()); }
    dense += n;
  }
  printf("port patterns: %ld correct, %ld failures, %.1f ports on average\n", pok, pbad, (double)dense / max(1L, pok + pbad));
  return bad || pbad;
}
