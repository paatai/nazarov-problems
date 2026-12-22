/* Hostile audit A, check 6: the configuration "loop at u, and an edge from u to a vertex v inside the loop" as an
   UNMARKED subgraph of the skeleton K, searched in samples of the GEF (own Monte Carlo code, sim.c).
   For every loop edge of K at u the program lists the maxima v inside the loop that are joined to u by an edge.
   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -o pendant pendant.c -lm ; ./pendant seed0 n */
#define NOMAIN
#include "sim.c"
static int za[NMAX][2], ma[NMAX][2], deg[NMAX];
int main(int argc, char **argv) {
  uint64_t s0 = strtoull(argv[1], 0, 10); long n = atol(argv[2]); init(); long loops = 0, withv = 0, pend = 0, shown = 0, inz[12] = {0};
  static cd P1[60000], P2[60000], P[120000];
  for (long t = 0; t < n; t++) {
    seed(s0 + t); for (int k = 0; k < KMAX; k++) xi[k] = cgauss(); build(); findall(); memset(deg, 0, sizeof deg);
    for (int i = 0; i < ns; i++) { za[i][0] = za[i][1] = ma[i][0] = ma[i][1] = -9; cd s = sad[i].z; if (cabs(s) > 13.5) continue; double aw = carg(sad[i].w); cd es = cexp(-I * aw / 2);
      for (int k = 0; k < 2; k++) { ma[i][k] = trace(s + (k ? -1 : 1) * 1e-4 * es, -1); if (ma[i][k] >= 0) deg[ma[i][k]]++; } }
    for (int i = 0; i < ns; i++) if (ma[i][0] >= 0 && ma[i][0] == ma[i][1] && cabs(sad[i].z) < 9) {
      loops++; int u = ma[i][0]; cd s = sad[i].z; double aw = carg(sad[i].w); cd es = cexp(-I * aw / 2); int n1, n2, m = 0;
      Path = P1; NpMax = 60000; trace(s + 1e-4 * es, -1); n1 = Np; Path = P2; trace(s - 1e-4 * es, -1); n2 = Np; Path = NULL;
      P[m++] = s; for (int q = 0; q < n1; q++) P[m++] = P1[q]; for (int q = n2 - 2; q >= 0; q--) P[m++] = P2[q];
      int z = 0; for (int q = 0; q < nz; q++) if (fabs(windpoly(P, m, ze[q])) > .5) z++; inz[z < 11 ? z : 11]++;
      int any = 0, first = 1; for (int v = 0; v < nm; v++) if (v != u && fabs(windpoly(P, m, mx[v].z)) > .5) { any = 1;
        for (int q = 0; q < ns; q++) if ((ma[q][0] == u && ma[q][1] == v) || (ma[q][0] == v && ma[q][1] == u)) { if (fabs(windpoly(P, m, sad[q].z)) < .5) continue; if (first) pend++; first = 0;
          if (shown < 6) { shown++; printf("seed %lu: loop saddle-edge at %.5f%+.5fi with base vertex u = %.5f%+.5fi (degree %d in K), %d zeros inside; edge with saddle %.5f%+.5fi to the inner vertex v = %.5f%+.5fi (degree %d in K)\n", (unsigned long)(s0 + t), creal(s), cimag(s), creal(mx[u].z), cimag(mx[u].z), deg[u], z, creal(sad[q].z), cimag(sad[q].z), creal(mx[v].z), cimag(mx[v].z), deg[v]); } break; } }
      withv += any; }
  }
  printf("samples %ld: %ld loops of K with |saddle| < 9; zeros inside 1,2,3,...:", n, loops); for (int k = 0; k < 12; k++) printf(" %d:%ld", k, inz[k]); printf("; with a vertex inside: %ld; with an edge from the base vertex to an inner vertex: %ld\n", withv, pend);
  return 0;
}
