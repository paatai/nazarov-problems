/* Exact counts of open self-avoiding walks from a source in an mx x my rectangle (mx*my <= 64) with holes.
   Sites outside the rectangle are closed. Bit (mx*y + x) <-> site (x, y).
   Usage:
     nham exh  mx my sx sy h [k P]  : every hole set of size h (source excluded) [only those with index = k mod P]
     nham rand mx my sx sy p S seed : S random patterns, holes i.i.d. with probability p (source kept open)
   One output line per pattern: "holes Lmax N[Lmax] N[Lmax-1] N[Lmax-2] maskhex".
   Pruning: from the current site v, the walk can make at most min(2*B_opp, 2*B_same + 1) further steps, where B_opp / B_same
   count the sites of the opposite / same colour (chessboard) in the component of v in the unvisited open sites. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
static int MX, MY;
static u64 BOX, COLF, COLL, BLACK;
static int best, nmin;
static u64 cnt[70];

static inline u64 nbrs(u64 s) {
  return (((s << 1) & ~COLF) | ((s >> 1) & ~COLL) | (s << MX) | (s >> MX)) & BOX;
}
static inline u64 reach(u64 v, u64 avail) {
  u64 r = v, r2;
  for (;;) { r2 = r | (nbrs(r) & avail); if (r2 == r) return r; r = r2; }
}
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
  fflush(stdout);
}
static int sites[64], ns;
static long pat_idx, part_k = 0, part_p = 1;
static void exh(u64 open, u64 src, int start, int left, int h) {
  if (left == 0) { if (pat_idx++ % part_p == part_k) analyse(open, src, h); return; }
  for (int i = start; i < ns; i++) exh(open & ~(1ULL << sites[i]), src, i + 1, left - 1, h);
}
int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage: see header\n"); return 1; }
  MX = atoi(argv[2]); MY = atoi(argv[3]);
  int sx = atoi(argv[4]), sy = atoi(argv[5]);
  if (MX * MY > 64) { fprintf(stderr, "mx*my > 64\n"); return 1; }
  BOX = COLF = COLL = BLACK = 0;
  for (int y = 0; y < MY; y++) for (int x = 0; x < MX; x++) {
    u64 b = 1ULL << (MX * y + x);
    BOX |= b;
    if (x == 0) COLF |= b;
    if (x == MX - 1) COLL |= b;
    if (((x + y) & 1) == 0) BLACK |= b;
  }
  u64 src = 1ULL << (MX * sy + sx);
  ns = 0;
  for (int y = 0; y < MY; y++) for (int x = 0; x < MX; x++) if (!(x == sx && y == sy)) sites[ns++] = MX * y + x;
  if (!strcmp(argv[1], "exh")) {
    if (argc >= 9) { part_k = atol(argv[7]); part_p = atol(argv[8]); }
    exh(BOX, src, 0, atoi(argv[6]), atoi(argv[6]));
  } else {
    if (argc < 9) { fprintf(stderr, "usage: see header\n"); return 1; }
    double p = atof(argv[6]); int S = atoi(argv[7]); srand48(atol(argv[8]));
    for (int s = 0; s < S; s++) {
      u64 open = BOX; int h = 0;
      for (int i = 0; i < ns; i++) if (drand48() < p) { open &= ~(1ULL << sites[i]); h++; }
      analyse(open, src, h);
    }
  }
  return 0;
}
