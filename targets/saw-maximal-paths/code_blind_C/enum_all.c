/* Enumerate all Hamiltonian paths of the m x m grid (each undirected path once) and test every
   bulk window: sub-squares [x0,x0+s-1]x[y0,y0+s-1] with margin <= x0, x0+s-1 <= m-1-margin (same for y),
   2 <= s <= smax. A path is "rigid" if no bulk window admits a re-linkage (count_relinks >= 2).
   usage: enum_all m margin notion fixed_ends smax [print_limit] */
#include <stdio.h>
#include <stdlib.h>
#include "relink.h"

static int m, V, margin, notion, fixed_ends, smax, print_limit = 5;
static int seq[MAXV], vis[MAXV];
static long long npaths = 0, nrigid = 0;
static long long fail_by_size[64];

static void print_path(const int *s) {
    /* draw: '+' sites, edges as '-' and '|' */
    char buf[64][128];
    int W = 2 * m - 1;
    for (int r = 0; r < 2 * m - 1; r++) { for (int c = 0; c < W; c++) buf[r][c] = ' '; buf[r][W] = 0; }
    for (int v = 0; v < V; v++) { int x = v % m, y = v / m; buf[2 * (m - 1 - y)][2 * x] = 'o'; }
    for (int i = 0; i + 1 < V; i++) {
        int a = s[i], b = s[i + 1], xa = a % m, ya = a / m, xb = b % m, yb = b / m;
        int r = (2 * (m - 1 - ya) + 2 * (m - 1 - yb)) / 2, c = (2 * xa + 2 * xb) / 2;
        buf[r][c] = (ya == yb) ? '-' : '|';
    }
    int x0 = s[0] % m, y0 = s[0] / m, x1 = s[V - 1] % m, y1 = s[V - 1] / m;
    buf[2 * (m - 1 - y0)][2 * x0] = 'S'; buf[2 * (m - 1 - y1)][2 * x1] = 'E';
    for (int r = 0; r < 2 * m - 1; r++) printf("   %s\n", buf[r]);
}

static int test_path(void) {
    for (int s = 2; s <= smax; s++)
        for (int y0 = margin; y0 + s - 1 <= m - 1 - margin; y0++)
            for (int x0 = margin; x0 + s - 1 <= m - 1 - margin; x0++)
                if (count_relinks(m, seq, x0, y0, s, notion, fixed_ends, 2, NULL) >= 2) { fail_by_size[s]++; return 0; }
    return 1;
}

static int deg_free(int v, int head) {
    int x = v % m, y = v / m, d = 0;
    int nb[4], k = 0;
    if (x > 0) nb[k++] = v - 1;
    if (x + 1 < m) nb[k++] = v + 1;
    if (y > 0) nb[k++] = v - m;
    if (y + 1 < m) nb[k++] = v + m;
    for (int i = 0; i < k; i++) if (!vis[nb[i]] || nb[i] == head) d++;
    return d;
}

static void dfs(int len) {
    int head = seq[len - 1];
    if (len == V) {
        if (seq[0] < seq[V - 1]) {
            npaths++;
            if (test_path()) {
                nrigid++;
                if (nrigid <= print_limit) { printf("rigid path #%lld:\n", nrigid); print_path(seq); }
            }
        }
        return;
    }
    /* dead-end pruning: unvisited vertices with fewer than 2 available neighbours must be the final vertex */
    int dead = 0;
    for (int v = 0; v < V; v++) if (!vis[v]) { if (deg_free(v, head) < 2) { dead++; if (dead > 1) return; } }
    int x = head % m, y = head / m;
    int nb[4], k = 0;
    if (x > 0) nb[k++] = head - 1;
    if (x + 1 < m) nb[k++] = head + 1;
    if (y > 0) nb[k++] = head - m;
    if (y + 1 < m) nb[k++] = head + m;
    for (int i = 0; i < k; i++) {
        int u = nb[i];
        if (vis[u]) continue;
        vis[u] = 1; seq[len] = u;
        dfs(len + 1);
        vis[u] = 0;
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
    m = atoi(argv[1]); margin = atoi(argv[2]); notion = atoi(argv[3]); fixed_ends = atoi(argv[4]); smax = atoi(argv[5]);
    if (argc > 6) print_limit = atoi(argv[6]);
    V = m * m;
    int s_lo = 0, s_hi = V;
    if (argc > 8) { s_lo = atoi(argv[7]); s_hi = atoi(argv[8]); }
    for (int s = s_lo; s < s_hi; s++) {
        for (int v = 0; v < V; v++) vis[v] = 0;
        vis[s] = 1; seq[0] = s;
        dfs(1);
    }
    printf("m=%d margin=%d notion=%s fixed_ends=%d smax=%d starts=[%d,%d): undirected Hamiltonian paths=%lld, rigid (no re-linkable bulk window)=%lld\n",
           m, margin, notion ? "B" : "A", fixed_ends, smax, s_lo, s_hi, npaths, nrigid);
    printf("first re-linkable window size histogram:");
    for (int s = 2; s <= smax; s++) printf(" s=%d:%lld", s, fail_by_size[s]);
    printf("\n");
    return 0;
}
