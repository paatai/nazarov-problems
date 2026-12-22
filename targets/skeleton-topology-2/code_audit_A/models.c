/* Hostile audit A, check 4: the explicit functions of Theorems 3(b) and 4, and random perturbations of them,
   analysed with the same critical point finder and separatrix tracer as the Monte Carlo run (sim.c).
   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -DRG=24 -o models models.c -lm
   ./models deg2        Theorem 4
   ./models isth file   Theorem 3(b), zeros beta_j read from a file                                                */
#define NOMAIN
#define ITMAX 20000
#ifndef J
#define J 64           /* g_delta has order 4: more Taylor coefficients are needed than for the GEF */
#define MC 96
#define RHO 1.0
#endif
#include "sim.c"
static double delta = 0.1, eta = 0; static cd gd(cd z) { double r2 = creal(z * conj(z)); cd z2 = z * z; return (2 - z2) * cexp(delta * z2 / 2 + 3 * z2 * z2 / 16 - r2 / 2) + (eta > 0 ? eta * fw(z) : 0); }
static cd zr[12000]; static int nzr, nb; static double Rn; static cd pc[7];
static cd pl(cd w) { cd z = w / Rn, s = -creal(w * conj(w)) / 2, p = 0; for (int j = 0; j < nzr; j++) s += clog(z - zr[j]); for (int k = 6; k >= 1; k--) p = (p + pc[k]) * z; return s + eta * p; }
static int za[NMAX][2], ma[NMAX][2]; static int deg[NMAX];
static void analyse(double Rt) {
  findall(); memset(deg, 0, sizeof deg);
  for (int i = 0; i < ns; i++) { za[i][0] = za[i][1] = ma[i][0] = ma[i][1] = -9; cd s = sad[i].z; if (cabs(s) > Rt) continue;
    double aw = carg(sad[i].w); cd eu = cexp(I * (M_PI - aw) / 2), es = cexp(-I * aw / 2); double ep = 1e-4;
    for (int k = 0; k < 2; k++) { double g = k ? -1 : 1; za[i][k] = trace(s + g * ep * eu, 1); ma[i][k] = trace(s + g * ep * es, -1); if (ma[i][k] >= 0) deg[ma[i][k]]++; } }
}
static int nearest(const pt *L, int n, cd q) { int b = -1; double d = 1e9; for (int i = 0; i < n; i++) if (cabs(L[i].z - q) < d) { d = cabs(L[i].z - q); b = i; } return b; }
static int bulb(int i) { cd s = sad[i].z; double aw = carg(sad[i].w); cd eu = cexp(I * (M_PI - aw) / 2); double ep = 1e-4;
  static cd P1[60000], P2[60000], P[120000]; int n1, n2, m = 0; Path = P1; NpMax = 60000; trace(s + ep * eu, 1); n1 = Np; Path = P2; trace(s - ep * eu, 1); n2 = Np; Path = NULL;
  P[m++] = s; for (int q = 0; q < n1; q++) P[m++] = P1[q]; for (int q = n2 - 2; q >= 0; q--) P[m++] = P2[q];
  int in = 0; for (int q = 0; q < nz; q++) if (q != za[i][0] && fabs(windpoly(P, m, ze[q])) > .5) in++; return in; }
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
    static cd bet[5000]; FILE *F = fopen(argv[2], "r"); double x, y; nb = 0; while (fscanf(F, "%lf %lf", &x, &y) == 2) bet[nb++] = x + I * y; fclose(F);
    Rn = sqrt(nb + 0.5); RGV = Rn + 3.2; if (RGV > RG + 1.2) { printf("RG too small\n"); return 1; } FL = pl; RSV = Rn + 1.5;
    printf("n = %d zeros inside, R = %.4f; perturbation: every zero of P moved by eps*(complex Gaussian), times exp(eps*random polynomial of degree 6)\n", nb, Rn);
    double es[6] = {0, 1e-6, 1e-5, 1e-4, 3e-4, 1e-3};
    for (int e = 0; e < 6; e++) for (int t = 0; t < (e ? 3 : 1); t++) { eta = es[e]; seed(99000 + t); nzr = 0; zr[nzr++] = 1 + eta * cgauss(); for (int k = 1; k <= 6; k++) pc[k] = cgauss();
      for (int j = 0; j < nb; j++) { zr[nzr++] = bet[j] + eta * cgauss(); zr[nzr++] = 1 / conj(bet[j]) + eta * cgauss(); }
      build(); badcells = 0; findall(); int i0 = nearest(sad, ns, -Rn);
      printf("eps %.0e seed %d: zeros %d saddles %d maxima %d bad cells %ld;", eta, t, nz, ns, nm, badcells);
      cd s = sad[i0].z; double aw = carg(sad[i0].w); cd eu = cexp(I * (M_PI - aw) / 2), es1 = cexp(-I * aw / 2);
      for (int k = 0; k < 2; k++) { double g = k ? -1 : 1; za[i0][k] = trace(s + g * 1e-4 * eu, 1); ma[i0][k] = trace(s + g * 1e-4 * es1, -1); }
      printf(" saddle nearest to -R: %.6f%+.6fi |w| %.4f -> zeros %d %d", creal(s), cimag(s), cabs(sad[i0].w), za[i0][0], za[i0][1]);
      if (za[i0][0] >= 0 && za[i0][0] == za[i0][1]) printf(" -> LOOP SADDLE at the zero %.5f%+.5fi, zeros in the bulb: %d", creal(ze[za[i0][0]]), cimag(ze[za[i0][0]]), bulb(i0));
      for (int k = 0; k < 2; k++) if (ma[i0][k] >= 0) printf("; ascending separatrix from the maximum at |z| = %.4f", cabs(mx[ma[i0][k]].z)); else printf("; ascending: %d", ma[i0][k]); printf("\n"); fflush(stdout); }
  }
  return 0;
}
