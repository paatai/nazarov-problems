/* Hostile audit A, check 7: numerical illustration of the supplement (Theorem U: every finite plane multigraph is a
   finite UNMARKED subgraph of the skeleton with positive probability).
   Graph 0: a square v1 v2 v3 v4 and a pendant edge v1 v5 pointing outwards.  Graph 1: a hexagon v1..v6 and a pendant edge
   v1 v7 pointing INWARDS to its centre (as a patch with the inner face marked this graph is excluded almost surely).  Density of zeros: kappa/pi with
   kappa = 1 + Delta G/2, G = sum of radial bumps at the vertices (kappa = 0 in D(v,rho)); the mass in the strips
   |y| < eta around the edges is moved to the two sides of the strips.  W = sum m_j log|z-w_j| - |z|^2/2.
   With a second argument R2 the weighted points are replaced by UNIT zeros (about R2 r0^2 of them, accumulated mass along
   a Hilbert curve, and along the sides of the strips), so that W = U_g(R z)/R^2 for the polynomial g(w) = prod (w/R - w_j).
   Output: critical points of W in the strips and discs, and the end points of the ascending separatrices.
   gcc -O3 -march=native -ffast-math -o ridge_demo ridge_demo.c -lm ; ./ridge_demo 0 ; ./ridge_demo 1 ; ./ridge_demo 1 4000                                               */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NMX 7
static int NV = 5, NE = 5;
static double vx[NMX], vy[NMX]; static int E[NMX][2] = {{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 4}};
static const double rho = .3, Lr = 1.1, eta = .1, s0 = .025; static double r0 = 4.0; static double *px, *py, *pm; static long N;
static double kap(double x, double y) { double k = 1; for (int i = 0; i < NV; i++) { double r = hypot(x - vx[i], y - vy[i]); if (r < rho) return 0; if (r < Lr) { double u = (r - rho) / (Lr - rho); k += rho * rho * 6 * u * (1 - u) / (2 * r * (Lr - rho)); } } return k; }
static int instrip(double x, double y) { for (int e = 0; e < NE; e++) { double ax = vx[E[e][0]], ay = vy[E[e][0]], bx = vx[E[e][1]], by = vy[E[e][1]], l = hypot(bx - ax, by - ay), tx = (bx - ax) / l, ty = (by - ay) / l, t = (x - ax) * tx + (y - ay) * ty, n = -(x - ax) * ty + (y - ay) * tx; if (t > .5 * rho && t < l - .5 * rho && fabs(n) < eta) return 1; } return 0; }
typedef struct { long h; double x, y, m; } hp; static int cmp(const void *a, const void *b) { long d = ((hp *)a)->h - ((hp *)b)->h; return d > 0 ? 1 : d < 0 ? -1 : 0; }
static long hilbert(long n, long x, long y) { long d = 0; for (long s = n / 2; s > 0; s /= 2) { long rx = (x & s) > 0, ry = (y & s) > 0; d += s * s * ((3 * rx) ^ ry); if (!ry) { if (rx) { x = n - 1 - x; y = n - 1 - y; } long t = x; x = y; y = t; } } return d; }
static void add(double x, double y, double m) { if (m <= 0) return; px[N] = x; py[N] = y; pm[N++] = m; }
static void field(double x, double y, double *gx, double *gy, double *a, double *b) {   /* grad W and w = L' = a + i b (sum -m/(z-w)^2) */
  double sx = 0, sy = 0, wa = 0, wb = 0; for (long j = 0; j < N; j++) { double dx = x - px[j], dy = y - py[j], q = pm[j] / (dx * dx + dy * dy); sx += q * dx; sy += q * dy; if (a) { double q2 = q / (dx * dx + dy * dy); wa -= q2 * (dx * dx - dy * dy); wb += q2 * 2 * dx * dy; } }
  *gx = sx - x; *gy = sy - y; if (a) { *a = wa; *b = wb; } }
static int newton(double *x, double *y, double *mod, double *ang) { for (int it = 0; it < 40; it++) { double gx, gy, a, b; field(*x, *y, &gx, &gy, &a, &b); double hxx = a - 1, hyy = -a - 1, hxy = -b, D = hxx * hyy - hxy * hxy; double dx = -(hyy * gx - hxy * gy) / D, dy = -(-hxy * gx + hxx * gy) / D, d = hypot(dx, dy); if (d > .05) { dx *= .05 / d; dy *= .05 / d; } *x += dx; *y += dy; if (hypot(*x, *y) > r0) return 0; if (d < 1e-11) { *mod = hypot(a, b); *ang = atan2(b, a); return 1; } } return 0; }
int main(int argc, char **argv) {
  double h = .8; vx[0] = h; vy[0] = h; vx[1] = -h; vy[1] = h; vx[2] = -h; vy[2] = -h; vx[3] = h; vy[3] = -h; vx[4] = h + 1.6 * cos(M_PI / 4 + .15); vy[4] = h + 1.6 * sin(M_PI / 4 + .15);
  if (argc > 1 && atoi(argv[1]) == 1) { NV = NE = 7; r0 = 3.2; for (int i = 0; i < 6; i++) { vx[i] = 1.6 * cos(M_PI / 3 * i + .2); vy[i] = 1.6 * sin(M_PI / 3 * i + .2); E[i][0] = i; E[i][1] = (i + 1) % 6; } vx[6] = vy[6] = 0; E[6][0] = 0; E[6][1] = 6; }
  px = malloc(8 * 2000000); py = malloc(8 * 2000000); pm = malloc(8 * 2000000); N = 0; const int sub = 6;
  long K = (long)(r0 / s0) + 1; for (long i = -K; i <= K; i++) for (long j = -K; j <= K; j++) { double m = 0, cx = 0, cy = 0; for (int p = 0; p < sub; p++) for (int q = 0; q < sub; q++) { double x = (i + (p + .5) / sub - .5) * s0, y = (j + (q + .5) / sub - .5) * s0; if (hypot(x, y) > r0 || instrip(x, y)) continue; double k = kap(x, y); m += k; cx += k * x; cy += k * y; } if (m > 0) add(cx / m, cy / m, m * s0 * s0 / (sub * sub) / M_PI); }
  long nbulk = N; for (int e = 0; e < NE; e++) for (int sd = -1; sd <= 1; sd += 2) { double ax = vx[E[e][0]], ay = vy[E[e][0]], bx = vx[E[e][1]], by = vy[E[e][1]], l = hypot(bx - ax, by - ay), tx = (bx - ax) / l, ty = (by - ay) / l; double ds = argc > 2 ? .001 : .01; for (double t = ds / 2; t < l; t += ds) { double m = 0; for (int q = 0; q < 10; q++) { double n = sd * eta * (q + .5) / 10; m += kap(ax + t * tx - n * ty, ay + t * ty + n * tx) * eta / 10 * ds / M_PI; } add(ax + t * tx - sd * eta * ty, ay + t * ty + sd * eta * tx, m); } }
  if (argc > 2) { double R2 = atof(argv[2]), acc = .5; hp *H = malloc(sizeof(hp) * N); for (long j = 0; j < N; j++) { H[j].x = px[j]; H[j].y = py[j]; H[j].m = pm[j]; H[j].h = j < nbulk ? hilbert(1024, (long)((px[j] + r0 + .1) / s0), (long)((py[j] + r0 + .1) / s0)) : 100000000L + j; }
    qsort(H, N, sizeof(hp), cmp); long k = 0; for (long j = 0; j < N; j++) { acc += H[j].m * R2; while (acc >= 1) { px[k] = H[j].x + (H[j].h < 100000000L ? s0 * (.5 - acc / 3) : 0); py[k] = H[j].y; pm[k++] = 1 / R2; acc -= 1; } } N = k; printf("unit zeros: polynomial of degree %ld, R^2 = %.0f\n", N, R2); free(H); }
  double tot = 0; for (long j = 0; j < N; j++) tot += pm[j]; printf("points %ld, total mass %.4f (r0^2 = %.4f)\n", N, tot, r0 * r0);
  /* critical points inside the zero-free set: start Newton on a grid in the discs and in the half strips */
  static double cx[400], cy[400], cm[400], ca[400]; int nc = 0;
  for (double x = -r0; x < r0; x += .05) for (double y = -r0; y < r0; y += .05) { int in = instrip(x, y); for (int i = 0; i < NV; i++) if (hypot(x - vx[i], y - vy[i]) < rho) in = 1; if (!in) continue; double X = x, Y = y, m, a; if (!newton(&X, &Y, &m, &a)) continue; int in2 = 0; for (int i = 0; i < NV; i++) if (hypot(X - vx[i], Y - vy[i]) < .95 * rho) in2 = 1; for (int e = 0; e < NE; e++) { double ax = vx[E[e][0]], ay = vy[E[e][0]], bx = vx[E[e][1]], by = vy[E[e][1]], l = hypot(bx - ax, by - ay), tx = (bx - ax) / l, ty = (by - ay) / l, t = (X - ax) * tx + (Y - ay) * ty, n = -(X - ax) * ty + (Y - ay) * tx; if (t > .5 * rho && t < l - .5 * rho && fabs(n) < .75 * eta) in2 = 1; } if (!in2) continue; int d = 0; for (int c = 0; c < nc; c++) if (hypot(cx[c] - X, cy[c] - Y) < 1e-6) d = 1; if (!d && nc < 400) { cx[nc] = X; cy[nc] = Y; cm[nc] = m; ca[nc++] = a; } }
  printf("critical points in the discs D(v,.95 rho) and in the strips |y| < .75 eta: %d\n", nc);
  for (int c = 0; c < nc; c++) { if (cm[c] < 1) { int b = 0; for (int i = 1; i < NV; i++) if (hypot(cx[c] - vx[i], cy[c] - vy[i]) < hypot(cx[c] - vx[b], cy[c] - vy[b])) b = i; printf("  maximum %.4f %.4f  |w| %.3f  (distance %.4f to v%d)\n", cx[c], cy[c], cm[c], hypot(cx[c] - vx[b], cy[c] - vy[b]), b + 1); } }
  for (int c = 0; c < nc; c++) if (cm[c] > 1) { printf("  saddle  %.4f %.4f  |w| %.3f  ascending separatrices end at:", cx[c], cy[c], cm[c]); for (int sd = -1; sd <= 1; sd += 2) { double x = cx[c] + sd * 1e-4 * cos(-ca[c] / 2), y = cy[c] + sd * 1e-4 * sin(-ca[c] / 2), maxoff = 0; int end = -1; for (int it = 0; it < 4000; it++) { double g1, g2, k1, k2; field(x, y, &g1, &g2, 0, 0); double n = hypot(g1, g2), st = .01; for (int i = 0; i < nc; i++) if (cm[i] < 1 && hypot(x - cx[i], y - cy[i]) < .02) end = i; if (end >= 0) break; field(x + .5 * st * g1 / n, y + .5 * st * g2 / n, &k1, &k2, 0, 0); n = hypot(k1, k2); x += st * k1 / n; y += st * k2 / n; double o = 1e9; for (int e = 0; e < NE; e++) { double ax = vx[E[e][0]], ay = vy[E[e][0]], bx = vx[E[e][1]], by = vy[E[e][1]], l = hypot(bx - ax, by - ay), tx = (bx - ax) / l, ty = (by - ay) / l, t = (x - ax) * tx + (y - ay) * ty; if (t < 0) t = 0; if (t > l) t = l; o = fmin(o, hypot(x - ax - t * tx, y - ay - t * ty)); } maxoff = fmax(maxoff, o); }
      if (end >= 0) { int b = 0; for (int i = 1; i < NV; i++) if (hypot(cx[end] - vx[i], cy[end] - vy[i]) < hypot(cx[end] - vx[b], cy[end] - vy[b])) b = i; printf(" v%d (max distance to the edges %.4f)", b + 1, maxoff); } else printf(" ? (%.3f %.3f)", x, y); } printf("\n"); }
  return 0;
}
