// Curated by Paata Ivanisvili
// N197, second reading: simulation of the procedure of Section 3 of T. Correia, DOI 10.5281/zenodo.25269244 (forward rounds and
// reversal with permissions) on a random pairing with n vertices; activation probabilities from the actual populations.
// usage: ./a.out d n seed D C
#include <bits/stdc++.h>
using namespace std; typedef vector<int> vi;
int main(int c_, char **v_) {
    int d = atoi(v_[1]); long n = atol(v_[2]); mt19937_64 g(atoi(v_[3])); double DD = atof(v_[4]), CC = atof(v_[5]); /* schedule from the actual populations */ uniform_real_distribution<double> U(0, 1);
    long m = n * d; vi mate(m), own(m); { vi p(m); iota(p.begin(), p.end(), 0); shuffle(p.begin(), p.end(), g); for (long i = 0; i < m; i += 2) mate[p[i]] = p[i + 1], mate[p[i + 1]] = p[i]; }
    vector<char> open(m, 1), perm(m, 0); long cap = n * 8 / 5; vector<array<int, 9>> P(cap); vector<signed char> deg(cap, 0), hit(cap, 0), act(cap, 0), sel(cap, 0), used(cap, 0), live(cap, 0); long N = n;
    vi L(n), dum; for (long i = 0; i < n; i++) { L[i] = i; deg[i] = d; live[i] = 1; for (int j = 0; j < d; j++) P[i][j] = i * d + j, own[i * d + j] = i; }
    struct Star { int w, M; array<int, 4> l; char k; }; struct Ev { bool del; int k; vi iso, cen, off; vector<Star> st; }; vector<Ev> E; long base = 0, bonus = 0;
    for (;;) {
        long x[10] = {0}, T = 0; for (int y : L) x[(int)deg[y]]++, T += deg[y]; double Sn = T + dum.size(), M = n * sqrt(Sn / (double(n) * d)) / DD; if (CC * sqrt(d * Sn / n) <= 1) break;
        E.emplace_back(); Ev &ev = E.back(); int k = 0; ev.del = false;
        if (20 * x[1] > M) k = 1; else if (10 * x[2] > M) k = 2;
        else { int j = 0; for (int i = 1; i <= 9; i++) if (10 * x[i] > M) j = i; if (!j) { for (int i = 1; i <= 9; i++) if (x[i]) j = i; } if (!j) { E.pop_back(); break; } k = j; ev.del = true; if (d >= 4 && j <= d) { if (10 * x[3] > M) k = 3, ev.del = false; else if (d >= 5 && 10 * x[4] > M) k = 4, ev.del = false; } }
        ev.k = k; double pr = min(1., (ev.del ? 3 * M : M) / x[k]); vi A, touched, nd;
        for (int x : L) if (deg[x] == k && U(g) < pr) act[x] = 1, A.push_back(x);
        auto strike = [&](int s) { int o = own[mate[s]]; if (o >= 0 && !act[o]) { if (!hit[o]) touched.push_back(o); hit[o]++; } };
        for (int x : A) for (int j = 0; j < k; j++) strike(P[x][j]);
        for (int s : dum) strike(s);
        auto dummy = [&](int x, vi &out) { for (int j = 0; j < deg[x]; j++) { int s = P[x][j]; if (open[s]) own[s] = -1, out.push_back(s); } live[x] = 0; };
        vector<Star> cand;
        if (ev.del) for (int x : A) { ev.cen.push_back(x); for (int j = 0; j < k; j++) { int o = own[mate[P[x][j]]]; ev.off.push_back(o >= 0 && !act[o] ? o : -1); } }
        else for (int x : A) {
            Star s; s.w = x; s.k = k; s.M = -1; bool ok = true; vector<pair<int, int>> q;
            for (int j = 0; j < k && ok; j++) { int o = own[mate[P[x][j]]]; ok = o >= 0 && !act[o] && hit[o] == 1; if (ok) q.push_back({deg[o], o}); }
            if (!ok) continue; sort(q.begin(), q.end());
            if (k == 3 && !(q[0].first >= 3 && q[2].first <= 7 && q[2].first >= 4)) continue;
            if (k == 4 && !(q[0].first >= 3 && q[3].first <= 7 && q[2].first + q[3].first >= 8)) continue;
            for (int j = 0; j < k; j++) s.l[j] = q[j].second, used[q[j].second] = 1; cand.push_back(s);
        }
        for (int x : A) for (int j = 0; j < k; j++) { int s = P[x][j]; open[s] = open[mate[s]] = 0; }
        for (int s : dum) open[s] = open[mate[s]] = 0;
        for (int x : A) live[x] = 0;
        for (int o : touched) if (!used[o]) { int q = 0; for (int j = 0; j < deg[o]; j++) if (open[P[o][j]]) P[o][q++] = P[o][j]; deg[o] = q; if (!q) ev.iso.push_back(o), live[o] = 0, base++; }
        vi add;
        for (Star &s : cand) {
            base++;
            if (k == 1) { dummy(s.l[0], nd); ev.st.push_back(s); continue; }
            for (int j = 2; j < k; j++) dummy(s.l[j], nd);
            vi ex; for (int j : {0, 1}) { int u = s.l[j]; for (int t = 0; t < deg[u]; t++) if (open[P[u][t]]) ex.push_back(P[u][t]); live[u] = 0; }
            if (ex.size() > 9) for (int t : ex) own[t] = -1, nd.push_back(t);
            else { int M = N++; s.M = M; deg[M] = ex.size(); for (size_t t = 0; t < ex.size(); t++) P[M][t] = ex[t], own[ex[t]] = M; if (ex.empty()) ev.iso.push_back(M), base++; else live[M] = 1, add.push_back(M); }
            ev.st.push_back(s);
        }
        for (int x : A) act[x] = 0; for (int o : touched) hit[o] = used[o] = 0; dum.swap(nd);
        size_t q = 0; for (int x : L) if (live[x]) L[q++] = x; L.resize(q); L.insert(L.end(), add.begin(), add.end());
    }
    for (int r = (int)E.size() - 1; r >= 0; r--) {
        Ev &ev = E[r]; int k = ev.k; for (int x : ev.iso) sel[x] = 1;
        for (size_t i = 0; i < ev.cen.size(); i++) {
            int x = ev.cen[i], c = 0; for (int j = 0; j < k; j++) { int o = ev.off[i * k + j]; bool of = o >= 0 && !sel[o]; perm[P[x][j]] = of; c += of; }
            if (c == k) { sel[x] = 1; bonus++; for (int j = 0; j < k; j++) perm[P[x][j]] = 0; }
        }
        for (Star &s : ev.st) {
            if (k == 1 || s.M < 0) { sel[s.w] = 1; continue; }
            int u = s.l[0], v = s.l[1]; if (sel[s.M]) { sel[u] = sel[v] = 1; continue; }
            int cu = 0, cv = 0, pu = -1, pv = -1; auto cnt = [&](int x, int &c, int &p) { for (int j = 0; j < deg[x]; j++) { int t = P[x][j]; if (own[mate[t]] == s.w && p < 0 && !perm[t]) p = t; else c += perm[t]; } };
            cnt(u, cu, pu); cnt(v, cv, pv); auto clr = [&](int x) { for (int j = 0; j < deg[x]; j++) perm[P[x][j]] = 0; };
            if (k > 2) { clr(u); clr(v); sel[s.w] = 1; }
            else if (cu == deg[u] - 1) { sel[u] = 1; clr(u); perm[pv] = 1; }
            else if (cv == deg[v] - 1) { sel[v] = 1; clr(v); perm[pu] = 1; }
            else sel[s.w] = 1;
        }
    }
    long tot = 0, bad = 0; for (long i = 0; i < n; i++) tot += sel[i]; for (long s = 0; s < m; s++) if (s < mate[s] && sel[s / d] && sel[mate[s] / d]) bad++;
    printf("SIM d=%d n=%ld rounds=%zu: base %.6f bonus %.6f, selected %.6f, conflicting edges %ld (loops and short cycles)\n", d, n, E.size(), double(base) / n, double(bonus) / n, double(tot) / n, bad);
}
