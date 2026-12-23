// Curated by Paata Ivanisvili
// Test of Section 3 of constructor_A_part3.md: linking of the pieces of a path next to a curve with property (NV).
// The curve is a cycle of alternating sites and faces (unit squares).  It is obtained from the boundary of the box by cutting off
// as long as a chord with at most TAU open sites has fewer open sites than both side arcs.
// usage: linking_test seed runs K p TAU [steps per site of the path generator] [height of the strips of the snake]
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> VI;
int K, M = 4, W, TAU, STEPS = 60, STRIP = 8;
vector<char> op;                       // open sites
mt19937_64 rng;
inline int S(int x, int y) { return 2 * ((y + M) * W + (x + M)); }
inline int F(int x, int y) { return 2 * ((y + M) * W + (x + M)) + 1; }
inline bool isS(int u) { return !(u & 1); }
void nb(int u, int *r) {               // incidence site - face
    int c = u >> 1;
    if (isS(u)) { r[0] = 2 * c + 1; r[1] = 2 * (c - 1) + 1; r[2] = 2 * (c - 1 - W) + 1; r[3] = 2 * (c - W) + 1; }
    else { r[0] = 2 * c; r[1] = 2 * (c + 1); r[2] = 2 * (c + 1 + W); r[3] = 2 * (c + W); }
}
void lat(int u, int *r) { r[0] = u + 2; r[1] = u - 2; r[2] = u + 2 * W; r[3] = u - 2 * W; }
int NN;
bool border(int u) { int c = u >> 1, x = c % W, y = c / W; return x < 1 || y < 1 || x >= W - 2 || y >= W - 2; }
inline bool isop(int u) { return op[u]; }
// interior of J seen from centre; false if the centre is outside
bool interior(const VI &J, int centre, vector<char> &in, int &cnt) {
    in.assign(NN, 0);
    vector<char> onJ(NN, 0);
    for (int u : J) onJ[u] = 1;
    if (onJ[centre]) return false;
    VI q(1, centre); in[centre] = 1; cnt = 1;
    int r[4];
    for (size_t h = 0; h < q.size(); h++) {
        if (border(q[h])) return false;
        nb(q[h], r);
        for (int i = 0; i < 4; i++) if (!in[r[i]] && !onJ[r[i]]) { in[r[i]] = 1; q.push_back(r[i]); cnt++; }
    }
    return true;
}
bool makeNV(VI &J, int centre, int &cuts) {
    cuts = 0; int i = 0, quiet = 0; bool fresh = true;
    vector<char> in; int cnt = 0; VI pos(NN, -1), pre;
    VI dist(NN, 99), par(NN, -1), outc(NN, 99), outp(NN, -1);
    int n = 0, tot = 0;
    while (true) {
        if (fresh) {
            if (!interior(J, centre, in, cnt) || cnt < 200) return false;
            n = J.size(); fill(pos.begin(), pos.end(), -1);
            pre.assign(1, 0);
            for (int l = 0; l < n; l++) { pos[J[l]] = l; pre.push_back(pre.back() + ((isS(J[l]) && isop(J[l])) ? 1 : 0)); }
            tot = pre.back(); fresh = false; i %= n;
        }
        if (quiet >= n) return true;
        int y = J[i], r[4];
        deque<int> dq; VI seen, outs;
        auto relax = [&](int v, int c, int p, bool back) {
            if (c <= TAU && c < dist[v]) { if (dist[v] == 99) seen.push_back(v); dist[v] = c; par[v] = p; if (back) dq.push_back(v); else dq.push_front(v); }
        };
        nb(y, r);
        for (int a = 0; a < 4; a++) if (in[r[a]]) { int c = (isS(r[a]) && isop(r[a])) ? 1 : 0; relax(r[a], c, -1, c); }
        vector<char> &inn = in;
        set<int> done;
        while (!dq.empty()) {
            int u = dq.front(); dq.pop_front();
            if (done.count(u)) continue;
            done.insert(u);
            int du = dist[u];
            nb(u, r);
            for (int a = 0; a < 4; a++) {
                int v = r[a];
                if (pos[v] >= 0) { if (v != y && outc[v] > du) { if (outc[v] == 99) outs.push_back(v); outc[v] = du; outp[v] = u; } }
                else if (inn[v]) { int e = (isS(v) && isop(v)) ? 1 : 0; relax(v, du + e, u, e); }
            }
        }
        bool found = false; VI path; int j = 0;
        for (int z : outs) {
            int c = outc[z]; j = pos[z];
            int a = min(i, j), b = max(i, j);
            int arc1 = pre[b] - pre[a + 1];
            int ends = (pre[a + 1] - pre[a]) + (pre[b + 1] - pre[b]);
            int arc2 = tot - ends - arc1;
            if (arc1 > c && arc2 > c) {
                for (int u = outp[z]; u != -1; u = par[u]) path.push_back(u);
                reverse(path.begin(), path.end());       // from y to z
                found = true; break;
            }
        }
        for (int v : seen) { dist[v] = 99; par[v] = -1; }
        for (int v : outs) { outc[v] = 99; outp[v] = -1; }
        if (!found) { quiet++; i = (i + 1) % n; continue; }
        VI c1, c2, rp(path.rbegin(), path.rend());
        if (i < j) {
            c1.assign(J.begin() + i, J.begin() + j + 1); c1.insert(c1.end(), rp.begin(), rp.end());
            c2.assign(J.begin() + j, J.end()); c2.insert(c2.end(), J.begin(), J.begin() + i + 1); c2.insert(c2.end(), path.begin(), path.end());
        } else {
            c1.assign(J.begin() + j, J.begin() + i + 1); c1.insert(c1.end(), path.begin(), path.end());
            c2.assign(J.begin() + i, J.end()); c2.insert(c2.end(), J.begin(), J.begin() + j + 1); c2.insert(c2.end(), rp.begin(), rp.end());
        }
        vector<char> t; int n1 = 0, n2 = 0;
        bool g1 = interior(c1, centre, t, n1) && n1 < cnt, g2 = interior(c2, centre, t, n2) && n2 < cnt;
        if (!g1 && !g2) return false;
        J = (g1 && (!g2 || n1 >= n2)) ? c1 : c2;
        cuts++; quiet = 0; fresh = true;
        i = 0; for (size_t l = 0; l < J.size(); l++) if (J[l] == y) i = max(0, (int)l - 10);
    }
}
// number (at most 2) of disjoint open paths from {a,b} to target sites, avoiding blocked sites
int flow2(int a, int b, const vector<char> &target, const vector<char> &in, const vector<char> &blocked) {
    VI nx(NN, -1), pv(NN, -2); int val = 0;       // pv = -2: unused, -1: start
    for (int it = 0; it < 2; it++) {
        map<pair<int,int>, pair<int,int>> par; deque<pair<int,int>> dq; pair<int,int> none(-1, -1), e(-1, -1);
        for (int s : {a, b}) if (nx[s] < 0) { par[{s, 0}] = none; dq.push_back({s, 0}); }
        while (!dq.empty() && e == none) {
            auto cur = dq.front(); dq.pop_front(); int u = cur.first, r[4];
            if (cur.second == 0) {
                lat(u, r);
                for (int i = 0; i < 4 && e == none; i++) {
                    int v = r[i];
                    if (v == a || v == b || !in[v] || !isop(v) || blocked[v] || nx[u] == v) continue;
                    pair<int,int> q(v, pv[v] == -2 ? 0 : 1);
                    if (!par.count(q)) { par[q] = cur; if (q.second == 0 && target[v]) e = q; else dq.push_back(q); }
                }
                if (e == none && pv[u] >= 0) { pair<int,int> q(u, 1); if (!par.count(q)) { par[q] = cur; dq.push_back(q); } }
            } else if (pv[u] >= 0) { pair<int,int> q(pv[u], 0); if (!par.count(q)) { par[q] = cur; dq.push_back(q); } }
        }
        if (e == none) return val;
        val++;
        VI p; for (auto q = e; q != none; q = par[q]) p.push_back(q.first);
        reverse(p.begin(), p.end());
        if (it == 0) for (size_t i = 0; i < p.size(); i++) { pv[p[i]] = i ? p[i - 1] : -1; nx[p[i]] = i + 1 < p.size() ? p[i + 1] : -1; }
    }
    return val;
}
map<string, int> stat_; long sumk = 0, maxk = 0, outn = 0, topn = 0, badtop = 0, cutn = 0, okn = 0, lensum = 0;
string run(int seed, double p) {
    rng.seed(seed); uniform_real_distribution<double> U(0, 1);
    op.assign(NN, 0);
    for (int y = -M; y < K + M + 1; y++) for (int x = -M; x < K + M + 1; x++) op[S(x, y)] = (x < 0 || y < 0 || x >= K || y >= K) ? 1 : (U(rng) < p);
    int a = 2, b = K - 3; VI J;
    for (int y = a; y < b; y++) { J.push_back(S(a, y)); J.push_back(F(a - 1, y)); }
    for (int x = a; x < b; x++) { J.push_back(S(x, b)); J.push_back(F(x, b)); }
    for (int y = b; y > a; y--) { J.push_back(S(b, y)); J.push_back(F(b, y - 1)); }
    for (int x = b; x > a; x--) { J.push_back(S(x, a)); J.push_back(F(x - 1, a - 1)); }
    int centre = F(K / 2, K / 2), cuts;
    if (!makeNV(J, centre, cuts)) return "nocurve";
    vector<char> in; int cnt; interior(J, centre, in, cnt);
    VI pos(NN, -1); int n = J.size(); for (int i = 0; i < n; i++) pos[J[i]] = i;
    // dense open path: open crossings of strips joined to a snake, then random bumps and corner flips
    int r[4];
    auto okS = [&](int u) { int c = u >> 1, x = c % W, y = c / W; return x >= 1 && y >= 1 && x < W - 2 && y < W - 2 && op[u]; };
    VI P, nx1(NN, -1), nx2(NN, -1); vector<char> on(NN, 0);
    {
        // a snake: open crossings of horizontal strips of height H, joined in the two outer columns on each side
        int H = STRIP, side = 0, yc = 0; VI Q(1, S(-2, 0));
        for (int h0 = 0; h0 + H <= K; h0 += H) {
            VI par(NN, -3), q; int xs = side ? K - 1 : 0, xt = side ? 0 : K - 1, goal = -1; vector<int> ys(H); iota(ys.begin(), ys.end(), h0); shuffle(ys.begin(), ys.end(), rng);
            for (int y : ys) if (op[S(xs, y)]) { par[S(xs, y)] = -1; q.push_back(S(xs, y)); }
            for (size_t h = 0; h < q.size() && goal < 0; h++) {
                int c = q[h] >> 1, x = c % W - M; if (x == xt) { goal = q[h]; break; }
                lat(q[h], r); for (int e = 0; e < 4; e++) { int c2 = r[e] >> 1, x2 = c2 % W - M, y2 = c2 / W - M; if (x2 >= 0 && x2 < K && y2 >= h0 && y2 < h0 + H && op[r[e]] && par[r[e]] == -3) { par[r[e]] = q[h]; q.push_back(r[e]); } } }
            if (goal < 0) continue;
            VI c; for (int v = goal; v >= 0; v = par[v]) c.push_back(v);
            reverse(c.begin(), c.end());
            int y1 = (c[0] >> 1) / W - M, y2 = (goal >> 1) / W - M, xo = side ? K + 1 : -2, xi = side ? K : -1, xo2 = side ? -2 : K + 1, xi2 = side ? -1 : K;
            for (int y = yc + 1; y <= y1; y++) Q.push_back(S(xo, y));
            Q.push_back(S(xi, y1)); for (int v : c) Q.push_back(v);
            Q.push_back(S(xi2, y2)); Q.push_back(S(xo2, y2)); yc = y2; side ^= 1;
        }
        if (Q.size() < 5) return "nopath";
        int s0 = Q[0], s1 = Q.back();
        for (size_t h = 0; h < Q.size(); h++) { if (on[Q[h]]) return "FAIL snake"; on[Q[h]] = 1; nx1[Q[h]] = h ? Q[h - 1] : -1; nx2[Q[h]] = h + 1 < Q.size() ? Q[h + 1] : -1; }
        long steps = STEPS * (long)K * K;
        auto repl = [&](int u, int a, int b) { if (nx1[u] == a) nx1[u] = b; else nx2[u] = b; };
        for (long t = 0; t < steps; t++) {
            int x = (int)(rng() % (K + 6)) - 3, y = (int)(rng() % (K + 6)) - 3, u = S(x, y);
            if (!on[u] || nx1[u] < 0 || nx2[u] < 0) continue;
            int v = (rng() & 1) ? nx1[u] : nx2[u]; int d = v - u, e = (abs(d) == 2) ? 2 * W : 2; if (rng() & 1) e = -e;
            int u1 = u + e, v1 = v + e;
            if (nx1[v] >= 0 && nx2[v] >= 0 && okS(u1) && okS(v1) && !on[u1] && !on[v1]) {
                on[u1] = on[v1] = 1; repl(u, v, u1); repl(v, u, v1); nx1[u1] = u; nx2[u1] = v1; nx1[v1] = u1; nx2[v1] = v; continue;
            }
            int a1 = nx1[u], b1 = nx2[u], w = a1 + b1 - u;
            if (w != u && abs(a1 - b1) != 4 && abs(a1 - b1) != 4 * W && okS(w) && !on[w]) { on[u] = 0; on[w] = 1; nx1[w] = a1; nx2[w] = b1; repl(a1, u, w); repl(b1, u, w); }
        }
        int prev = -1, v = s0; while (v >= 0) { P.push_back(v); int z = (nx1[v] == prev) ? nx2[v] : nx1[v]; prev = v; v = z; }
        if (P.back() != s1) return "FAIL path generator";
    }
    while (!P.empty() && (in[P.back()] || pos[P.back()] >= 0)) P.pop_back();
    size_t h = 0; while (h < P.size() && (in[P[h]] || pos[P[h]] >= 0)) h++;
    P.erase(P.begin(), P.begin() + h);
    if (P.size() < 5) return "nopath";
    vector<VI> pc(1);
    for (int s : P) { if (in[s]) { if (!pc.back().empty()) pc.push_back(VI()); } else pc.back().push_back(s); }
    vector<VI> pieces;
    for (auto &q : pc) { bool e = false; for (int s : q) if (pos[s] < 0) e = true; if (e) pieces.push_back(q); }
    if (pieces.size() < 2) return "trivial";
    int k = pieces.size() - 1; VI ports; map<int,int> other, mate;
    for (int i = 0; i <= k; i++) {
        int f = pieces[i].front(), l = pieces[i].back();
        if (i > 0) ports.push_back(f);
        if (i < k) ports.push_back(l);
        if (i > 0 && i < k) { other[f] = l; other[l] = f; if (f == l) return "FAIL equal ends"; }
        else if (i == 0) other[l] = -1; else other[f] = -2;
    }
    for (int q : ports) if (pos[q] < 0 || !op[q]) return "FAIL port";
    sort(ports.begin(), ports.end(), [&](int x, int y) { return pos[x] < pos[y]; });
    for (int i = 0; i < 2 * k; i += 2) { mate[ports[i]] = ports[i + 1]; mate[ports[i + 1]] = ports[i]; }
    auto same = [&](int u, int w) {
        for (int first = 0; first < 2; first++) { int v = u, s = first; while (true) { v = s ? other[v] : mate[v]; s ^= 1; if (v < 0 || v == u) break; if (v == w) return true; } }
        return false; };
    for (int j = 1; j < k; j++) { int u = ports[2 * j - 1], v = ports[2 * j]; if (!same(u, v)) { int x = mate[u], z = mate[v]; mate[u] = v; mate[v] = u; mate[x] = z; mate[z] = x; } }
    { int v = pieces[0].back(), c = 1; while (true) { v = other[mate[v]]; if (v < 0) break; c++; } if (c != k) return "FAIL not one path"; }
    map<int,int> idx; for (int i = 0; i < 2 * k; i++) idx[ports[i]] = i;
    vector<pair<int,int>> first, outer, all;
    for (int i = 0; i < 2 * k; i++) { int j = idx[mate[ports[i]]]; if (j > i) { all.push_back({i, j}); if (j == i + 1) first.push_back({i, j}); else outer.push_back({i, j}); } }
    vector<char> used(NN, 0); map<pair<int,int>, VI> link;
    auto mk = [&](int i, int j, const vector<char> &bl, VI &path) {
        int a_ = ports[i], b_ = ports[j]; vector<char> fl(NN, 0), tc(NN, 0); VI q; int r[4];
        for (int l = pos[a_] + 1; l < pos[b_]; l++) { fl[J[l]] = 1; q.push_back(J[l]); }
        for (size_t h = 0; h < q.size(); h++) { nb(q[h], r); for (int e = 0; e < 4; e++) { int v = r[e]; if (in[v] && !fl[v]) { if (isS(v) && op[v] && !bl[v]) tc[v] = 1; else { fl[v] = 1; q.push_back(v); } } } }
        VI par(NN, -3); par[a_] = -1; q.assign(1, a_); bool f = false;
        for (size_t h = 0; h < q.size() && !f; h++) { lat(q[h], r); for (int e = 0; e < 4 && !f; e++) { int v = r[e]; if (v == b_) { par[v] = q[h]; f = true; } else if (tc[v] && par[v] == -3) { par[v] = q[h]; q.push_back(v); } } }
        if (!f) return false;
        for (int v = b_; v >= 0; v = par[v]) path.push_back(v);
        return true; };
    vector<char> none(NN, 0);
    for (auto t : first) { VI l; if (!mk(t.first, t.second, none, l)) return "FAIL no first link"; for (int v : l) { if (used[v]) return "FAIL first links meet"; used[v] = 1; } link[t] = l; }
    for (auto t : outer) {
        vector<char> bl(NN, 0); for (auto s : first) if (t.first < s.first && s.second < t.second) for (int v : link[s]) bl[v] = 1;
        VI l; if (!mk(t.first, t.second, bl, l)) return "FAIL no outer link"; for (int v : l) { if (used[v]) return "FAIL outer link meets a link"; used[v] = 1; } link[t] = l;
    }
    // access: open sites far from J in the largest open cluster inside
    VI d(NN, -1), q; for (int u : J) { d[u] = 0; q.push_back(u); }
    for (size_t h = 0; h < q.size(); h++) { nb(q[h], r); for (int e = 0; e < 4; e++) if (in[r[e]] && d[r[e]] < 0) { d[r[e]] = d[q[h]] + 1; q.push_back(r[e]); } }
    int dm = 0; for (int u : q) dm = max(dm, d[u]);
    VI cl(NN, -1); VI best;
    for (int u : q) if (isS(u) && in[u] && op[u] && cl[u] < 0) { VI c(1, u); cl[u] = u; for (size_t h = 0; h < c.size(); h++) { lat(c[h], r); for (int e = 0; e < 4; e++) if (in[r[e]] && op[r[e]] && cl[r[e]] < 0) { cl[r[e]] = u; c.push_back(r[e]); } } if (c.size() > best.size()) best = c; }
    vector<char> target(NN, 0); int nt = 0; for (int u : best) if (d[u] * 2 >= dm) { target[u] = 1; nt++; }
    if (nt > 5) for (auto t : all) {
        bool top = true; for (auto o : outer) if (o.first < t.first && t.second < o.second) top = false;
        if (!top) continue;
        vector<char> bl(NN, 0); for (auto &l : link) if (l.first != t) for (int v : l.second) bl[v] = 1;
        topn++; if (flow2(ports[t.first], ports[t.second], target, in, bl) < 2) badtop++;
    }
    okn++; sumk += k; maxk = max<long>(maxk, k); outn += outer.size(); cutn += cuts; lensum += P.size();
    return "ok";
}
int main(int argc, char **argv) {
    int seed = atoi(argv[1]), runs = atoi(argv[2]); K = atoi(argv[3]); double p = atof(argv[4]); TAU = atoi(argv[5]); if (argc > 6) STEPS = atoi(argv[6]); if (argc > 7) STRIP = atoi(argv[7]);
    W = K + 2 * M + 3; NN = 2 * W * (W + 1) + 10;
    for (int i = 0; i < runs; i++) { string s = run(seed + i, p); stat_[s]++; if (s[0] == 'F') printf("seed %d %s\n", seed + i, s.c_str()); }
    printf("K %d p %.3f TAU %d:", K, p, TAU); for (auto &t : stat_) printf(" %s %d", t.first.c_str(), t.second);
    if (okn) printf(" | pairs mean %.1f max %ld, outer pairs %ld, cuts mean %.1f, path mean %.0f, top pairs %ld, without two access paths %ld", (double)sumk / okn, maxk, outn, (double)cutn / okn, (double)lensum / okn, topn, badtop);
    printf("\n");
}
