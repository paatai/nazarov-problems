// Curated by Paata Ivanisvili
// Independent enumeration for Claim 3 (n = 5, 7).  Input: 3-connected plane graphs with n+3 vertices (plantri -pc3 N -a), rotation systems.
// Marked triangular face = the three sides of the triangle; the other n vertices are the pieces (degree >= k).
// 1. flat pieces: a piece of degree d is flat at d-k of its vertices (faces without outer sides, at most one flat piece at a vertex);
// 2. labellings of the corners by 1..k (rotations, reflections), first piece fixed; exact test for angles 0 < a_j < 180;
// 3. unknown lengths x_e > 0 of ALL segments (dual edges) and sides s_j, L: every side of every piece is the sum of its segments, the three
//    sides of the triangle are equal.  This contains the order of the vertices on the walls.  Exact simplex (fractions of 128-bit integers).
// Usage: plantri -pc3 N -a | ./enum k
#include <bits/stdc++.h>
using namespace std;
typedef __int128 I;
typedef long long ll;
static I g_(I a, I b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { I t = a % b; a = b; b = t; } return a; }
struct Q { I n, d; Q(ll a = 0) : n(a), d(1) {} Q(I a, I b) { I g = g_(a, b); if (g == 0) g = 1; if (b < 0) g = -g; n = a / g; d = b / g; } };
static const I LIM = ((I)1) << 100;
static Q operator*(Q a, Q b) { I g = g_(a.n, b.d), h = g_(b.n, a.d); if (!g) g = 1; if (!h) h = 1; Q r; r.n = (a.n / g) * (b.n / h); r.d = (a.d / h) * (b.d / g); if (r.n > LIM || r.n < -LIM || r.d > LIM) { puts("OVERFLOW"); exit(1); } return r; }
static Q operator/(Q a, Q b) { Q c; if (b.n < 0) { c.n = -b.d; c.d = -b.n; } else { c.n = b.d; c.d = b.n; } return a * c; }
static Q operator-(Q a, Q b) { I g = g_(a.d, b.d); return Q(a.n * (b.d / g) - b.n * (a.d / g), a.d / g * b.d); }
static Q operator+(Q a, Q b) { b.n = -b.n; return a - b; }
typedef vector<vector<int>> Mat;
static const ll P = 2147483629LL;
static ll pw(ll a, ll e) { ll r = 1; a %= P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
static int nullityMod(const Mat& A, int m) {
  vector<vector<ll>> B; for (auto& r : A) { vector<ll> v(m); for (int i = 0; i < m; i++) v[i] = ((r[i] % P) + P) % P; B.push_back(v); }
  int rk = 0; for (int c = 0; c < m && rk < (int)B.size(); c++) { int p = rk; while (p < (int)B.size() && !B[p][c]) p++; if (p == (int)B.size()) continue; swap(B[p], B[rk]); ll iv = pw(B[rk][c], P - 2);
    for (int i = rk + 1; i < (int)B.size(); i++) if (B[i][c]) { ll f = B[i][c] * iv % P; for (int j = c; j < m; j++) B[i][j] = (B[i][j] + (P - f) * B[rk][j]) % P; } rk++; }
  return m - rk;                                        // >= true nullity
}
// is there x > 0 (all coordinates) with A x = 0 ?  scale to x >= 1, x = 1 + z, phase 1 simplex with Bland's rule
static bool positive(const Mat& A0, int m, vector<Q>* sol = 0) {
  if (nullityMod(A0, m) == 0) return false;
  int r = A0.size(); vector<vector<Q>> T(r + 1, vector<Q>(m + r + 1)); vector<int> bas(r);
  for (int i = 0; i < r; i++) { ll b = 0; for (int j = 0; j < m; j++) b -= A0[i][j]; int s = b < 0 ? -1 : 1; for (int j = 0; j < m; j++) T[i][j] = Q((ll)s * A0[i][j]); T[i][m + i] = Q(1); T[i][m + r] = Q(s * b); bas[i] = m + i; }
  for (int i = 0; i < r; i++) for (int j = 0; j <= m + r; j++) if (j < m || j == m + r) T[r][j] = T[r][j] - T[i][j];
  while (true) { int c = -1; for (int j = 0; j < m; j++) if (T[r][j].n < 0) { c = j; break; } if (c < 0) break;
    int p = -1; for (int i = 0; i < r; i++) if (T[i][c].n > 0) { if (p < 0) p = i; else { Q d = T[i][m + r] / T[i][c] - T[p][m + r] / T[p][c]; if (d.n < 0 || (d.n == 0 && bas[i] < bas[p])) p = i; } }
    if (p < 0) { puts("UNBOUNDED"); exit(1); }
    Q iv = T[p][c]; for (auto& x : T[p]) if (x.n) x = x / iv; for (int i = 0; i <= r; i++) if (i != p && T[i][c].n) { Q f = T[i][c]; for (int j = 0; j <= m + r; j++) if (T[p][j].n) T[i][j] = T[i][j] - f * T[p][j]; } bas[p] = c; }
  if (T[r][m + r].n != 0) return false;
  if (sol) { sol->assign(m, Q(1)); for (int i = 0; i < r; i++) if (bas[i] < m) (*sol)[bas[i]] = Q(1) + T[i][m + r]; }
  return true;
}
int N, n, K; vector<vector<int>> nb; vector<vector<int>> fc; vector<vector<int>> faces; // fc[v][i] = face at v between nb[v][i], nb[v][i+1]
ll cGraph = 0, cPat = 0, cAng = 0, cSide = 0, cMarked = 0; map<string, ll> systems; set<string> classes; map<vector<int>, bool> angCache;
int S[3]; vector<int> flatAt; vector<int> pieces; vector<vector<int>> corner; // corner[T] = indices i (rotation order) of faces that are corners
vector<vector<int>> lab; vector<int> tau, left_, doneF; vector<array<int, 2>> ch;
static bool outer(int v) { return v == S[0] || v == S[1] || v == S[2]; }
static bool angFeasible(const vector<vector<int>>& eq) { // rows: k multiplicities, tau/60
  set<vector<int>> u(eq.begin(), eq.end()); vector<int> key; for (auto& r : u) { key.insert(key.end(), r.begin(), r.end()); }
  auto it = angCache.find(key); if (it != angCache.end()) return it->second;
  int m = 2 * K + 1; Mat A; vector<int> t(m, 0); for (int j = 0; j < K; j++) t[j] = 1; t[2 * K] = -3 * (K - 2); A.push_back(t);
  for (int j = 0; j < K; j++) { vector<int> r(m, 0); r[j] = 1; r[K + j] = 1; r[2 * K] = -3; A.push_back(r); }
  for (auto& e : u) { vector<int> r(m, 0); for (int j = 0; j < K; j++) r[j] = e[j]; r[2 * K] = -e[K]; A.push_back(r); }
  return angCache[key] = positive(A, m);
}
static void sidesTest() {
  map<pair<int, int>, int> id; auto E = [&](int a, int b) { if (a > b) swap(a, b); auto it = id.find({a, b}); if (it != id.end()) return it->second; int z = id.size(); id[{a, b}] = z; return z; };
  for (int v : pieces) for (int w : nb[v]) E(v, w);
  int e = id.size(), m = e + K + 1; Mat A;
  for (int v : pieces) { int d = nb[v].size(); auto& c = corner[v]; for (int i = 0; i < K; i++) { int a = c[i], b = c[(i + 1) % K]; vector<int> r(m, 0); int x = a; do { x = (x + 1) % d; r[E(v, nb[v][x])] += 1; } while (x != b);
      int l0 = lab[v][i], l1 = lab[v][(i + 1) % K]; int s = ((l0 + 1) % K == l1 && (K > 2) && ch[v][1] == 1) ? l0 : l1; r[e + s] = -1; A.push_back(r); } }
  for (int i = 0; i < 3; i++) { vector<int> r(m, 0); for (int w : nb[S[i]]) if (!outer(w)) r[E(S[i], w)] = 1; r[e + K] = -1; A.push_back(r); }
  if (!positive(A, m)) return;
  cSide++;
  // describe: which relations on s follow, and which angles are possible -> print angle equations and the solution cone on s
  set<vector<int>> eq; for (int f = 0; f < (int)faces.size(); f++) if (tau[f]) { vector<int> r(K + 1, 0); for (int v : faces[f]) if (!outer(v) && flatAt[f] != v) { int d = nb[v].size(); for (int i = 0; i < K; i++) if (fc[v][corner[v][i]] == f) r[lab[v][i]]++; (void)d; } r[K] = tau[f]; eq.insert(r); }
  string k = "angles:"; for (auto& r : eq) { k += " ("; for (int j = 0; j < K; j++) k += to_string(r[j]) + (j + 1 < K ? "," : ""); k += ")=" + to_string(60 * r[K]); }
  k += "  sides:"; // test simple relations s_i = c s_j and s_i = s_j + s_l by forcing the opposite sign to be infeasible
  auto forced = [&](vector<int> rel) { for (int sg : {1, -1}) { Mat B = A; for (auto& r : B) r.push_back(0); vector<int> r(m + 1, 0); for (int j = 0; j < K; j++) r[e + j] = sg * rel[j]; r[m] = -1; B.push_back(r); if (positive(B, m + 1)) return false; } return true; };
  for (int i = 0; i < K; i++) for (int j = 0; j < K; j++) if (i != j) for (int c = 1; c <= 3; c++) { if (c == 1 && i > j) continue; vector<int> r(K, 0); r[i] = 1; r[j] = -c; if (forced(r)) k += " s" + to_string(i + 1) + "=" + (c > 1 ? to_string(c) : "") + "s" + to_string(j + 1); }
  for (int i = 0; i < K; i++) for (int j = 0; j < K; j++) for (int l = j + 1; l < K; l++) if (i != j && i != l) { vector<int> r(K, 0); r[i] = 1; r[j] = r[l] = -1; if (forced(r)) k += " s" + to_string(i + 1) + "=s" + to_string(j + 1) + "+s" + to_string(l + 1); }
  systems[k]++;
}
static void label(int idx, vector<vector<int>>& eq) {
  if (idx == n) { cAng++; sidesTest(); return; }
  int v = pieces[idx];
  for (int dir : {1, -1}) for (int r = 0; r < K; r++) {
      if (idx == 0 && !(dir == 1 && r == 0)) continue;
      ch[v] = {r, dir}; for (int i = 0; i < K; i++) lab[v][i] = ((r + dir * i) % K + K) % K;
      size_t old = eq.size(); bool ok = true;
      for (int i = 0; i < (int)nb[v].size(); i++) left_[fc[v][i]]--;
      for (int i = 0; i < (int)nb[v].size(); i++) { int f = fc[v][i]; if (left_[f] == 0 && tau[f]) { vector<int> q(K + 1, 0); for (int w : faces[f]) if (!outer(w) && flatAt[f] != w) for (int a = 0; a < K; a++) if (fc[w][corner[w][a]] == f) q[lab[w][a]]++; q[K] = tau[f]; eq.push_back(q); } }
      if (eq.size() > old) ok = angFeasible(eq);
      if (ok) label(idx + 1, eq);
      for (int i = 0; i < (int)nb[v].size(); i++) left_[fc[v][i]]++;
      eq.resize(old);
    }
}
static void run() {
  for (int f = 0; f < (int)faces.size(); f++) { tau[f] = 0; int o = 0; for (int v : faces[f]) o += outer(v); if (o == 3) { left_[f] = 1000; continue; } tau[f] = o == 2 ? 1 : (o == 1 || flatAt[f] >= 0) ? 3 : 6; left_[f] = faces[f].size() - o; }
  cPat++; vector<vector<int>> eq; label(0, eq);
}
static void flats(int idx) {
  if (idx == n) { run(); return; }
  int v = pieces[idx], d = nb[v].size(), need = d - K; vector<int> c;
  for (int i = 0; i < d; i++) { int f = fc[v][i]; bool o = false; for (int w : faces[f]) o |= outer(w); if (!o && flatAt[f] < 0) c.push_back(i); }
  if ((int)c.size() < need) return;
  vector<int> pick(c.size(), 0); fill(pick.begin(), pick.begin() + need, 1);
  do { corner[v].clear(); vector<char> fl(d, 0); for (size_t i = 0; i < c.size(); i++) if (pick[i]) { fl[c[i]] = 1; flatAt[fc[v][c[i]]] = v; } for (int i = 0; i < d; i++) if (!fl[i]) corner[v].push_back(i);
    flats(idx + 1); for (size_t i = 0; i < c.size(); i++) if (pick[i]) flatAt[fc[v][c[i]]] = -1; } while (prev_permutation(pick.begin(), pick.end()));
}
static string code(int f) { // canonical code of (plane graph, marked face), reflections allowed
  string best; auto& F = faces[f]; for (int s = 0; s < 3; s++) for (int t = 0; t < 3; t++) if (s != t) for (int o : {1, -1}) { int a = F[s], b = F[t]; vector<int> num(N, -1), ord, st(N); auto pos = [&](int v, int w) { return int(find(nb[v].begin(), nb[v].end(), w) - nb[v].begin()); };
        // the third vertex of the face must follow b in the direction o at a
        int third = F[3 - s - t]; int d = nb[a].size(); if (nb[a][((pos(a, b) + o) % d + d) % d] != third) continue; num[a] = 0; ord.push_back(a); st[a] = pos(a, b); string c; for (size_t q = 0; q < ord.size(); q++) { int v = ord[q], dv = nb[v].size(); for (int i = 0; i < dv; i++) { int w = nb[v][((st[v] + o * i) % dv + dv) % dv]; if (num[w] < 0) { num[w] = ord.size(); ord.push_back(w); st[w] = pos(w, v); } c += char('a' + num[w]); } c += ','; }
        if (best.empty() || c < best) best = c; }
  return best;
}
int main(int argc, char** argv) {
  K = atoi(argv[1]); string line;
  while (getline(cin, line)) { stringstream ss(line); string adj; ss >> N >> adj; n = N - 3; nb.assign(N, {}); int v = 0; for (char c : adj) { if (c == ',') v++; else nb[v].push_back(c - 'a'); } cGraph++;
    fc.assign(N, {}); for (int i = 0; i < N; i++) fc[i].assign(nb[i].size(), -1); faces.clear();
    for (int a = 0; a < N; a++) for (int i = 0; i < (int)nb[a].size(); i++) if (fc[a][i] < 0) { int f = faces.size(); faces.push_back({}); int x = a, p = i; while (fc[x][p] < 0) { fc[x][p] = f; faces[f].push_back(x); int y = nb[x][(p + 1) % nb[x].size()]; int q = find(nb[y].begin(), nb[y].end(), x) - nb[y].begin(); x = y; p = q; } }
    for (int f = 0; f < (int)faces.size(); f++) if (faces[f].size() == 3) { for (int i = 0; i < 3; i++) S[i] = faces[f][i]; bool ok = true; pieces.clear(); for (int i = 0; i < N; i++) if (!outer(i)) { pieces.push_back(i); ok &= (int)nb[i].size() >= K; } if (!ok) continue; cMarked++; if (!classes.insert(code(f)).second) continue;
        // order of the pieces: breadth first, to close vertices early
        vector<int> o; vector<char> in(N, 0); for (int w : nb[S[0]]) if (!outer(w)) { o.push_back(w); in[w] = 1; break; } while ((int)o.size() < n) { int bst = -1, bs = -1; for (int w : pieces) if (!in[w]) { int sc = 0; for (int i = 0; i < (int)nb[w].size(); i++) { int g = fc[w][i]; int miss = 0; for (int z : faces[g]) if (!outer(z) && !in[z] && z != w) miss++; sc += miss == 0 ? 5 : miss == 1; } if (sc > bs) { bs = sc; bst = w; } } o.push_back(bst); in[bst] = 1; } pieces = o;
        flatAt.assign(faces.size(), -1); corner.assign(N, {}); lab.assign(N, vector<int>(K)); ch.assign(N, {0, 1}); tau.assign(faces.size(), 0); left_.assign(faces.size(), 0); flats(0); } }
  printf("k=%d n=%d: plane graphs read %lld; with a marked face, up to isomorphism: %zu; patterns of flat angles %lld; labellings with possible angles %lld; also with possible lengths %lld; systems %zu\n", K, n, cGraph, classes.size(), cPat, cAng, cSide, systems.size());
  for (auto& s : systems) printf("   %lld x %s\n", s.second, s.first.c_str());
}
