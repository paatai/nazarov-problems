/* Exact window re-linkage test for Hamiltonian paths of the m x m grid.
   Vertex id = y*m + x.  A path is given by its sequence seq[0..m*m-1].
   Window W = [x0, x0+s-1] x [y0, y0+s-1].
   notion 0 ("A"): every path edge NOT having both endpoints in W is kept; only edges inside W may change.
   notion 1 ("B"): every path edge having both endpoints outside W is kept; edges touching W may change.
   fixed_ends = 1: the new path must have the same two endpoints as the old one.
   count_relinks returns the number (capped at limit) of edge sets F on the free edges such that
   (kept edges) + F is a Hamiltonian path; the original path is always counted, so a re-linkage exists
   iff the return value is >= 2. If witness != NULL and a second configuration is found, its free edges are
   stored (pairs of vertices, terminated by -1). */
#ifndef RELINK_H
#define RELINK_H
#include <string.h>
#include <stdlib.h>

#define MAXV 1024

static int R_m, R_V, R_notion, R_fixed;
static int R_inW[MAXV];
static int R_degP[MAXV];
static int R_nbP[MAXV][2];
static int R_deg[MAXV];
static int R_par[MAXV], R_rnk[MAXV];
static int R_ustack[4 * MAXV], R_usp;
static int R_order[MAXV], R_nord;
static int R_isfree_v[MAXV];
static int R_need_edges, R_chosen, R_ones_fixed, R_ones;
static int R_count, R_limit;
static int R_cur[4 * MAXV][2], R_ncur;
static int R_orig[4 * MAXV][2], R_norig;
static int *R_wit;
static int R_remaining_after[MAXV]; /* number of free edges decided at order positions > i */

static int r_find(int v) { while (R_par[v] != v) v = R_par[v]; return v; }
static int r_union(int a, int b) { /* returns 1 if merged, records undo */
    a = r_find(a); b = r_find(b);
    if (a == b) return 0;
    if (R_rnk[a] < R_rnk[b]) { int t = a; a = b; b = t; }
    R_ustack[R_usp++] = b; R_ustack[R_usp++] = (R_rnk[a] == R_rnk[b]) ? a : -1;
    R_par[b] = a; if (R_rnk[a] == R_rnk[b]) R_rnk[a]++;
    return 1;
}
static void r_undo(void) {
    int a = R_ustack[--R_usp], b = R_ustack[--R_usp];
    if (a >= 0) R_rnk[a]--;
    R_par[b] = b;
}

static int r_edge_free(int u, int v) {
    if (R_notion == 0) return R_inW[u] && R_inW[v];
    return R_inW[u] || R_inW[v];
}
static int r_is_P_edge(int u, int v) { return R_nbP[u][0] == v || R_nbP[u][1] == v; }

static int r_same_as_orig(void) {
    if (R_ncur != R_norig) return 0;
    /* both lists are generated in the same canonical order (by order position, right then up) */
    for (int i = 0; i < R_ncur; i++) if (R_cur[i][0] != R_orig[i][0] || R_cur[i][1] != R_orig[i][1]) return 0;
    return 1;
}

static int r_close_ok(int v) {
    int d = R_deg[v];
    if (d < 1 || d > 2) return 0;
    if (R_fixed && d != R_degP[v]) return 0;
    return 1;
}

static void r_dfs(int i) {
    if (R_count >= R_limit) return;
    if (i == R_nord) {
        if (R_chosen != R_need_edges) return;
        if (R_ones + R_ones_fixed != 2) return;
        if (r_same_as_orig()) { R_count++; return; }
        R_count++;
        if (R_wit) { int k = 0; for (int j = 0; j < R_ncur; j++) { R_wit[k++] = R_cur[j][0]; R_wit[k++] = R_cur[j][1]; } R_wit[k] = -1; R_wit = NULL; }
        return;
    }
    int v = R_order[i], x = v % R_m, y = v / R_m;
    int cand[2], nc = 0;
    if (x + 1 < R_m && r_edge_free(v, v + 1)) cand[nc++] = v + 1;
    if (y + 1 < R_m && r_edge_free(v, v + R_m)) cand[nc++] = v + R_m;
    for (int mask = 0; mask < (1 << nc); mask++) {
        int ok = 1, added = 0, merged[2] = {0, 0}, used[2] = {0, 0};
        for (int c = 0; c < nc && ok; c++) if (mask >> c & 1) {
            int u = cand[c];
            if (R_deg[v] >= 2 || R_deg[u] >= 2) { ok = 0; break; }
            if (!r_union(v, u)) { ok = 0; break; }
            merged[c] = 1; used[c] = 1;
            R_deg[v]++; R_deg[u]++; added++;
            R_cur[R_ncur][0] = v; R_cur[R_ncur][1] = u; R_ncur++;
        }
        if (ok && R_chosen + added <= R_need_edges && R_chosen + added + R_remaining_after[i] >= R_need_edges && r_close_ok(v)) {
            int one = (R_deg[v] == 1);
            if (!R_fixed && R_ones + one + R_ones_fixed > 2) { /* too many endpoints */ }
            else {
                R_ones += one; R_chosen += added;
                r_dfs(i + 1);
                R_chosen -= added; R_ones -= one;
            }
        }
        for (int c = nc - 1; c >= 0; c--) if (used[c]) {
            int u = cand[c];
            R_ncur--; R_deg[v]--; R_deg[u]--;
            if (merged[c]) r_undo();
        }
        if (R_count >= R_limit) return;
    }
}

/* returns number of valid configurations, capped at limit */
static int count_relinks(int m, const int *seq, int x0, int y0, int s, int notion, int fixed_ends, int limit, int *witness) {
    R_m = m; R_V = m * m; R_notion = notion; R_fixed = fixed_ends; R_limit = limit; R_count = 0; R_wit = witness;
    for (int v = 0; v < R_V; v++) {
        int x = v % m, y = v / m;
        R_inW[v] = (x >= x0 && x < x0 + s && y >= y0 && y < y0 + s);
        R_degP[v] = 0; R_nbP[v][0] = R_nbP[v][1] = -1;
    }
    for (int i = 0; i + 1 < R_V; i++) {
        int a = seq[i], b = seq[i + 1];
        R_nbP[a][R_degP[a]++] = b; R_nbP[b][R_degP[b]++] = a;
    }
    /* free vertices: incident to a free grid edge */
    R_nord = 0;
    for (int v = 0; v < R_V; v++) {
        int x = v % m, y = v / m, f = 0;
        if (x + 1 < m && r_edge_free(v, v + 1)) f = 1;
        if (x > 0 && r_edge_free(v, v - 1)) f = 1;
        if (y + 1 < m && r_edge_free(v, v + m)) f = 1;
        if (y > 0 && r_edge_free(v, v - m)) f = 1;
        R_isfree_v[v] = f;
        if (f) R_order[R_nord++] = v;
    }
    for (int v = 0; v < R_V; v++) { R_par[v] = v; R_rnk[v] = 0; R_deg[v] = 0; }
    R_usp = 0;
    /* kept edges */
    int kept = 0;
    for (int i = 0; i + 1 < R_V; i++) {
        int a = seq[i], b = seq[i + 1];
        if (!r_edge_free(a, b)) { r_union(a, b); R_deg[a]++; R_deg[b]++; kept++; }
    }
    R_usp = 0; /* kept unions are permanent */
    R_need_edges = (R_V - 1) - kept;
    R_ones_fixed = 0;
    for (int v = 0; v < R_V; v++) if (!R_isfree_v[v] && R_deg[v] == 1) R_ones_fixed++;
    /* remaining free edges after position i */
    int tot = 0;
    for (int i = R_nord - 1; i >= 0; i--) {
        R_remaining_after[i] = tot;
        int v = R_order[i], x = v % m, y = v / m;
        if (x + 1 < m && r_edge_free(v, v + 1)) tot++;
        if (y + 1 < m && r_edge_free(v, v + m)) tot++;
    }
    /* original free edges in canonical order */
    R_norig = 0;
    for (int i = 0; i < R_nord; i++) {
        int v = R_order[i], x = v % m, y = v / m;
        if (x + 1 < m && r_edge_free(v, v + 1) && r_is_P_edge(v, v + 1)) { R_orig[R_norig][0] = v; R_orig[R_norig][1] = v + 1; R_norig++; }
        if (y + 1 < m && r_edge_free(v, v + m) && r_is_P_edge(v, v + m)) { R_orig[R_norig][0] = v; R_orig[R_norig][1] = v + m; R_norig++; }
    }
    R_ones = 0; R_chosen = 0; R_ncur = 0;
    r_dfs(0);
    return R_count;
}
#endif
