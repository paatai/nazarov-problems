/* Hostile audit A, check 4: the explicit functions of Theorem 4 and random perturbations of them,
   analysed with the same critical point finder and separatrix tracer as the Monte Carlo run (sim.c).
   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -DRG=24 -o models models.c -lm
   ./models deg2        Theorem 4, g_delta
   ./models ex2         Theorem 4, second example of constructor_A2.md                                              */
#define NOMAIN
#define ITMAX 20000
#ifndef J
#define J 64           /* g_delta has order 4: more Taylor coefficients are needed than for the GEF */
#define MC 96
#define RHO 1.0
#endif
#include "sim.c"
static double delta = 0.1, eta = 0; static cd gd(cd z) { double r2 = creal(z * conj(z)); cd z2 = z * z; return (2 - z2) * cexp(delta * z2 / 2 + 3 * z2 * z2 / 16 - r2 / 2) + (eta > 0 ? eta * fw(z) : 0); }
/* second example (constructor_A2.md): g = (z^2-1) exp(21/40 z^2 + 7/10 z^4) */
static cd g2(cd z) { double r2 = creal(z * conj(z)); cd z2 = z * z; return (z2 - 1) * cexp(21. / 40 * z2 + 0.7 * z2 * z2 - r2 / 2) + (eta > 0 ? eta * fw(z) : 0); }
static int za[NMAX][2], ma[NMAX][2]; static int deg[NMAX];
static void analyse(double Rt) {
  findall(); memset(deg, 0, sizeof deg);
  for (int i = 0; i < ns; i++) { za[i][0] = za[i][1] = ma[i][0] = ma[i][1] = -9; cd s = sad[i].z; if (cabs(s) > Rt) continue;
    double aw = carg(sad[i].w); cd eu = cexp(I * (M_PI - aw) / 2), es = cexp(-I * aw / 2); double ep = 1e-4;
    for (int k = 0; k < 2; k++) { double g = k ? -1 : 1; za[i][k] = trace(s + g * ep * eu, 1); ma[i][k] = trace(s + g * ep * es, -1); if (ma[i][k] >= 0) deg[ma[i][k]]++; } }
}
static int nearest(const pt *L, int n, cd q) { int b = -1; double d = 1e9; for (int i = 0; i < n; i++) if (cabs(L[i].z - q) < d) { d = cabs(L[i].z - q); b = i; } return b; }
int main(int argc, char **argv) {
  init();
  if (!strcmp(argv[1], "deg2")) {
    RGV = 2.9; FW = gd;
    double ds[7] = {0.003, 0.005, 0.01, 0.02, 0.03, 0.04, 0.1};
    for (int t = 0; t < 7; t++) { delta = ds[t]; eta = 0; build(); badcells = 0; analyse(1.9); int m = nearest(mx, nm, 0);
      printf("delta %.3f: %d saddles, %d maxima, %d zeros in the window, bad cells %ld; maximum near 0 at %.1e, |w| %.6f, DEGREE %d; its saddles:", delta, ns, nm, nz, badcells, cabs(mx[m].z), cabs(mx[m].w), deg[m]);
      for (int i = 0; i < ns; i++) for (int k = 0; k < 2; k++) if (ma[i][k] == m) printf(" (%.5f%+.5fi, zeros %.4f and %.4f)", creal(sad[i].z), cimag(sad[i].z), za[i][0] >= 0 ? creal(ze[za[i][0]]) : NAN, za[i][1] >= 0 ? creal(ze[za[i][1]]) : NAN); printf("\n"); fflush(stdout); }
    delta = 0.02; double es[6] = {1e-5, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2};
    for (int e = 0; e < 6; e++) { eta = es[e]; int h[20] = {0}, one = 0; for (int t = 0; t < 40; t++) { seed(77000 + t); for (int k = 0; k < KMAX; k++) xi[k] = cgauss(); build(); analyse(1.9); int m = nearest(mx, nm, 0); if (cabs(mx[m].z) < 1) h[deg[m] < 19 ? deg[m] : 19]++; else h[0]++; for (int i = 0; i < nm; i++) if (cabs(mx[i].z) < 1.2 && deg[i] == 1) one++; }
      printf("delta 0.02, f = g + %.0e * (GEF), 40 samples: degree of the maximum nearest to 0:", eta); for (int d = 0; d < 12; d++) if (h[d]) printf("  %d: %d", d, h[d]); printf("   (0 = no maximum in D(0,1)); maxima of degree 1 in D(0,1.2): %d\n", one); fflush(stdout); }
  } else {
    RGV = 1.9; FW = g2; 
    eta = 0; build(); badcells = 0; analyse(1.4); int m = nearest(mx, nm, 0);
    printf("example 2: %d saddles, %d maxima, %d zeros in the window, bad cells %ld; maximum near 0 at %.1e, |w| %.6f, DEGREE %d; its saddles:", ns, nm, nz, badcells, cabs(mx[m].z), cabs(mx[m].w), deg[m]);
    for (int i = 0; i < ns; i++) for (int k = 0; k < 2; k++) if (ma[i][k] == m) printf(" (%.5f%+.5fi, zeros %.4f and %.4f)", creal(sad[i].z), cimag(sad[i].z), za[i][0] >= 0 ? creal(ze[za[i][0]]) : NAN, za[i][1] >= 0 ? creal(ze[za[i][1]]) : NAN); printf("\nall saddles in |z|<1.4:");
    for (int i = 0; i < ns; i++) if (cabs(sad[i].z) < 1.4) printf(" %.4f%+.4fi", creal(sad[i].z), cimag(sad[i].z)); printf("\n");
    double es[4] = {1e-4, 1e-3, 3e-3, 1e-2};
    for (int e = 0; e < 4; e++) { eta = es[e]; int h[20] = {0}; for (int t = 0; t < 40; t++) { seed(78000 + t); for (int k = 0; k < KMAX; k++) xi[k] = cgauss(); build(); analyse(1.4); int m = nearest(mx, nm, 0); if (cabs(mx[m].z) < 1) h[deg[m] < 19 ? deg[m] : 19]++; else h[0]++; }
      printf("example 2, f = g + %.0e * (GEF), 40 samples: degree of the maximum nearest to 0:", eta); for (int d = 0; d < 12; d++) if (h[d]) printf("  %d: %d", d, h[d]); printf("   (0 = no maximum in D(0,1))\n"); fflush(stdout); }
  }
  return 0;
}
