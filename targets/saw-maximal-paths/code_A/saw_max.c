/* Exact maximal self-avoiding walks (point-to-anywhere), d = 2, i.i.d. finite-valued integer weights.
   For each sample: M_n, number of maximal SAWs, and for every maximal SAW the numbers of turns,
   free turns (y* not on the path), closed turns, bifurcations (free turn with w(y) = w(y*)) and
   free turns at minimal-weight sites; reports min/max over maximal SAWs of the bifurcation count.
   Usage: saw_max n samples seed law
     law 0: Bernoulli(1/2) on {0,1};  law 1: Bernoulli(0.2);  law 2: Bernoulli(0.8);
     law 3: uniform on {0,1,2};       law 4: P(0)=0.5, P(1)=0.3, P(3)=0.2.
   Evidence only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int N, L, OFF;
static int *W;           /* weights on a (2N+5)^2 grid */
static unsigned char *V; /* visited */
static int path[256];
static int best, wmax, wmin;
static long long cnt;
static int minbif, maxbif, sumbif_first, firstdone;
static int f_turns, f_free, f_closed, f_bif, f_free0;
static const int DX[4] = {1, 0, -1, 0}, DY[4] = {0, 1, 0, -1};

static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double unif(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static int draw(int law) {
  double u = unif();
  switch (law) {
    case 0: return u < 0.5;
    case 1: return u < 0.2;
    case 2: return u < 0.8;
    case 3: return (int)(u * 3.0);
    default: return u < 0.5 ? 0 : (u < 0.8 ? 1 : 3);
  }
}

static void analyse(void) {
  int turns = 0, fr = 0, cl = 0, bif = 0, fr0 = 0;
  for (int k = 1; k < N; k++) {
    int a = path[k - 1], b = path[k], c = path[k + 1];
    if (c - b == b - a) continue;
    turns++;
    int s = a + c - b;
    if (V[s]) cl++;
    else {
      fr++;
      if (W[b] == W[s]) bif++;
      if (W[b] == wmin) fr0++;
    }
  }
  if (bif < minbif) minbif = bif;
  if (bif > maxbif) maxbif = bif;
  if (!firstdone) { firstdone = 1; f_turns = turns; f_free = fr; f_closed = cl; f_bif = bif; f_free0 = fr0; }
}

/* mode 0: find max (prune if cannot exceed best); mode 1: count paths with weight == best */
static void dfs(int k, int pos, int w, int mode) {
  if (k == N) {
    if (mode == 0) { if (w > best) best = w; }
    else if (w == best) { cnt++; analyse(); }
    return;
  }
  int rem = N - k;
  if (mode == 0 && w + rem * wmax <= best) return;
  if (mode == 1 && w + rem * wmax < best) return;
  for (int d = 0; d < 4; d++) {
    int q = pos + DX[d] + DY[d] * L;
    if (V[q]) continue;
    V[q] = 1; path[k + 1] = q;
    dfs(k + 1, q, w + W[q], mode);
    V[q] = 0;
  }
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: n samples seed law\n"); return 1; }
  N = atoi(argv[1]); int S = atoi(argv[2]); rs = 88172645463325252ULL ^ (uint64_t)atoll(argv[3]); int law = atoi(argv[4]);
  for (int i = 0; i < 20; i++) rnd();
  L = 2 * N + 5; OFF = (N + 2) * L + (N + 2);
  W = malloc(sizeof(int) * L * L); V = malloc(L * L);
  wmax = (law == 3) ? 2 : (law == 4 ? 3 : 1); wmin = 0;
  printf("# n=%d law=%d samples=%d\n# M_n count log2count/n turns free closed bif free_min minbif maxbif\n", N, law, S);
  for (int s = 0; s < S; s++) {
    for (int i = 0; i < L * L; i++) W[i] = draw(law);
    memset(V, 0, L * L);
    V[OFF] = 1; path[0] = OFF;
    best = -1; dfs(0, OFF, W[OFF], 0);
    cnt = 0; minbif = 1 << 30; maxbif = -1; firstdone = 0;
    dfs(0, OFF, W[OFF], 1);
    double lg = 0; long long c = cnt; while (c > 1) { lg += 1; c >>= 1; }
    { double x = (double)cnt; lg = 0; while (x >= 2) { x /= 2; lg += 1; } lg += (x - 1); }
    printf("%d %lld %.4f %d %d %d %d %d %d %d\n", best, cnt, lg / N, f_turns, f_free, f_closed, f_bif, f_free0, minbif, maxbif);
    fflush(stdout);
  }
  return 0;
}
