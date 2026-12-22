// Curated by Paata Ivanisvili
// Audit A5: Lemma 4.1 of constructor_A_part5.md and the recovery step (iii) of Lemma 4.2, by complete enumeration (own program).
// Random open/closed configuration in a box Q of Z^2 or Z^3, random link set L (1 or 2 pairs, sometimes {x,x}).
// If the longest open filling r of L is unique, look for places of r exactly as in the definition of Section 4: a step (u,v) of r and a set U,
//   kind A: U = one of the rooms U_eps(u,v) of Section 5.1 (20 sites);
//   kind B: U = a random set near the step with at least two longest passages.
// Sites next to U may be open, if they are not in V(r) (the surgery closes them). One to three places with disjoint closed neighbourhoods.
// Check: (1) the longest open fillings after the surgeries are exactly r with every chosen step replaced by a longest passage;
//        (2) the steps that belong to some but not to all longest fillings lie in the sets U u {u,v}, and every place has one.
// usage: surgery_check d kind trials seed p [control] [plant]
// plant > 0: the strands are random self-avoiding paths with at most plant steps, whose sites are opened (longer strands, so several places at once); larger box.
// control = 1: the surgery does not close the open sites beside U; control = 2: U has contact with a further site of V(r), which stays open.
// The two controls violate the definition; they must produce failures, otherwise the test would have no power.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <random>
#include <set>
#include <vector>
using namespace std;
typedef vector<int> VI;
int d, S[3], n;
vector<VI> nb;            // neighbours in Q
vector<char> inner;       // all 2d neighbours in Q
int id(const int *x) { return x[0] + S[0] * (x[1] + S[1] * x[2]); }
void co(int i, int *x) { x[0] = i % S[0]; x[1] = (i / S[0]) % S[1]; x[2] = i / (S[0] * S[1]); }
struct Fill { int best; set<VI> all; bool ok; };
const long LIMIT = 4000000;
Fill fillings(const vector<char> &open, const vector<pair<int, int>> &L) {
    Fill F; F.best = -1; F.ok = true; long steps = 0;
    vector<char> used(n, 0);
    for (auto &l : L) { used[l.first] = used[l.second] = 1; if (!open[l.first] || !open[l.second]) return F; }
    VI cur; int size = 0;
    function<void(size_t)> start; function<void(size_t, int)> go;
    go = [&](size_t i, int z) {
        if (++steps > LIMIT) { F.ok = false; return; }
        if (z == L[i].second) { cur.push_back(-1); start(i + 1); cur.pop_back(); return; }
        for (int w : nb[z]) if (open[w] && (!used[w] || w == L[i].second)) {
            bool was = used[w]; used[w] = 1; cur.push_back(w); ++size;
            go(i, w);
            --size; cur.pop_back(); used[w] = was;
            if (!F.ok) return;
        }
    };
    start = [&](size_t i) {
        if (i == L.size()) {
            if (size > F.best) { F.best = size; F.all.clear(); }
            if (size == F.best) F.all.insert(cur);
            return;
        }
        cur.push_back(L[i].first); ++size; go(i, L[i].first); --size; cur.pop_back();
    };
    start(0);
    return F;
}
// passages from u to v through U with at least one site in U
void passages(int u, int v, const set<int> &U, vector<VI> &out) {
    set<int> used; VI cur;
    function<void(int)> go = [&](int z) {
        for (int w : nb[z]) {
            if (w == v && !cur.empty()) out.push_back(cur);
            if (U.count(w) && !used.count(w)) { used.insert(w); cur.push_back(w); go(w); cur.pop_back(); used.erase(w); }
        }
    };
    go(u);
}
struct Place { int u, v; set<int> U, N; vector<VI> longest; };
int main(int argc, char **argv) {
    d = atoi(argv[1]); char kind = argv[2][0]; long trials = atol(argv[3]); mt19937 g(atoi(argv[4])); double p = atof(argv[5]); int control = argc > 6 ? atoi(argv[6]) : 0, plant = argc > 7 ? atoi(argv[7]) : 0;
    if (d == 2) { S[0] = kind == 'A' ? 17 : 12; S[1] = kind == 'A' ? 10 : 8; S[2] = 1; } else { S[0] = kind == 'A' ? 9 : 7; S[1] = kind == 'A' ? 9 : 6; S[2] = kind == 'A' ? 5 : 5; }
    if (plant) { if (d == 2) { S[0] = kind == 'A' ? 21 : 16; S[1] = kind == 'A' ? 16 : 10; } else { S[0] = kind == 'A' ? 15 : 10; S[1] = kind == 'A' ? 15 : 7; S[2] = kind == 'A' ? 7 : 6; } }
    n = S[0] * S[1] * S[2]; nb.assign(n, VI()); inner.assign(n, 0);
    for (int i = 0; i < n; ++i) { int x[3]; co(i, x);
        for (int k = 0; k < d; ++k) for (int s = -1; s <= 1; s += 2) { int y[3] = {x[0], x[1], x[2]}; y[k] += s; if (y[k] >= 0 && y[k] < S[k]) nb[i].push_back(id(y)); }
        inner[i] = (int)nb[i].size() == 2 * d; }
    uniform_real_distribution<double> un(0, 1);
    long unique = 0, tested = 0, bad1 = 0, bad2 = 0, openbeside = 0, competitors = 0, skipped = 0; map<int, long> byplaces;
    for (long T = 0; T < trials; ++T) {
        vector<char> open(n); for (int i = 0; i < n; ++i) open[i] = un(g) < p;
        vector<pair<int, int>> L; vector<char> taken(n, 0); int links = 1 + g() % 2;
        for (int l = 0; l < links; ++l) {
            int z = g() % n; if ((!open[z] && !plant) || taken[z]) continue; int a = z, len = g() % (plant ? plant : 14), dir = plant ? g() % (2 * d) : 0; taken[z] = 1; if (plant) open[z] = 1;
            for (int k = 0; k < len; ++k) { if (plant) { int x[3]; co(z, x); if (g() % 4 == 0) dir = g() % (2 * d); x[dir / 2] += dir % 2 ? 1 : -1; if (x[dir / 2] < 0 || x[dir / 2] >= S[dir / 2] || taken[id(x)]) { dir = g() % (2 * d); continue; } z = id(x); taken[z] = 1; open[z] = 1; continue; } VI c; for (int w : nb[z]) if (open[w] && !taken[w]) c.push_back(w); if (c.empty()) break; z = c[g() % c.size()]; taken[z] = 1; }
            L.push_back({a, z});
        }
        if (L.empty()) continue;
        Fill F = fillings(open, L); if (!F.ok) { ++skipped; continue; } if (F.best < 0 || F.all.size() != 1) continue; ++unique;
        VI r = *F.all.begin(); vector<char> V(n, 0); for (int z : r) if (z >= 0) V[z] = 1;
        vector<pair<int, int>> st; for (size_t i = 0; i + 1 < r.size(); ++i) if (r[i] >= 0 && r[i + 1] >= 0) st.push_back({r[i], r[i + 1]});
        shuffle(st.begin(), st.end(), g); vector<Place> P;
        for (auto &e : st) {
            if (P.size() >= 3) break; int u = e.first, v = e.second, xu[3], xv[3]; co(u, xu); co(v, xv);
            vector<set<int>> cand;
            if (kind == 'A') {
                for (int k = 0; k < d; ++k) if (xu[k] == xv[k]) for (int s = -1; s <= 1; s += 2) {
                    set<int> U; bool in = true;
                    for (int a = -1; a <= 2 && in; ++a) for (int h = 1; h <= 6 && in; ++h) {
                        if ((a == -1 || a == 2) && h < 3) continue; int y[3]; for (int j = 0; j < 3; ++j) y[j] = xu[j] + a * (xv[j] - xu[j]); y[k] += s * h;
                        for (int j = 0; j < d; ++j) if (y[j] < 0 || y[j] >= S[j]) in = false; if (in) U.insert(id(y)); }
                    if (in && U.size() == 20) cand.push_back(U);
                }
            } else for (int rep = 0; rep < 12; ++rep) {
                set<int> U; VI q = {u, v}; double keep = 0.55 + 0.4 * un(g); size_t cap = 4 + g() % 11;
                for (size_t h = 0; h < q.size() && U.size() < cap; ++h) for (int w : nb[q[h]]) if (!V[w] && !U.count(w) && U.size() < cap && un(g) < keep) { U.insert(w); q.push_back(w); }
                cand.push_back(U);
            }
            for (auto &U : cand) {
                Place X; X.u = u; X.v = v; X.U = U; bool ok = !U.empty(); bool hu = false, hv = false, contact = false;
                for (int z : U) { if (!inner[z] || V[z]) ok = false; X.N.insert(z); for (int w : nb[z]) { X.N.insert(w); if (w == u) hu = true; else if (w == v) hv = true; else if (V[w]) contact = true; } }
                if (contact != (control == 2)) ok = false;
                if (!ok || !hu || !hv) continue;                                 // (4.1)
                vector<VI> pas; passages(u, v, U, pas); size_t top = 0; for (auto &q : pas) top = max(top, q.size());
                for (auto &q : pas) if (q.size() == top) X.longest.push_back(q);
                if (X.longest.size() < 2) continue;                              // (4.2)
                bool disjoint = true; for (auto &Y : P) for (int z : X.N) if (Y.N.count(z)) disjoint = false;
                if (disjoint) { P.push_back(X); break; }
            }
        }
        if (P.empty()) continue;
        vector<char> now = open; bool beside = false;
        for (auto &X : P) for (int z : X.N) if (z != X.u && z != X.v) { if (X.U.count(z)) now[z] = 1; else { if (now[z] && !V[z]) beside = true; if (!V[z] && control != 1) now[z] = 0; } }
        Fill G = fillings(now, L); if (!G.ok) { ++skipped; continue; }
        set<VI> want = {r}; int gain = 0;
        for (auto &X : P) { gain += X.longest[0].size(); set<VI> next;
            for (auto &w : want) for (auto q : X.longest) { VI z; for (size_t i = 0; i < w.size(); ++i) { z.push_back(w[i]); if (i + 1 < w.size()) {
                if (w[i] == X.u && w[i + 1] == X.v) z.insert(z.end(), q.begin(), q.end());
                if (w[i] == X.v && w[i + 1] == X.u) z.insert(z.end(), q.rbegin(), q.rend()); } } next.insert(z); }
            want = next; }
        ++tested; ++byplaces[P.size()]; if (beside) ++openbeside;
        if (G.best != F.best + gain || G.all != want) ++bad1;
        map<pair<int, int>, size_t> cnt; for (auto &w : G.all) for (size_t i = 0; i + 1 < w.size(); ++i) if (w[i] >= 0 && w[i + 1] >= 0) ++cnt[{min(w[i], w[i + 1]), max(w[i], w[i + 1])}];
        vector<char> seen(P.size(), 0); bool fine = true;
        for (auto &c : cnt) if (c.second < G.all.size()) { bool in = false; for (size_t a = 0; a < P.size(); ++a) { auto h = [&](int z) { return z == P[a].u || z == P[a].v || P[a].U.count(z); }; if (h(c.first.first) && h(c.first.second)) { in = true; seen[a] = 1; } } if (!in) fine = false; }
        for (char c : seen) if (!c) fine = false; if (!fine) ++bad2;
        long op = 0; for (int i = 0; i < n; ++i) if (open[i] && !V[i]) ++op; if (op > 0) ++competitors;
    }
    if (control) printf("CONTROL %d, ", control);
    printf("d=%d kind=%c p=%.2f: unique longest filling %ld, tested %ld (places:", d, kind, p, unique, tested); for (auto &b : byplaces) printf(" %d:%ld", b.first, b.second);
    printf("), open sites beside U in %ld, enumeration limit reached %ld; failures: fillings %ld, recovery %ld\n", openbeside, skipped, bad1, bad2);
}
