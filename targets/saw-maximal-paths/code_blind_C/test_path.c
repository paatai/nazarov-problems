/* Test a specific Hamiltonian path of the m x m grid against all windows.
   Path types: "serp" (row boustrophedon), or a file with the vertex sequence as "x y" lines.
   usage: test_path m TYPE|FILE margin notion fixed_ends smax */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "relink.h"

static int m, V;
static int seq[MAXV];

static void print_edges(const int *w) {
    for (int k = 0; w[k] >= 0; k += 2) printf(" (%d,%d)-(%d,%d)", w[k] % m, w[k] / m, w[k + 1] % m, w[k + 1] / m);
    printf("\n");
}

int main(int argc, char **argv) {
    if (argc < 7) return 1;
    m = atoi(argv[1]); V = m * m;
    int margin = atoi(argv[3]), notion = atoi(argv[4]), fixed_ends = atoi(argv[5]), smax = atoi(argv[6]);
    if (!strcmp(argv[2], "serp")) {
        int k = 0;
        for (int y = 0; y < m; y++) for (int i = 0; i < m; i++) { int x = (y % 2 == 0) ? i : m - 1 - i; seq[k++] = y * m + x; }
    } else {
        FILE *f = fopen(argv[2], "r"); int x, y, k = 0;
        while (k < V && fscanf(f, "%d %d", &x, &y) == 2) seq[k++] = y * m + x;
        fclose(f);
        if (k != V) { fprintf(stderr, "bad path length %d\n", k); return 1; }
    }
    /* sanity: Hamiltonian path */
    { int seen[MAXV] = {0};
      for (int i = 0; i < V; i++) { if (seen[seq[i]]) { fprintf(stderr, "repeat\n"); return 1; } seen[seq[i]] = 1; }
      for (int i = 0; i + 1 < V; i++) { int a = seq[i], b = seq[i + 1]; if (abs(a % m - b % m) + abs(a / m - b / m) != 1) { fprintf(stderr, "not adjacent at %d\n", i); return 1; } } }
    int nfail = 0, ntot = 0;
    static int wit[4 * MAXV];
    for (int s = 2; s <= smax; s++) {
        int fs = 0, ts = 0;
        for (int y0 = margin; y0 + s - 1 <= m - 1 - margin; y0++)
            for (int x0 = margin; x0 + s - 1 <= m - 1 - margin; x0++) {
                ts++;
                int c = count_relinks(m, seq, x0, y0, s, notion, fixed_ends, 2, wit);
                if (c >= 2) {
                    if (fs < 2) { printf("re-linkable window s=%d at (%d,%d): new inside edges:", s, x0, y0); print_edges(wit); }
                    fs++;
                }
            }
        printf("size %d: %d of %d windows re-linkable\n", s, fs, ts);
        nfail += fs; ntot += ts;
    }
    printf("TOTAL: %d of %d bulk windows re-linkable (m=%d margin=%d notion=%s fixed_ends=%d)\n", nfail, ntot, m, margin, notion ? "B" : "A", fixed_ends);
    return 0;
}
