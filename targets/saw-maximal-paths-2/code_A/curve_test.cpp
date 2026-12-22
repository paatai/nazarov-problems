// Curated by Paata Ivanisvili
// Finite-size test of Lemma 2.1 of constructor_A_part3.md: minimise T(J) + (kappa1/K) |Int J (sym. diff.) S| exactly (minimum cut),
// then look for chords (inside and outside) with at most TAU open sites that violate property (NV).
// usage: curve_test seed runs K p kappa1 TAU        (S = square with margin K/8)
#include <bits/stdc++.h>
using namespace std;
struct Dinic {
    struct E { int to; long long c; };
    vector<E> e; vector<vector<int>> g; vector<int> lev, it;
    Dinic(int n) : g(n), lev(n), it(n) {}
    void add(int a, int b, long long c, long long r = 0) { g[a].push_back(e.size()); e.push_back({b, c}); g[b].push_back(e.size()); e.push_back({a, r}); }
    bool bfs(int s, int t) {
        fill(lev.begin(), lev.end(), -1); lev[s] = 0; vector<int> q(1, s);
        for (size_t h = 0; h < q.size(); h++) for (int id : g[q[h]]) if (e[id].c > 0 && lev[e[id].to] < 0) { lev[e[id].to] = lev[q[h]] + 1; q.push_back(e[id].to); }
        return lev[t] >= 0;
    }
    long long flow(int s, int t) {
        long long f = 0; vector<int> st;
        while (bfs(s, t)) {
            fill(it.begin(), it.end(), 0);
            while (true) {                     // iterative search for augmenting paths in the level graph
                st.clear(); int u = s; bool ok = true;
                while (u != t) {
                    bool adv = false;
                    for (int &i = it[u]; i < (int)g[u].size(); i++) { E &x = e[g[u][i]]; if (x.c > 0 && lev[x.to] == lev[u] + 1) { st.push_back(g[u][i]); u = x.to; adv = true; break; } }
                    if (!adv) { if (u == s) { ok = false; break; } lev[u] = -1; int id = st.back(); st.pop_back(); u = e[id ^ 1].to; it[u]++; }
                }
                if (!ok) break;
                long long m = LLONG_MAX; for (int id : st) m = min(m, e[id].c);
                for (int id : st) { e[id].c -= m; e[id ^ 1].c += m; }
                f += m;
            }
        }
        return f;
    }
};
int K, W, TAU;
mt19937_64 rng;
int main(int argc, char **argv) {
    int seed = atoi(argv[1]), runs = atoi(argv[2]); K = atoi(argv[3]); double p = atof(argv[4]); int k1 = atoi(argv[5]); TAU = atoi(argv[6]);
    int marg = K / 8; long totalNodes = 0, viol = 0, skipped = 0, inst = 0; double sumT = 0, sumLost = 0, sumOut = 0, maxdev = 0; long sumClosed = 0;
    for (int run = 0; run < runs; run++) {
        rng.seed(seed + run); uniform_real_distribution<double> U(0, 1);
        int N = K * K; vector<char> op(N); for (int i = 0; i < N; i++) op[i] = U(rng) < p;
        auto inS = [&](int i) { int x = i % K, y = i / K; return x >= marg && x < K - marg && y >= marg && y < K - marg; };
        long long cO = K, cA = k1, INF = 1LL << 50; Dinic D(2 * N + 2); int s = 2 * N, t = s + 1;   // open site: K, area: kappa1 (energy times K)
        for (int i = 0; i < N; i++) {
            int x = i % K, y = i / K, d = 2 * i, b = 2 * i + 1;     // d = 1: in the interior; b = 1: interior or curve
            D.add(b, d, op[i] ? cO : 0, INF);
            if (inS(i)) D.add(s, d, cA); else D.add(d, t, cA);
            int nx[4] = {x + 1, x - 1, x, x}, ny[4] = {y, y, y + 1, y - 1};
            for (int a = 0; a < 4; a++) { if (nx[a] < 0 || ny[a] < 0 || nx[a] >= K || ny[a] >= K) D.add(d, t, INF); else D.add(d, 2 * (ny[a] * K + nx[a]) + 1, INF); }
        }
        D.flow(s, t);
        vector<char> vis(2 * N + 2, 0); vector<int> q(1, s); vis[s] = 1;
        for (size_t h = 0; h < q.size(); h++) for (int id : D.g[q[h]]) if (D.e[id].c > 0 && !vis[D.e[id].to]) { vis[D.e[id].to] = 1; q.push_back(D.e[id].to); }
        vector<char> in(N, 0); int c0 = (K / 2) * K + K / 2;
        // largest component of the interior
        vector<int> cmp(N, -1); int bestc = -1; size_t bests = 0; vector<int> bestv; int ncomp = 0;
        for (int i = 0; i < N; i++) if (vis[2 * i] && cmp[i] < 0) { ncomp++; vector<int> v(1, i); cmp[i] = i; for (size_t h = 0; h < v.size(); h++) { int x = v[h] % K, y = v[h] / K, nx[4] = {x + 1, x - 1, x, x}, ny[4] = {y, y, y + 1, y - 1}; for (int a = 0; a < 4; a++) { int j = ny[a] * K + nx[a]; if (nx[a] >= 0 && ny[a] >= 0 && nx[a] < K && ny[a] < K && vis[2 * j] && cmp[j] < 0) { cmp[j] = i; v.push_back(j); } } } if (v.size() > bests) { bests = v.size(); bestc = i; bestv = v; } }
        for (int i : bestv) in[i] = 1;
        // fill holes (complement connected with diagonals); close channels of width zero (sites that would be passed twice)
        vector<int> J, pos; bool bad = true; int n = 0, closed_ = 0;
        auto at = [&](int x, int y) { return x >= 0 && y >= 0 && x < K && y < K && in[y * K + x]; };
        for (int round = 0; round < 200 && bad; round++) {
            { vector<char> o(N, 0); vector<int> v; for (int i = 0; i < N; i++) { int x = i % K, y = i / K; if ((x == 0 || y == 0 || x == K - 1 || y == K - 1) && !in[i]) { o[i] = 1; v.push_back(i); } }
              for (size_t h = 0; h < v.size(); h++) { int x = v[h] % K, y = v[h] / K; for (int a = -1; a < 2; a++) for (int b = -1; b < 2; b++) { int X = x + a, Y = y + b; if (X >= 0 && Y >= 0 && X < K && Y < K && !in[Y * K + X] && !o[Y * K + X]) { o[Y * K + X] = 1; v.push_back(Y * K + X); } } }
              for (int i = 0; i < N; i++) in[i] = !o[i]; }
            // boundary edges d -> x, interior on the left; nodes: sites 2*i, faces 2*i+1 (lower left corner i)
            J.clear(); int sx = -1, sy = -1; for (int i = 0; i < N && sx < 0; i++) if (in[i]) { sx = i % K; sy = i / K; }
            int dx = sx, dy = sy, vx = 0, vy = -1, gx = dx, gy = dy, hx = vx, hy = vy;
            do {
                int x = dx + vx, y = dy + vy; int node = 2 * (y * K + x); if (J.empty() || J.back() != node) J.push_back(node);
                int ux = -vy, uy = vx;             // rotation by 90 degrees
                int fx = min(min(dx, x), min(dx + ux, x + ux)), fy = min(min(dy, y), min(dy + uy, y + uy)), face = 2 * (fy * K + fx) + 1;
                if (!at(dx + ux, dy + uy)) { J.push_back(face); int nx = ux, ny = uy; vx = nx; vy = ny; }
                else if (!at(x + ux, y + uy)) { J.push_back(face); dx += ux; dy += uy; }
                else { dx = x + ux; dy = y + uy; vx = -ux; vy = -uy; }
            } while (!(dx == gx && dy == gy && vx == hx && vy == hy));
            while (J.size() > 1 && J.back() == J[0]) J.pop_back();
            n = J.size(); pos.assign(2 * N, -1); bad = false; vector<int> rep;
            for (int i = 0; i < n; i++) { if (pos[J[i]] >= 0) { bad = true; if (J[i] % 2 == 0) rep.push_back(J[i] / 2); else { int c = J[i] / 2; int cs[4] = {c, c + 1, c + K, c + K + 1}; for (int a = 0; a < 4; a++) rep.push_back(cs[a]); } } pos[J[i]] = i; }
            for (int x : rep) { in[x] = 1; closed_++; }
        }
        (void)c0; (void)bestc; sumClosed += closed_;
        inst++; if (bad || n % 2) { skipped++; continue; }
        vector<int> pre(1, 0); for (int u : J) pre.push_back(pre.back() + ((u % 2 == 0 && op[u / 2]) ? 1 : 0)); int tot = pre.back();
        sumT += tot; int lost = 0; for (int i = 0; i < N; i++) if ((bool)in[i] != inS(i)) lost++; sumLost += lost;
        for (int u : J) { int i = u / 2, x = i % K, y = i / K; double d = max({marg - x, x - (K - 1 - marg), marg - y, y - (K - 1 - marg)}); maxdev = max(maxdev, fabs(d)); }
        // side of a node: 1 inside, 2 outside, 0 on J.  A face not on J is inside if it has an interior corner
        auto side = [&](int u) { if (pos[u] >= 0) return 0; int i = u / 2; if (u % 2 == 0) return in[i] ? 1 : 2; int c[4] = {i, i + 1, i + K, i + K + 1}; for (int a = 0; a < 4; a++) if (c[a] < N && in[c[a]]) return 1; return 2; };
        auto nb = [&](int u, int *r) { int i = u / 2, x = i % K, y = i / K; if (u % 2 == 0) { r[0] = (x < K - 1 && y < K - 1) ? 2 * i + 1 : -1; r[1] = (x > 0 && y < K - 1) ? 2 * (i - 1) + 1 : -1; r[2] = (x > 0 && y > 0) ? 2 * (i - 1 - K) + 1 : -1; r[3] = (x < K - 1 && y > 0) ? 2 * (i - K) + 1 : -1; } else { r[0] = 2 * i; r[1] = 2 * (i + 1); r[2] = 2 * (i + K); r[3] = 2 * (i + K + 1); } };
        vector<int> dist(2 * N, 99), outc(2 * N, 99); long v0 = 0;
        for (int sd = 1; sd <= 2; sd++) for (int i = 0; i < n; i++) {
            int y = J[i], r[4]; deque<int> dq; vector<int> seen, outs; set<int> done;
            auto relax = [&](int v, int c, bool back) { if (c <= TAU && c < dist[v]) { if (dist[v] == 99) seen.push_back(v); dist[v] = c; if (back) dq.push_back(v); else dq.push_front(v); } };
            nb(y, r); for (int a = 0; a < 4; a++) if (r[a] >= 0 && side(r[a]) == sd) { int c = (r[a] % 2 == 0 && op[r[a] / 2]); relax(r[a], c, c); }
            while (!dq.empty()) {
                int u = dq.front(); dq.pop_front(); if (!done.insert(u).second) continue; int du = dist[u]; nb(u, r);
                for (int a = 0; a < 4; a++) { int v = r[a]; if (v < 0) continue; if (pos[v] >= 0) { if (v != y && outc[v] > du) { if (outc[v] == 99) outs.push_back(v); outc[v] = du; } } else if (side(v) == sd) { int c = (v % 2 == 0 && op[v / 2]); relax(v, du + c, c); } }
            }
            for (int z : outs) { int c = outc[z], j = pos[z], a = min(i, j), b = max(i, j), a1 = pre[b] - pre[a + 1], ends = pre[a + 1] - pre[a] + pre[b + 1] - pre[b], a2 = tot - ends - a1; if (a1 > c && a2 > c) v0++; }
            for (int v : seen) dist[v] = 99; for (int v : outs) outc[v] = 99;
        }
        viol += v0; totalNodes += n; sumOut += ncomp;
    }
    long ok = inst - skipped;
    printf("K %d p %.2f kappa1 %d TAU %d: curves %ld, not simple %ld, components %.1f, mean T %.0f, mean |D sym.diff. S|/K^2 %.4f, largest distance from dS / K %.3f, nodes %ld, violating chords %ld, closed channel sites %ld\n", K, p, k1, TAU, inst, skipped, sumOut / max(1L, ok), sumT / max(1L, ok), sumLost / max(1L, ok) / K / K, maxdev / K, totalNodes, viol, sumClosed);
}
