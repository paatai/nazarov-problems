/* Window model for the diagonal staircase packing.
   Strands: site (x,y) lies on diagonal c = x - y + p; strand index floor(c/2).
   Path edges of the packing: a site with c even is joined to (x+1,y) and (x,y-1); a site with c odd
   is joined to (x-1,y) and (x,y+1) (consecutive steps right, up, right, up, ... along each strand).
   Window W = [0,s-1]^2. Ports: path edges leaving W. Outside of W the strands crossing W are joined
   serpentine-wise: consecutive strands j, j+1 are linked at their NE ports if j = q (mod 2) and at
   their SW ports otherwise; the remaining free port of the first strand goes to START, that of the
   last strand to END.
   Counts, among subsets F of the grid edges inside W:
     (a) "local": F acyclic with every site having its packing degree (2 - #ports at the site);
     (b) "global": F such that F + links + START/END edges is a Hamiltonian path START..END.
   Both counts include the packing itself; a re-linkage exists iff (b) >= 2.
   usage: window_model smin smax [limit] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXS 40
#define MAXV (MAXS*MAXS+2)
static int s, p, q, V, START, END;
static int req[MAXV], deg[MAXV], par[MAXV], rnk[MAXV], ust[8*MAXV], usp;
static long long cnt_local, cnt_global, limit;
static int global_mode;
static int nfixed_edges;
static int need_edges, chosen;
static int cur[4*MAXV][2], ncur, wit[4*MAXV][2], nwit, have_wit;

static int fd(int v) { while (par[v] != v) v = par[v]; return v; }
static int un(int a, int b) { a = fd(a); b = fd(b); if (a == b) return 0; if (rnk[a] < rnk[b]) { int t = a; a = b; b = t; }
    ust[usp++] = b; ust[usp++] = (rnk[a] == rnk[b]) ? a : -1; par[b] = a; if (rnk[a] == rnk[b]) rnk[a]++; return 1; }
static void undo(void) { int a = ust[--usp], b = ust[--usp]; if (a >= 0) rnk[a]--; par[b] = b; }

static int diag(int x, int y) { return x - y + p; }
static int strand(int x, int y) { int c = diag(x, y); return (c >= 0) ? c / 2 : -((-c + 1) / 2); }
static void pnbrs(int x, int y, int nx[2], int ny[2]) {
    if ((diag(x, y) % 2 + 2) % 2 == 0) { nx[0] = x + 1; ny[0] = y; nx[1] = x; ny[1] = y - 1; }
    else { nx[0] = x - 1; ny[0] = y; nx[1] = x; ny[1] = y + 1; }
}
static int inW(int x, int y) { return x >= 0 && y >= 0 && x < s && y < s; }
static int isP(int a, int b) { int nx[2], ny[2]; pnbrs(a % s, a / s, nx, ny);
    for (int i = 0; i < 2; i++) if (inW(nx[i], ny[i]) && ny[i] * s + nx[i] == b) return 1; return 0; }

static int orig_is_cur(void) {
    for (int i = 0; i < ncur; i++) if (!isP(cur[i][0], cur[i][1])) return 0;
    return 1;
}

static void dfs(int v) {
    if (global_mode ? (cnt_global >= limit) : (cnt_local >= limit)) return;
    if (v == s * s) {
        if (chosen != need_edges) return;
        if (global_mode) {
            /* all W degrees are exact (checked at closing); START/END have degree 1 by construction;
               acyclic + edge count => spanning tree => Hamiltonian path */
            cnt_global++;
            if (!orig_is_cur() && !have_wit) { have_wit = 1; nwit = ncur; memcpy(wit, cur, sizeof(int) * 2 * ncur); }
        } else cnt_local++;
        return;
    }
    int x = v % s, y = v / s, cand[2], nc = 0;
    if (x + 1 < s) cand[nc++] = v + 1;
    if (y + 1 < s) cand[nc++] = v + s;
    for (int mask = 0; mask < (1 << nc); mask++) {
        int ok = 1, used[2] = {0, 0};
        for (int c = 0; c < nc; c++) if (mask >> c & 1) {
            int u = cand[c];
            if (deg[v] >= req[v] || deg[u] >= req[u]) { ok = 0; break; }
            if (!un(v, u)) { ok = 0; break; }
            used[c] = 1; deg[v]++; deg[u]++; chosen++;
            cur[ncur][0] = v; cur[ncur][1] = u; ncur++;
        }
        if (ok && deg[v] == req[v]) dfs(v + 1);
        for (int c = nc - 1; c >= 0; c--) if (used[c]) { ncur--; deg[v]--; deg[cand[c]]--; chosen--; undo(); }
    }
}

static void run(int mode) {
    global_mode = mode;
    V = s * s + 2; START = s * s; END = s * s + 1;
    for (int v = 0; v < V; v++) { par[v] = v; rnk[v] = 0; deg[v] = 0; }
    usp = 0;
    /* required internal degrees and ports */
    int jmin = 1 << 30, jmax = -(1 << 30);
    for (int y = 0; y < s; y++) for (int x = 0; x < s; x++) {
        int j = strand(x, y); if (j < jmin) jmin = j; if (j > jmax) jmax = j;
        int nx[2], ny[2]; pnbrs(x, y, nx, ny);
        int ports = 0; for (int i = 0; i < 2; i++) if (!inW(nx[i], ny[i])) ports++;
        req[y * s + x] = 2 - ports;
    }
    int internalP = 0;
    for (int y = 0; y < s; y++) for (int x = 0; x < s; x++) { int nx[2], ny[2]; pnbrs(x, y, nx, ny);
        for (int i = 0; i < 2; i++) if (inW(nx[i], ny[i])) internalP++; }
    internalP /= 2;
    need_edges = internalP;
    if (mode) {
        /* ports of each strand: SW port = the site whose packing neighbour (x,y-1) or (x-1,y) is outside;
           NE port = site whose neighbour (x+1,y) or (x,y+1) is outside. */
        static int swp[4 * MAXS + 8], nep[4 * MAXS + 8];
        int off = -jmin;
        for (int j = jmin; j <= jmax; j++) swp[j + off] = nep[j + off] = -1;
        for (int y = 0; y < s; y++) for (int x = 0; x < s; x++) {
            int nx[2], ny[2]; pnbrs(x, y, nx, ny); int j = strand(x, y);
            for (int i = 0; i < 2; i++) if (!inW(nx[i], ny[i])) {
                if (nx[i] < x || ny[i] < y) swp[j + off] = y * s + x; else nep[j + off] = y * s + x;
            }
        }
        /* links */
        for (int j = jmin; j < jmax; j++) {
            int a, b;
            if (((j % 2) + 2) % 2 == q) { a = nep[j + off]; b = nep[j + 1 + off]; }
            else { a = swp[j + off]; b = swp[j + 1 + off]; }
            if (a < 0 || b < 0) { fprintf(stderr, "missing port\n"); exit(1); }
            if (!un(a, b)) { fprintf(stderr, "link cycle?\n"); exit(1); }
        }
        /* free ports of first and last strand */
        int a0 = (((jmin % 2) + 2) % 2 == q) ? swp[jmin + off] : nep[jmin + off];
        int b0 = (((jmax - 1) % 2 + 2) % 2 == q) ? swp[jmax + off] : nep[jmax + off];
        un(a0, START); un(b0, END);
        usp = 0;
    }
    chosen = 0; ncur = 0;
    dfs(0);
}

int main(int argc, char **argv) {
    int smin = atoi(argv[1]), smax = atoi(argv[2]);
    limit = (argc > 3) ? atoll(argv[3]) : 2;
    for (s = smin; s <= smax; s++) for (p = 0; p < 2; p++) {
        cnt_local = 0; cnt_global = 0; have_wit = 0;
        run(0);
        printf("s=%2d phase=%d: local covers (acyclic, packing degrees) = %lld%s\n", s, p, cnt_local, cnt_local >= limit ? "+" : "");
        for (q = 0; q < 2; q++) {
            cnt_global = 0; have_wit = 0;
            run(1);
            printf("      linking parity q=%d: global Hamiltonian completions = %lld%s", q, cnt_global, cnt_global >= limit ? "+" : "");
            if (have_wit) { printf("  alternative edges:"); for (int i = 0; i < nwit; i++) printf(" (%d,%d)-(%d,%d)", wit[i][0] % s, wit[i][0] / s, wit[i][1] % s, wit[i][1] / s); }
            printf("\n");
        }
        fflush(stdout);
    }
    return 0;
}
