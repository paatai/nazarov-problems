// Curated by Paata Ivanisvili
// Hostile audit A: exact search for tilings of the trapezoid D(R,L) or of the triangle T_N by congruent copies of the
// trapezoid D(q,p) (legs q, parallel sides p and p+q, angles 60, 120 degrees; D(1,k) is the straight polyiamond P_{2k+1}).
// Depth first search over the first empty cell with a table of failed states, so a negative answer is exhaustive.
//      usage: reptile_search q p D R L [maxstates] | reptile_search q p T N [maxstates]     (a tiling is verified and counted)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <set>
#include <unordered_set>
typedef unsigned long long u64;
typedef std::array<int, 3> C;                  // (x,y,s): lattice position and s = 0 (up) or 1 (down)
static const int W = 6;                        // mask words
struct Key { int pos; u64 w[W]; bool operator==(const Key &o) const { return pos == o.pos && !memcmp(w, o.w, sizeof w); } };
struct H { size_t operator()(const Key &k) const { u64 h = 1469598103934665603ULL ^ (u64)k.pos * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < W; i++) { h ^= k.w[i]; h *= 0xff51afd7ed558ccdULL; h ^= h >> 32; } return (size_t)h; } };
// up cell (x,y): vertices (x,y),(x+1,y),(x,y+1);  down cell (x,y): vertices (x+1,y),(x,y+1),(x+1,y+1)  in the lattice basis e1, e2 (60 degrees)
static C rot(const C &c) {                     // rotation by 60 degrees: (a,b) -> (-b,a+b); applied to three times the centroid
    int cx = 3 * c[0] + (c[2] ? 2 : 1), cy = 3 * c[1] + (c[2] ? 2 : 1), nx = -cy, ny = cx + cy;
    int s = ((nx % 3) + 3) % 3 == 1 ? 0 : 1, o = s ? 2 : 1;
    return C{ (nx - o) / 3, (ny - o) / 3, s };
}
static std::vector<C> trap(int R, int L) {     // long side R+L at the bottom
    std::vector<C> v;
    for (int y = 0; y < R; y++) for (int x = 0; x + y < R + L; x++) { v.push_back(C{ x, y, 0 }); if (x + y < R + L - 1) v.push_back(C{ x, y, 1 }); }
    return v;
}
static std::vector<C> norm(std::vector<C> v) {
    int mx = 1 << 30, my = 1 << 30; for (auto &c : v) { mx = std::min(mx, c[0]); my = std::min(my, c[1]); }
    for (auto &c : v) { c[0] -= mx; c[1] -= my; } std::sort(v.begin(), v.end()); return v;
}
static std::vector<C> cells; static std::vector<std::vector<std::vector<int>>> pl;
static std::unordered_set<Key, H> bad; static size_t cap; static bool stopped = false;
static std::vector<const std::vector<int> *> sol; static u64 nodes = 0;
static bool dfs(Key k) {
    int n = (int)cells.size();
    while (k.pos < n && (k.w[0] & 1)) { int z = 1; while (z < 63 && ((k.w[0] >> z) & 1)) z++; if (k.pos + z > n) z = n - k.pos; k.pos += z; for (int i = 0; i < W; i++) k.w[i] = (k.w[i] >> z) | (i + 1 < W ? k.w[i + 1] << (64 - z) : 0); }
    if (k.pos >= n) return true;
    if (bad.count(k)) return false;
    nodes++;
    for (auto &t : pl[k.pos]) {
        bool ok = true; for (int d : t) if ((k.w[d >> 6] >> (d & 63)) & 1) { ok = false; break; }
        if (!ok) continue;
        Key q = k; for (int d : t) q.w[d >> 6] |= 1ULL << (d & 63);
        sol.push_back(&t); if (dfs(q)) return true; sol.pop_back(); if (stopped) return false;
    }
    if (bad.size() >= cap) { stopped = true; return false; }
    bad.insert(k); return false;
}
int main(int argc, char **argv) {
    int q = atoi(argv[1]), p = atoi(argv[2]); bool tri = argv[3][0] == 'T'; int R = atoi(argv[4]), L = tri ? 0 : atoi(argv[5]);
    int na = tri ? 5 : 6; cap = argc > na ? (size_t)atoll(argv[na]) : 20000000;
    int A = R * (R + 2 * L), a = q * (q + 2 * p);
    if (tri) printf("tile D(%d,%d), triangle T_%d: ", q, p, R); else printf("tile D(%d,%d), trapezoid D(%d,%d): ", q, p, R, L);
    if (A % a) { printf("area %d not divisible by %d\n", A, a); return 0; }
    cells = trap(R, L);                         // L = 0: the triangle of side R
    std::sort(cells.begin(), cells.end(), [&](const C &u, const C &v) { int ku = 2 * u[0] + u[1] + u[2], kv = 2 * v[0] + v[1] + v[2]; return ku != kv ? ku < kv : u[1] < v[1]; });
    std::map<C, int> id; for (int i = 0; i < (int)cells.size(); i++) id[cells[i]] = i;
    std::set<std::vector<C>> shapes; std::vector<C> t = trap(q, p);
    for (int r = 0; r < 6; r++) { shapes.insert(norm(t)); for (auto &c : t) c = rot(c); }
    pl.resize(cells.size()); int span = 0;
    for (auto &s : shapes) for (int y = 0; y < R; y++) for (int x = 0; x < R + L; x++) {
        std::vector<int> v; bool ok = true;
        for (auto &c : s) { auto it = id.find(C{ c[0] + x, c[1] + y, c[2] }); if (it == id.end()) { ok = false; break; } v.push_back(it->second); }
        if (!ok) continue;
        std::sort(v.begin(), v.end()); int b = v[0]; for (int &d : v) d -= b; span = std::max(span, v.back()); pl[b].push_back(v);
    }
    if (span >= 64 * W) { printf("window too small (%d)\n", span); return 1; }
    Key k; k.pos = 0; memset(k.w, 0, sizeof k.w);
    bool ok = dfs(k);
    if (ok) {                                   // independent recount of the tiling found
        std::vector<int> used(cells.size(), 0); size_t pos = 0;
        for (auto *t : sol) { while (used[pos]) pos++; for (int d : *t) used[pos + d]++; }
        bool good = true; for (int u : used) good = good && u == 1;
        printf("TILED by %zu copies, every cell covered once: %s (%zu failed states)\n", sol.size(), good ? "yes" : "NO", bad.size());
        if (getenv("SHOW")) { std::vector<int> lab(cells.size(), -1); pos = 0; int n = 0; for (auto *t : sol) { while (lab[pos] >= 0) pos++; for (int d : *t) lab[pos + d] = n; n++; }
            for (int y = R - 1; y >= 0; y--) { for (int x = 0; x + y < R + L; x++) { printf(" %d", lab[id[C{ x, y, 0 }]]); if (x + y < R + L - 1) printf(" %d", lab[id[C{ x, y, 1 }]]); } printf("\n"); } }
    } else printf(stopped ? "search stopped (%zu states)\n" : "NO tiling (exhaustive, %zu failed states)\n", bad.size());
}
