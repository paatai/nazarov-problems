/* Hostile audit A, check 3b: the loop saddle of Theorem 3(b), traced without using the invariance of the circle.
   u = log|P| - R^2|z|^2/2 in the variable z = w/R; -grad u = R^2 z - conjl(P'/P), evaluated from the product formula.
   Perturbation: every zero of P is moved by eps*(complex Gaussian) (eps in units of z) and P is multiplied by
   exp(eps * random polynomial of degree 6).  Output: type of the saddle near -1, end points of its two descending
   separatrices, number of zeros inside the closed curve, radius reached by the two ascending separatrices.
   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -o isthmus_trace isthmus_trace.c -lm ; ./isthmus_trace file */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef long double complex cd;
static cd c[20000], b[10000], pc[7]; static int m, n; static long double R2, eps;
static long double un(void) { return (rand() + .5) / (RAND_MAX + 1.0); }
static cd cg(void) { long double r = sqrt(-log(un())), t = 2 * M_PIl * un(); return r * cexpl(I * t); }
static cd L(cd z) { cd s = 0; for (int j = 0; j < m; j++) s += 1 / (z - c[j]); cd p = 0; for (int k = 6; k >= 1; k--) p = p * z + k * pc[k]; return s + eps * p; }
static cd L1(cd z) { cd s = 0; for (int j = 0; j < m; j++) { cd q = 1 / (z - c[j]); s -= q * q; } cd p = 0; for (int k = 6; k >= 2; k--) p = p * z + k * (k - 1) * pc[k]; return s + eps * p; }
static cd X(cd z) { return R2 * z - conjl(L(z)); }
static cd Y(cd z, long double sg) { cd x = X(z); return sg * x / cabsl(x); }     /* unit speed */
static cd P[400000]; static int np;
static long double nearest(cd z, int *k) { long double d = 1e9; for (int j = 0; j < m; j++) if (cabsl(z - c[j]) < d) { d = cabsl(z - c[j]); *k = j; } return d; }
static int trace(cd z, long double sg, long double smax, cd *end) {   /* arc length parametrisation, RK45 */
  long double h = 1e-5, s = 0; int k = -1; np = 0; P[np++] = z;
  while (s < smax && np < 399990) {
    if (sg > 0 && nearest(z, &k) < 1e-5) { *end = c[k]; P[np++] = c[k]; return k; }
    if (sg < 0 && s > .02L && cabsl(X(z)) < 1e-4 * R2) { *end = z; return -5; }
    cd k1 = Y(z, sg), k2 = Y(z + h * k1 / 5, sg), k3 = Y(z + h * ((3.0L / 40) * k1 + (9.0L / 40) * k2), sg), k4 = Y(z + h * ((44.0L / 45) * k1 - (56.0L / 15) * k2 + (32.0L / 9) * k3), sg),
       k5 = Y(z + h * ((19372.0L / 6561) * k1 - (25360.0L / 2187) * k2 + (64448.0L / 6561) * k3 - (212.0L / 729) * k4), sg), k6 = Y(z + h * ((9017.0L / 3168) * k1 - (355.0L / 33) * k2 + (46732.0L / 5247) * k3 + (49.0L / 176) * k4 - (5103.0L / 18656) * k5), sg);
    cd zn = z + h * ((35.0L / 384) * k1 + (500.0L / 1113) * k3 + (125.0L / 192) * k4 - (2187.0L / 6784) * k5 + (11.0L / 84) * k6), k7 = Y(zn, sg);
    long double er = cabsl(h * ((71.0L / 57600) * k1 - (71.0L / 16695) * k3 + (71.0L / 1920) * k4 - (17253.0L / 339200) * k5 + (22.0L / 525) * k6 - (1.0L / 40) * k7)) / 1e-16L;
    long double f = er > 0 ? .9 * powl(er, -.2) : 3; if (f > 3) f = 3; if (f < .2) f = .2;
    if (er <= 1 || h < 1e-12L) { z = zn; s += h; P[np++] = z; } h *= f; if (h > .02) h = .02; if (sg > 0) { long double d = nearest(z, &k); if (h > .3 * d) h = .3 * d; }
  }
  *end = z; return -2;
}
int main(int argc, char **argv) {
  FILE *F = fopen(argv[1], "r"); double x, y; n = 0; while (fscanf(F, "%lf %lf", &x, &y) == 2) b[n++] = x + I * y; fclose(F);
  R2 = n + .5; printf("n = %d, R = %.4f\n", n, sqrt((double)R2)); double es[7] = {0, 1e-16, 1e-15, 1e-14, 1e-13, 1e-12, 1e-11}; static cd Q[800000];
  for (int e = 0; e < 7; e++) for (int t = 0; t < (e ? 3 : 1); t++) {
    srand(100 * e + t + 1); eps = es[e]; m = 0; c[m++] = 1 + eps * cg(); for (int j = 0; j < n; j++) { c[m++] = b[j] + eps * cg(); c[m++] = 1 / conjl(b[j]) + eps * cg(); } for (int k = 1; k <= 6; k++) pc[k] = cg();
    cd s = -1; for (int it = 0; it < 50; it++) { cd f = R2 * conjl(s) - L(s), a = -L1(s); long double bb = R2, D = creall(a * conjl(a)) - bb * bb; cd d = (-f * conjl(a) + conjl(f) * bb) / D; s += d; if (cabsl(d) < 1e-18L) break; }
    cd w = L1(s) / R2; long double aw = cargl(w); cd eu = cexpl(I * (M_PIl - aw) / 2), ea = cexpl(-I * aw / 2), e1, e2, e3, e4;
    int k1 = trace(s + 1e-8L * eu, 1, 20, &e1), q = 0; Q[q++] = s; for (int i = 0; i < np; i++) Q[q++] = P[i]; int n1 = np;
    int k2 = trace(s - 1e-8L * eu, 1, 20, &e2); for (int i = np - 2; i >= 0; i--) Q[q++] = P[i];
    long double dev = 0; for (int i = 0; i < q; i++) if (cabsl(Q[i] - c[0]) > .01) dev = fmaxl(dev, fabsl(cabsl(Q[i]) - 1));
    printf("eps %.0e #%d: saddle %.7Lf%+.7Lfi |w| %.4Lf, descending separatrices end at %.6Lf%+.6Lfi and %.6Lf%+.6Lfi (steps %d, %d; max ||z|-1| = %.1Le)", (double)eps, t, creall(s), cimagl(s), cabsl(w), creall(e1), cimagl(e1), creall(e2), cimagl(e2), n1, np, dev);
    if (k1 >= 0 && k1 == k2) { int in = 0, inb = 0; for (int j = 0; j < m; j++) if (j != k1) { long double a = 0; for (int i = 0; i < q; i++) a += cargl((Q[(i + 1) % q] - c[j]) * conjl(Q[i] - c[j])); if (fabsl(a) > M_PIl) { in++; inb += (j % 2 == 1); } } printf(" LOOP SADDLE, zeros inside %d (of them beta_j: %d)", in, inb); }
    trace(s + 1e-8L * ea, -1, 3, &e3); trace(s - 1e-8L * ea, -1, 3, &e4); printf("; ascending separatrices reach |z| = %.4Lf and %.4Lf\n", cabsl(e3), cabsl(e4)); fflush(stdout);
  }
  return 0;
}
