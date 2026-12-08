/* Exact counts of open self-avoiding walks from a source in an m x m box (m <= 8) with holes.
   Sites outside the box are closed. Bit (8*y + x) <-> site (x, y).
   Usage:
     nham exh  m sx sy h        : all hole sets of size h (source excluded); per pattern print
                                  Lmax, N[Lmax], N[Lmax-1], N[Lmax-2]
     nham rand m sx sy p S seed : S random patterns, holes i.i.d. with prob p (source kept open)
   Output lines: "holes Lmax N0 N1 N2 maskhex" with N0 = N[Lmax], N1 = N[Lmax-1], N2 = N[Lmax-2]. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
static u64 BOX, COL0, COL7, BLACK;
static int best;
static int nmin;
static u64 cnt[70];

static inline u64 nbrs(u64 s) {
  return ((s << 1) & ~COL0) | ((s >> 1) & ~COL7) | (s << 8) | (s >> 8);
}
static inline u64 reach(u64 v, u64 avail) {
  u64 r = v, r2;
  for (;;) { r2 = r | (nbrs(r) & avail); if (r2 == r) return r; r = r2; }
}
/* upper bound on the number of further steps from v using sites of avail (v excluded) */
static inline int bound(u64 v, u64 avail) {
  u64 r = reach(v, avail) & ~v;
  int vb = (v & BLACK) != 0;
  int b = __builtin_popcountll(r & BLACK), w = __builtin_popcountll(r & ~BLACK);
  int bopp = vb ? w : b, bsame = vb ? b : w;
  int k1 = 2 * bopp, k2 = 2 * bsame + 1;
  return k1 < k2 ? k1 : k2;
}
static void dfs_max(u64 v, u64 avail, int len) {
  if (len > best) best = len;
  if (len + bound(v, avail) <= best) return;
  u64 nb = nbrs(v) & avail;
  while (nb) { u64 b = nb & -nb; nb ^= b; dfs_max(b, avail & ~b, len + 1); }
}
static void dfs_cnt(u64 v, u64 avail, int len) {
  if (len >= nmin) cnt[len]++;
  if (len + bound(v, avail) < nmin) return;
  u64 nb = nbrs(v) & avail;
  while (nb) { u64 b = nb & -nb; nb ^= b; dfs_cnt(b, avail & ~b, len + 1); }
}
static void analyse(u64 open, u64 src, int holes) {
  u64 avail = open & ~src;
  best = 0; dfs_max(src, avail, 0);
  nmin = best - 2 < 0 ? 0 : best - 2;
  memset(cnt, 0, sizeof cnt);
  dfs_cnt(src, avail, 0);
  printf("%d %d %llu %llu %llu %016llx\n", holes, best, (unsigned long long)cnt[best],
         best >= 1 ? (unsigned long long)cnt[best - 1] : 0ULL,
         best >= 2 ? (unsigned long long)cnt[best - 2] : 0ULL, (unsigned long long)open);
}
static int M;
static int sites[64], ns;
static void exh(u64 open, u64 src, int start, int left, int h) {
  if (left == 0) { analyse(open, src, h); return; }
  for (int i = start; i < ns; i++) exh(open & ~(1ULL << sites[i]), src, i + 1, left - 1, h);
}
int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
  M = atoi(argv[2]); int sx = atoi(argv[3]), sy = atoi(argv[4]);
  BOX = 0; COL0 = 0; COL7 = 0; BLACK = 0;
  for (int y = 0; y < 8; y++) { COL0 |= 1ULL << (8 * y); COL7 |= 1ULL << (8 * y + 7); }
  for (int y = 0; y < M; y++) for (int x = 0; x < M; x++) {
    BOX |= 1ULL << (8 * y + x);
    if (((x + y) & 1) == 0) BLACK |= 1ULL << (8 * y + x);
  }
  u64 src = 1ULL << (8 * sy + sx);
  ns = 0;
  for (int y = 0; y < M; y++) for (int x = 0; x < M; x++) if (!(x == sx && y == sy)) sites[ns++] = 8 * y + x;
  if (!strcmp(argv[1], "exh")) {
    int h = atoi(argv[5]);
    exh(BOX, src, 0, h, h);
  } else {
    double p = atof(argv[5]); int S = atoi(argv[6]); srand48(atol(argv[7]));
    for (int s = 0; s < S; s++) {
      u64 open = BOX; int h = 0;
      for (int i = 0; i < ns; i++) if (drand48() < p) { open &= ~(1ULL << sites[i]); h++; }
      analyse(open, src, h);
    }
  }
  return 0;
}
