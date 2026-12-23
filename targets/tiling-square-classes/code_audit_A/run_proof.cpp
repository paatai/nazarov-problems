// Curated by Paata Ivanisvili
// Hostile audit A: the constructive content of Theorem A, executed with explicit tiles.
//
// For given odd m and R the program starts with the empty strip of R rows (row j begins at index 2j-1) and places straight
// polyiamonds one after the other, following the scheme of the proof (Steps 1-3 of Section 7), until all rows end at the same
// index M, M = c (mod m).  The result is a tiling of the trapezoid D(R,L), 2(L+R) = M.
//   * Every tile is generated from the geometry (m consecutive cells of a horizontal row or of a tilted row of the lattice),
//     not from the rules (F2).  It is accepted only if in every row it touches it continues the filled part without gap.
//   * With option "cells" all covered cells are marked in a bit array, and it is checked that no cell is covered twice and that
//     exactly the cells of D(R,L) are covered.
// The commutation needed in the group of Section 6 is done by the short argument of the audit: a charge can jump by m not only
// over zeros or twos but also over the patterns (2,...,2,1,0,...,0) and (0,...,0,1,2,...,2).
//
// usage: run_proof m R c [cells]
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int m, k;
static ll R;
static vector<int> d;          // differences d_0..d_R (mod m)
static vector<ll> v;           // v[1..R]: next free index of the row
static ll cnt[5];              // number of tiles: 0 = horizontal, 1..4 = tilted
static bool cells = false;
static vector<vector<unsigned long long>> bitsv;
static ll maxpos = 0;          // largest position used by the group part (size of the window)
static ll Z = 0;               // positions 2..Z are zero except for the letters in use

[[noreturn]] static void die(const char *s) { fprintf(stderr, "FAILED: %s\n", s); exit(1); }
static inline int md(ll x) { x %= m; return (int)(x < 0 ? x + m : x); }

static void mark(ll j, ll i) {
    if (!cells) return;
    auto &b = bitsv[j];
    size_t w = (size_t)(i >> 6);
    if (b.size() <= w) b.resize(w + 1 + b.size() / 2, 0);
    unsigned long long f = 1ULL << (i & 63);
    if (b[w] & f) die("cell covered twice");
    b[w] |= f;
}
static void horizontal(ll j) {
    for (int s = 0; s < m; s++) mark(j, v[j] + s);
    v[j] += m;
    cnt[0]++;
}
// tilted tile: m consecutive cells of a tilted row, starting with the cell (j,i).
// dir = 0: direction "\" : (j,i) -> (j,i+1) for odd i, (j,i) -> (j+1,i+1) for even i (the base of an up cell)
// dir = 1: direction "/" : (j,i) -> (j,i-1) for odd i, (j,i) -> (j+1,i+1) for even i
static void tile_cells(int type, ll r, ll a, ll *cj, ll *ci) {
    ll j = r, i;
    int dir;
    if (type == 1) { dir = 0; i = a; }
    else if (type == 2) { dir = 0; i = a + 1; }
    else if (type == 3) { dir = 1; i = a; }
    else { dir = 1; i = a + 1; }
    for (int s = 0; s < m; s++) {
        cj[s] = j; ci[s] = i;
        if (i % 2 == 0) { j++; i++; }
        else i += (dir == 0 ? 1 : -1);
    }
}
static void place(int type, ll p) {           // a move at p in the sense of Section 5: rows p+1..p+k+1
    if (p < 0 || p + k + 1 > R) die("move outside the strip");
    ll cj[64], ci[64];
    // try the smallest parameter a of the right parity such that the tile fits after horizontal tiles have been added
    int need = (type <= 2) ? 1 : 0;           // parity of a
    // first cell index of the tile in each of its rows, relative to a (computed from the geometry with a sample value of a)
    ll a0 = 1000 * m + need; if ((a0 & 1) != need) a0++;
    tile_cells(type, p + 1, a0, cj, ci);
    ll lo[32], hi[32];
    for (int t = 0; t <= k; t++) { lo[t] = LLONG_MAX; hi[t] = LLONG_MIN; }
    for (int s = 0; s < m; s++) { ll t = cj[s] - (p + 1); if (t < 0 || t > k) die("tile leaves its k+1 rows"); lo[t] = min(lo[t], ci[s]); hi[t] = max(hi[t], ci[s]); }
    ll A = LLONG_MIN;
    for (int t = 0; t <= k; t++) A = max(A, v[p + 1 + t] - (lo[t] - a0));
    for (int t = 0; t <= k; t++) if (md(v[p + 1 + t] - (lo[t] - a0) - A) != 0) die("illegal move");
    if ((((A % 2) + 2) % 2) != need) A += m;
    tile_cells(type, p + 1, A, cj, ci);
    for (int t = 0; t <= k; t++) while (v[p + 1 + t] < A + (lo[t] - a0)) horizontal(p + 1 + t);
    int c = 0;
    for (int t = 0; t <= k; t++) {
        ll L = A + lo[t] - a0, H = A + hi[t] - a0;
        if (v[p + 1 + t] != L) die("gap");
        c += (int)(H - L + 1);
        v[p + 1 + t] = H + 1;
    }
    if (c != m) die("tile is not contiguous in its rows");
    for (int s = 0; s < m; s++) mark(cj[s], ci[s]);
    cnt[type]++;
    for (ll q = p; q <= p + k + 1; q++) {      // recompute the differences from the rows
        ll x = (q == 0) ? 0 : v[q], y = (q == R) ? 0 : v[q + 1];
        d[q] = md(y - x);
    }
}
// block move: add t at p and -t at p+m; the positions between are a catalyst
static void blk(ll p, ll t) {
    if (p < 0 || p + m > R) die("block move outside");
    int kind = -1;
    auto rng = [&](ll a, ll b, int val) { for (ll q = a; q <= b; q++) if (d[q] != val) return false; return true; };
    if (rng(p + 1, p + 2 * k, 0)) kind = 0;
    else if (rng(p + 1, p + 2 * k, 2 % m)) kind = 1;
    else if (rng(p + 1, p + k - 1, 2 % m) && d[p + k] == 1 && rng(p + k + 1, p + 2 * k, 0)) kind = 2;
    else if (rng(p + 1, p + k, 0) && d[p + k + 1] == 1 && rng(p + k + 2, p + 2 * k, 2 % m)) kind = 3;
    else die("no catalyst");
    int s = md(t * (k + 1)), e0 = d[p], e1 = d[p + m];
    for (int i = 0; i < s; i++) {
        if (kind == 0) { place(3, p + k); place(4, p); }
        else if (kind == 1) { place(1, p); place(2, p + k); }
        else if (kind == 2) { place(3, p + k); place(1, p); }
        else { place(2, p + k); place(4, p); }
    }
    if (d[p] != md(e0 + t) || d[p + m] != md(e1 - t)) die("block move gives a wrong result");
}
static void slide(ll x, ll y, int val) {       // move the charge val from x to y over zeros
    maxpos = max(maxpos, max(x, y));
    if (y > Z && x > Z) die("window too small");
    if (md(x - y) != 0) die("slide: classes differ");
    if (val == 0) return;
    while (x < y) { blk(x, -val); x += m; }
    while (x > y) { blk(x - m, val); x -= m; }
}
static int sg(int x) { x = md(x); return x > k ? x - m : x; }

// Exchange of neighbouring letters.  b is a position of class p, H = p+k+1.
// before: u = +1 or -1 at b+k+1 and t at b+m; zeros at b..b+k (for u=+1) and at all other positions up to b+(k+4)m.
// after:  u=+1: t at b,  +1 at b+k+1;    u=-1: t at b+m, -1 at b+m+k+1.
static void swap_plus(ll b, int t) {
    ll Q = b + m;
    maxpos = max(maxpos, Q + k + 1 + (ll)k * m);
    place(3, b);                               // +1 at b, b+1 ; -1 at b+k+1
    // W' = (1,2,...,2) at Q+k+1..Q+2k and its inverse to the right
    for (int j = 1; j <= k; j++) {
        for (int i = 1; i < j; i++) {          // shift the inverse letters i = 1..j-1 one step to the right, the last one first
            ll x = Q + k + i + (ll)(j - i) * m;
            slide(x, x + m, d[x]);
        }
        blk(Q + k + j, j == 1 ? 1 : 2);
    }
    blk(Q, -t);                                // t passes W' to the right
    blk(b + k + 1, 1);                         // cancel H^{-1} H
    slide(b + 1, Q + 1, 1);
    for (int i = 1; i <= k - 1; i++) place(3, Q + i);   // (1,0,..,0,2,..,2) -> (2,..,2,1,0,..,0)
    blk(Q, t);                                 // t passes W to the left
    for (int q = k - 1; q >= 1; q--) {         // W T'^{-1} -> single letter
        int j = q + 1;
        slide(Q + q + 1, Q + q + 1 + m, 1);
        slide(Q + q, Q + q + m, 1);
        ll x = Q + k + j + (ll)(k - j + 1) * m;
        slide(x, Q + q + k + 1 + m, d[x]);
        ll P = Q + q + m;
        place(4, P - k);
        blk(P - k, -2);
    }
    blk(b, t);                                 // t from Q to b
    blk(b, -1);                                // 1 from b to Q
    place(4, Q - k);                           // +2 at b+k+1
    slide(Q + k + 1 + (ll)k * m, b + k + 1, md(-1));
    if (d[b] != md(t) || d[b + k + 1] != 1) die("swap_plus");
}
static void swap_minus(ll b, int t) {
    ll Q = b + m, Q1 = Q + m;
    maxpos = max(maxpos, Q1 + (ll)(k + 2) * m);
    if (md(t - 1) != 0) blk(Q, -(t - 1));      // 1 at Q, t-1 at Q1
    place(4, Q - k);                           // H: -1 -> +1 at b+k+1 ; -1 at Q+1
    ll far = Q1 + (ll)(k + 2) * m;
    // t at Q1 , -1 of class p far to the right
    blk(Q1, 1);
    slide(Q1 + m, far, md(-1));
    // [p+1:1] T' at Q1+1, Q1+k+2..Q1+2k and the inverse letters to the right
    blk(Q1 + 1, 1);
    ll e1 = Q1 + 1 + m;                        // position of the letter -1 of class p+1
    vector<ll> inv(k + 1, 0);
    for (int j = 2; j <= k; j++) {
        // make room: shift the letter of class p+1 and the inverse letters i<j to the right
        slide(e1, e1 + m, md(-1)); e1 += m;
        for (int i = 2; i < j; i++) { slide(inv[i], inv[i] + m, d[inv[i]]); inv[i] += m; }
        blk(Q1 + k + j, 2);
        inv[j] = Q1 + k + j + m;
    }
    for (int i = 1; i <= k - 1; i++) place(3, Q1 + i);
    blk(Q1, -t);                               // t passes W to the right, now at Q1+m
    slide(Q + 1, Q1 + 1, md(-1));              // cancel one unit of class p+1
    for (int i = 1; i <= k - 1; i++) place(4, Q1 + i - k);   // T' at Q+k+2..Q+2k
    slide(b + k + 1, Q + k + 1, 1);
    blk(Q1, t);
    blk(Q, t);                                 // t passes W' to the left, now at Q
    for (int j = k; j >= 2; j--) slide(inv[j], Q + k + j, md(-2));
    // now: t at Q, +1 at Q+k+1, -1 (class p+1) at e1, -1 (class p) at far
    ll y = far; while (y - m > e1) { slide(y, y - m, md(-1)); y -= m; }
    place(3, y);                               // class p cancelled, +1 at y+1, -2 at y+k+1
    slide(y + 1, e1, 1);
    slide(y + k + 1, Q + k + 1, md(-2));
    if (d[Q] != md(t) || d[Q + k + 1] != md(-1)) die("swap_minus");
}
// classes: x_j = class (k+1) j
static int cl(int j) { return md((ll)(k + 1) * j); }
static ll at_least(ll lo, int c) { return lo + md(c - lo); }

// storage: a at 0 (class x_0), B at S = k+1 (class x_1).  Add the letter that sits at position y0 > S (all other positions up to Z zero)
static void absorb(ll y0) {
    const ll S = k + 1;
    int al = sg(d[y0]);
    if (al == 0) return;
    int j = md(2 * (y0 % m));                  // g_c = x_{2c}
    if (j >= 2) j -= m;
    ll y = at_least(S + 1, (int)(y0 % m));
    slide(y0, y, md(al));
    ll far = 0; int be = 0;                    // word: x_j^al at y,  x_{j+1}^be at far
    while (j < 0) {
        // word x_j^al x_{j+1}^P x_{j+2}^N
        ll b = y + k + 1, Q = b + m;
        ll F = at_least(b + (ll)(k + 6) * m, cl(j + 2));
        int P = be, N = 0;
        if (P) slide(far, Q, md(P));           // P waits at Q
        al = sg(al);
        while (al != 0) {
            int u = al > 0 ? 1 : -1;
            slide(y, y + m, md(u)); al -= u;
            if (u > 0) {
                place(4, y + m - k);           // +2 at b, -1 at b+k+1
                if (md(P) != 0) { swap_minus(b, md(P)); blk(b, P); slide(Q + k + 1, F, md(-1)); }
                else slide(b + k + 1, F, md(-1));
                N -= 1; P += 2;
            } else {
                place(3, y + m);               // +1 at b+k+1, -2 at Q
                P -= 2;
                if (md(P) != 0) swap_plus(b, md(P));
                slide(b + k + 1, F, 1);
                N += 1;
            }
            if (al != 0 && md(P) != 0) slide(b, Q, md(P));
        }
        al = sg(P); be = sg(N); far = F;
        if (al == 0) { // continue with x_{j+2}
            if (be == 0) return;
            j += 2; al = be; be = 0;
            y = at_least(S + 1, cl(j)); slide(far, y, md(al));
        } else {
            j += 1; y = b;
            while (y - m > S) { slide(y, y - m, md(al)); y -= m; }
        }
    }
    if (j == 1) { slide(y, S, md(al)); return; }
    // word:  x_1^B (at S)  x_0^al (at y)  x_1^be (at far)
    int B = sg(d[S]);
    ll F = at_least((ll)(k + 7) * m, cl(1));
    if (be) { slide(far, F, md(be)); }
    ll y2 = 2 * m; slide(y, y2, md(al));
    while (B != 0) {
        int u = B > 0 ? 1 : -1;
        slide(S, S + m, md(u)); B -= u;
        if (u > 0) { swap_plus(m, md(al)); slide(S + m, F, 1); if (B != 0) slide(m, 2 * m, md(al)); else y2 = m; }
        else { swap_minus(m, md(al)); slide(S + 2 * m, F, md(-1)); }
    }
    slide(y2, 0, md(al));
    if (d[F] != 0) slide(F, S, d[F]);
}

int main(int argc, char **argv) {
    if (argc < 4) return 2;
    m = atoi(argv[1]); R = atoll(argv[2]); int c = md(atoll(argv[3])); cells = argc > 4;
    k = (m - 1) / 2;
    if (md(R * c - R * R) != 0) die("R c != R^2 mod m");
    v.assign(R + 2, 0); d.assign(R + 1, 0);
    if (cells) bitsv.assign(R + 2, {});
    for (ll j = 1; j <= R; j++) v[j] = 2 * j - 1;
    for (ll q = 0; q <= R; q++) d[q] = md((q == R ? 0 : v[q + 1]) - (q == 0 ? 0 : v[q]));
    // Step 1: zeros at 1..l0
    ll l0 = (R - 1) / m, n = (R - 1) / m;
    for (ll s = 1; s <= l0; s++) { ll ns = n - s + 1; for (ll i = 0; i < ns; i++) blk(s + i * m, -2); }
    for (ll s = 1; s <= l0; s++) if (d[s] != 0) die("Step 1");
    ll tiles1 = cnt[1] + cnt[2] + cnt[3] + cnt[4];
    // Step 2: sweep
    Z = l0;
    for (ll q = l0; q < R; q++) {
        int e = d[q + 1];
        if (e) {
            ll x = q + 1; while (x - m > k + 1) { blk(x - m, e); x -= m; }
            absorb(x);
        }
        for (ll z = 1; z <= l0; z++) if (z != k + 1 && d[z] != 0) die("Step 2: window not clean");
        if (d[q + 1] != 0) die("Step 2");
    }
    for (ll q = 1; q <= R; q++) if (q != k + 1 && d[q] != 0) die("end of Step 2");
    // Step 3
    if (c != 0) {
        ll y = at_least(k + 2, (int)(R % m));
        ll far = y + (ll)((l0 - y) / m) * m;    // in the window
        blk(far, c); { ll x = far + m; while (x < R) { blk(x, c); x += m; } }
        ll x = far; while (x - m > k + 1) { blk(x - m, c); x -= m; }
        absorb(x);
    }
    for (ll q = 1; q < R; q++) if (d[q] != 0) die("Step 3: not constant");
    ll M = 0; for (ll j = 1; j <= R; j++) { if (md(v[j]) != c) die("wrong constant"); M = max(M, v[j]); }
    if (M & 1) M += m;
    while (M / 2 - R < 1) M += 2 * m;
    for (ll j = 1; j <= R; j++) while (v[j] < M) horizontal(j);
    ll L = M / 2 - R, tiles = cnt[0] + cnt[1] + cnt[2] + cnt[3] + cnt[4];
    if (tiles * m != R * (R + 2 * L)) die("area");
    if (cells) {
        for (ll j = 1; j <= R; j++) {
            auto &b = bitsv[j]; ll tot = 0;
            for (size_t w = 0; w < b.size(); w++) tot += __builtin_popcountll(b[w]);
            if (tot != M - (2 * j - 1)) die("cell count");
            for (ll i : {2 * j - 1, M - 1}) if (!((b[i >> 6] >> (i & 63)) & 1)) die("end cell");
            for (ll i = 0; i < 2 * j - 1; i++) if ((b[i >> 6] >> (i & 63)) & 1) die("cell outside");
            for (ll i = M; i < (ll)b.size() * 64; i++) if ((b[i >> 6] >> (i & 63)) & 1) die("cell outside");
        }
    }
    printf("m=%d R=%lld c=%d: OK, D(%lld,%lld) tiled by %lld tiles (tilted: %lld in Step 1, %lld in all; types %lld %lld %lld %lld), window used %lld of %lld%s\n",
           m, R, c, R, L, tiles, tiles1, tiles - cnt[0], cnt[1], cnt[2], cnt[3], cnt[4], maxpos, l0, cells ? ", every cell checked" : "");
    return 0;
}
