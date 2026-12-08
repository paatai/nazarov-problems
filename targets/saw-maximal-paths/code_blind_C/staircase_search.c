/* Search for a Hamiltonian path of the m x m grid that agrees with the diagonal staircase packing
   (site with c = x - y + p even joined to (x+1,y),(x,y-1); c odd joined to (x-1,y),(x,y+1))
   at every site of R = [w, m-1-w]^2, i.e. every site of R has exactly its two packing edges.
   DFS from a start vertex in the layer L = box \ R, with forced edges, dead-end and connectivity pruning.
   usage: staircase_search m w p [nodelimit] ; prints the path as "x y" lines to stdout (prefixed by "P ") */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXV 1024
static int m, w, p, V;
static int inR[MAXV], nf[MAXV], fnb[MAXV][2];
static int vis[MAXV], seq[MAXV], len;
static long long nodes, nodelimit;
static int nbr[MAXV][4], nn[MAXV];

static int isforced(int a, int b) { for (int i = 0; i < nf[a]; i++) if (fnb[a][i] == b) return 1; return 0; }
static int allowed(int a, int b) { if (isforced(a, b)) return 1; return !inR[a] && !inR[b] && nf[a] < 2 && nf[b] < 2; }

/* number of forced edges of v already used (to visited vertices that are path-neighbours) is implicit:
   since forced edges must be used, a forced neighbour that is visited must be adjacent in the path. */
static int pos[MAXV];
static int forced_ok_on_visit(int prev, int v) {
    /* entering v from prev: if v has forced neighbours, all of them must be prev or unvisited */
    for (int i = 0; i < nf[v]; i++) { int u = fnb[v][i]; if (u != prev && vis[u]) return 0; }
    /* if v has 2 forced edges, prev must be one of them */
    if (nf[v] == 2 && !isforced(v, prev)) return 0;
    return 1;
}

static int head_next_forced(int h) { /* returns forced unvisited neighbour that must be next, or -1 */
    for (int i = 0; i < nf[h]; i++) { int u = fnb[h][i]; if (!vis[u]) return u; }
    return -1;
}

static int bfsq[MAXV], seen[MAXV];
static int prune(int h) {
    /* dead ends */
    int forcedNext = head_next_forced(h);
    int ends = 0;
    for (int v = 0; v < V; v++) if (!vis[v]) {
        int c = 0;
        for (int k = 0; k < nn[v]; k++) { int u = nbr[v][k];
            if (!allowed(v, u)) continue;
            if (!vis[u]) c++;
            else if (u == h && (forcedNext < 0 ? (nf[h] < 2 || isforced(h, v)) : forcedNext == v)) c++;
        }
        /* forced neighbours that are visited and not h => impossible */
        for (int i = 0; i < nf[v]; i++) { int u = fnb[v][i]; if (vis[u] && u != h) return 1; }
        if (c < 2) { if (c == 0 && len < V - 1) return 1; ends++; if (ends > 1) return 1; }
    }
    /* connectivity of unvisited vertices */
    int qh = 0, qt = 0, cnt = 0, tot = 0;
    for (int v = 0; v < V; v++) { seen[v] = 0; if (!vis[v]) tot++; }
    for (int k = 0; k < nn[h]; k++) { int u = nbr[h][k]; if (!vis[u] && allowed(h, u) && !seen[u]) { seen[u] = 1; bfsq[qt++] = u; } }
    while (qh < qt) { int v = bfsq[qh++]; cnt++;
        for (int k = 0; k < nn[v]; k++) { int u = nbr[v][k]; if (!vis[u] && !seen[u] && allowed(v, u)) { seen[u] = 1; bfsq[qt++] = u; } } }
    if (cnt < tot) return 1;
    return 0;
}

static int found = 0;
static void dfs(void) {
    if (found) return;
    if (++nodes > nodelimit) return;
    int h = seq[len - 1];
    if (len == V) { found = 1; return; }
    if (prune(h)) return;
    int fn = head_next_forced(h);
    int cand[4], nc = 0;
    if (fn >= 0) cand[nc++] = fn;
    else if (nf[h] < 2 || len == 1) {
        for (int k = 0; k < nn[h]; k++) { int u = nbr[h][k]; if (!vis[u] && allowed(h, u)) cand[nc++] = u; }
    }
    for (int i = 0; i < nc && !found; i++) {
        int u = cand[i];
        if (!forced_ok_on_visit(h, u)) continue;
        vis[u] = 1; seq[len++] = u;
        dfs();
        if (found) return;
        len--; vis[u] = 0;
    }
}

int main(int argc, char **argv) {
    m = atoi(argv[1]); w = atoi(argv[2]); p = atoi(argv[3]);
    nodelimit = (argc > 4) ? atoll(argv[4]) : 50000000LL;
    V = m * m;
    for (int v = 0; v < V; v++) {
        int x = v % m, y = v / m; nn[v] = 0;
        if (x > 0) nbr[v][nn[v]++] = v - 1;
        if (x + 1 < m) nbr[v][nn[v]++] = v + 1;
        if (y > 0) nbr[v][nn[v]++] = v - m;
        if (y + 1 < m) nbr[v][nn[v]++] = v + m;
        inR[v] = (x >= w && x <= m - 1 - w && y >= w && y <= m - 1 - w);
        nf[v] = 0;
    }
    for (int v = 0; v < V; v++) if (inR[v]) {
        int x = v % m, y = v / m, c = ((x - y + p) % 2 + 2) % 2;
        int nx[2], ny[2];
        if (c == 0) { nx[0] = x + 1; ny[0] = y; nx[1] = x; ny[1] = y - 1; } else { nx[0] = x - 1; ny[0] = y; nx[1] = x; ny[1] = y + 1; }
        for (int i = 0; i < 2; i++) { int u = ny[i] * m + nx[i];
            if (!isforced(v, u)) { fnb[v][nf[v]++] = u; }
            if (!isforced(u, v)) { if (nf[u] >= 2) { printf("conflict at %d\n", u); return 1; } fnb[u][nf[u]++] = v; } }
    }
    /* try start vertices in the layer, corners first */
    int starts[MAXV], ns = 0;
    int corners[4] = {0, m - 1, (m - 1) * m, m * m - 1};
    for (int i = 0; i < 4; i++) starts[ns++] = corners[i];
    for (int v = 0; v < V; v++) if (!inR[v] && nf[v] < 2) { int dup = 0; for (int i = 0; i < 4; i++) if (corners[i] == v) dup = 1; if (!dup) starts[ns++] = v; }
    for (int i = 0; i < ns && !found; i++) {
        int s0 = starts[i];
        if (nf[s0] == 2) continue;
        for (int v = 0; v < V; v++) vis[v] = 0;
        vis[s0] = 1; seq[0] = s0; len = 1; nodes = 0;
        dfs();
        fprintf(stderr, "m=%d w=%d p=%d start=(%d,%d): %s after %lld nodes\n", m, w, p, s0 % m, s0 / m, found ? "FOUND" : "none", nodes);
    }
    if (found) for (int i = 0; i < V; i++) printf("%d %d\n", seq[i] % m, seq[i] / m);
    return found ? 0 : 2;
}
