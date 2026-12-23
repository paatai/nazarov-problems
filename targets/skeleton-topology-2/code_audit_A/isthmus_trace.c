/* Hostile audit A, check 3b: the loop saddle of Theorem 3(b), traced without using the invariance of the circle.
   u = log|P| - R^2|z|^2/2 in the variable z = w/R; -grad u = R^2 z - conj(P'/P), evaluated from the product formula.
   Perturbation: every zero of P is moved by eps*(complex Gaussian) (eps in units of z) and P is multiplied by
   exp(eps * random polynomial of degree 6).  Output: type of the saddle near -1, end points of its two descending
   separatrices, number of zeros inside the closed curve, radius reached by the two ascending separatrices.
   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -o isthmus_trace isthmus_trace.c -lm ; ./isthmus_trace file */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static cd c[20000], b[10000], pc[7]; static int m, n; static double R2, eps;
static double un(void) { return (rand() + .5) / (RAND_MAX + 1.0); }
static cd cg(void) { double r = sqrt(-log(un())), t = 2 * M_PI * un(); return r * cexp(I * t); }
static cd L(cd z) { cd s = 0; for (int j = 0; j < m; j++) s += 1 / (z - c[j]); cd p = 0; for (int k = 6; k >= 1; k--) p = p * z + k * pc[k]; return s + eps * p; }
static cd L1(cd z) { cd s = 0; for (int j = 0; j < m; j++) { cd q = 1 / (z - c[j]); s -= q * q; } cd p = 0; for (int k = 6; k >= 2; k--) p = p * z + k * (k - 1) * pc[k]; return s + eps * p; }
static cd X(cd z) { return R2 * z - conj(L(z)); }
static cd Y(cd z, double sg) { cd x = X(z); return sg * x / cabs(x); }     /* unit speed */
static cd P[400000]; static int np;
static double nearest(cd z, int *k) { double d = 1e9; for (int j = 0; j < m; j++) if (cabs(z - c[j]) < d) { d = cabs(z - c[j]); *k = j; } return d; }
static int trace(cd z, double sg, double smax, cd *end) {   /* arc length parametrisation, RK45 */
  double h = 1e-5, s = 0; int k = -1; np = 0; P[np++] = z;
  while (s < smax && np < 399990) {
    if (sg > 0 && nearest(z, &k) < 1e-5) { *end = c[k]; P[np++] = c[k]; return k; }
    if (sg < 0 && s > .02 && cabs(X(z)) < 1e-4 * R2) { *end = z; return -5; }
    cd k1 = Y(z, sg), k2 = Y(z + h * k1 / 5, sg), k3 = Y(z + h * (3. / 40 * k1 + 9. / 40 * k2), sg), k4 = Y(z + h * (44. / 45 * k1 - 56. / 15 * k2 + 32. / 9 * k3), sg),
       k5 = Y(z + h * (19372. / 6561 * k1 - 25360. / 2187 * k2 + 64448. / 6561 * k3 - 212. / 729 * k4), sg), k6 = Y(z + h * (9017. / 3168 * k1 - 355. / 33 * k2 + 46732. / 5247 * k3 + 49. / 176 * k4 - 5103. / 18656 * k5), sg);
    cd zn = z + h * (35. / 384 * k1 + 500. / 1113 * k3 + 125. / 192 * k4 - 2187. / 6784 * k5 + 11. / 84 * k6), k7 = Y(zn, sg);
    double er = cabs(h * (71. / 57600 * k1 - 71. / 16695 * k3 + 71. / 1920 * k4 - 17253. / 339200 * k5 + 22. / 525 * k6 - 1. / 40 * k7)) / 1e-11;
    double f = er > 0 ? .9 * pow(er, -.2) : 3; if (f > 3) f = 3; if (f < .2) f = .2;
    if (er <= 1 || h < 1e-9) { z = zn; s += h; P[np++] = z; } h *= f; if (h > .02) h = .02; if (sg > 0) { double d = nearest(z, &k); if (h > .3 * d) h = .3 * d; }
  }
  *end = z; return -2;
}
int main(int argc, char **argv) {
  FILE *F = fopen(argv[1], "r"); double x, y; n = 0; while (fscanf(F, "%lf %lf", &x, &y) == 2) b[n++] = x + I * y; fclose(F);
  R2 = n + .5; printf("n = %d, R = %.4f\n", n, sqrt(R2)); double es[6] = {0, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3}; static cd Q[800000];
  for (int e = 0; e < 6; e++) for (int t = 0; t < (e ? 3 : 1); t++) {
    srand(100 * e + t + 1); eps = es[e]; m = 0; c[m++] = 1 + eps * cg(); for (int j = 0; j < n; j++) { c[m++] = b[j] + eps * cg(); c[m++] = 1 / conj(b[j]) + eps * cg(); } for (int k = 1; k <= 6; k++) pc[k] = cg();
    cd s = -1; for (int it = 0; it < 50; it++) { cd f = R2 * conj(s) - L(s), a = -L1(s); double bb = R2, D = creal(a * conj(a)) - bb * bb; cd d = (-f * conj(a) + conj(f) * bb) / D; s += d; if (cabs(d) < 1e-15) break; }
    cd w = L1(s) / R2; double aw = carg(w); cd eu = cexp(I * (M_PI - aw) / 2), ea = cexp(-I * aw / 2), e1, e2, e3, e4;
    int k1 = trace(s + 1e-6 * eu, 1, 20, &e1), q = 0; Q[q++] = s; for (int i = 0; i < np; i++) Q[q++] = P[i]; int n1 = np;
    int k2 = trace(s - 1e-6 * eu, 1, 20, &e2); for (int i = np - 2; i >= 0; i--) Q[q++] = P[i];
    double dev = 0; for (int i = 0; i < q; i++) if (cabs(Q[i] - c[0]) > .01) dev = fmax(dev, fabs(cabs(Q[i]) - 1));
    printf("eps %.0e #%d: saddle %.7f%+.7fi |w| %.4f, descending separatrices end at %.6f%+.6fi and %.6f%+.6fi (steps %d, %d; max ||z|-1| = %.1e)", eps, t, creal(s), cimag(s), cabs(w), creal(e1), cimag(e1), creal(e2), cimag(e2), n1, np, dev);
    if (k1 >= 0 && k1 == k2) { int in = 0, inb = 0; for (int j = 0; j < m; j++) if (j != k1) { double a = 0; for (int i = 0; i < q; i++) a += carg((Q[(i + 1) % q] - c[j]) * conj(Q[i] - c[j])); if (fabs(a) > M_PI) { in++; inb += (j % 2 == 1); } } printf(" LOOP SADDLE, zeros inside %d (of them beta_j: %d)", in, inb); }
    trace(s + 1e-6 * ea, -1, 3, &e3); trace(s - 1e-6 * ea, -1, 3, &e4); printf("; ascending separatrices reach |z| = %.4f and %.4f\n", cabs(e3), cabs(e4)); fflush(stdout);
  }
  return 0;
}
