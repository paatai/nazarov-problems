/* Hostile audit A, check 3c: verification, with an a-priori rounding error bound, of a loop saddle with n zeros in its
   bulb for ONE explicit finite set of zeros; it does not use the asymptotic argument of Section 7(b).

   For ANY b_1..b_n in the unit disc, symmetric under conjugation, and R^2 = n+1/2, the circle |z|=1 is invariant for
   u = log|(z-1) prod (z-b_j)(1-conj(b_j)z)| - R^2|z|^2/2 (exact identity), and with z = e^{i theta}
      q(theta) = d_theta u = (1/2)cot(theta/2) + S(theta),   S = sum Im k_j(z),  k_j(z) = (1+conj(b_j)z)/(1-conj(b_j)z),
      S' = sum Re[2 conj(b_j) z/(1-conj(b_j)z)^2],  |S'| <= L1 = sum 2 rho_j/|1-conj(b_j)z|^2,
      |S''| <= L2 = sum 2 rho_j (1+rho_j)/|1-conj(b_j)z|^3,      d_rr u(-1) = -(2n+1) - q'(pi).
   Hence: q > 0 on (0,pi) and -q'(pi) > 2n+1 imply: -1 is a nondegenerate saddle, its descending separatrices are the
   two open half circles, both end at the simple zero 1, the bulb is the unit disc and contains exactly b_1..b_n.
   Steps: (i) on [0,t0]: S >= -t0*sup L1 and cot is large; (ii) on [t0,pi-t1]: grid, q >= q(grid) - L1*h;
   (iii) on [pi-t1,pi]: S' <= S'(pi) + t1*sup L2 < 0 and the cot term decreases, q(pi) = 0.
   Rounding: a term 2q/d2 is computed with an absolute error < 1e-14 (|2q/d2| + 2 rho/d2), so the sum has an absolute
   error < 1e-12 (sum of absolute values + L1); this is subtracted.  The b_j are the doubles read from the file (exact dyadics);
   the lower half of the set is DEFINED as the conjugate of the upper half.                                          */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double x[20000], y[20000], rh[20000]; static int m;                    /* one of each conjugate pair, y > 0 */
static double S, Sa, L1, L2, D1;                                              /* sum, sum of abs, bounds, derivative */
static void ev(double th, double slack) {      /* slack: L1, L2 valid for |theta'-th| <= slack */
  double c = cos(th), s = sin(th); S = Sa = L1 = L2 = D1 = 0;
  for (int j = 0; j < m; j++) for (int k = 0; k < 2; k++) {
    double b1 = x[j], b2 = k ? y[j] : -y[j];                                  /* conj(b) = b1 + i b2 */
    double p = b1 * c - b2 * s, q = b1 * s + b2 * c;                          /* conj(b) z = p + i q */
    double d2 = (1 - p) * (1 - p) + q * q, t = 2 * q / d2; S += t; Sa += fabs(t);
    /* 2w/(1-w)^2, w = p+iq : numerator 2w conj((1-w)^2) */
    double e1 = (1 - p) * (1 - p) - q * q, e2 = -2 * (1 - p) * q; D1 += 2 * (p * e1 + q * e2) / (d2 * d2);
    double d = sqrt(d2) * (1 - 1e-12) - rh[j] * slack; if (d <= 0) { L1 = L2 = INFINITY; return; }
    L1 += 2 * rh[j] / (d * d); L2 += 2 * rh[j] * (1 + rh[j]) / (d * d * d);
  }
  L1 *= 1 + 1e-10; L2 *= 1 + 1e-10;
}
int main(int argc, char **argv) {
  FILE *F = fopen(argv[1], "r"); double a, b; int n = 0; m = 0; while (fscanf(F, "%lf %lf", &a, &b) == 2) { n++; if (b > 0) { x[m] = a; y[m] = b; rh[m] = hypot(a, b) * (1 + 1e-14); m++; } } fclose(F);
  if (2 * m != n) { printf("file is not a set of conjugate pairs\n"); return 1; }
  double rmax = 0; for (int j = 0; j < m; j++) if (rh[j] > rmax) rmax = rh[j]; printf("n = %d zeros in the disc, max |b_j| = %.6f\n", n, rmax); if (rmax >= 1) return 1;
  int ok = 1; const double pi = M_PI;
  /* (iii) */
  double t1 = 1e-3; ev(pi, 0); double err = 1e-12 * (L1 + 1); double dq = -0.25 + D1; double top = -dq - err; printf("-q'(pi) = %.6f (error < %.1e),  2n+1 = %d,  d_rr u(-1) >= %.6f\n", -dq, err, 2 * n + 1, top - (2 * n + 1)); if (!(top > 2 * n + 1)) ok = 0;
  ev(pi, t1); while (!(D1 + err + L2 * t1 < 0)) { t1 /= 2; ev(pi, t1); if (t1 < 1e-9) { ok = 0; break; } } printf("(iii) S' < 0 on [pi-t1,pi] with t1 = %.3e: %s\n", t1, ok ? "yes" : "NO");
  /* (i) */
  double t0 = 1e-2; ev(0, t0); while (!(0.5 / tan(t0 / 2) * (1 - 1e-12) - L1 * t0 > 0)) { t0 /= 2; ev(0, t0); } printf("(i)   q > 0 on (0,t0], t0 = %.3e\n", t0);
  /* (ii) */
  double th = t0, mn = INFINITY; long cnt = 0; double h = 1e-3;
  while (th < pi - t1) { 
    for (;;) { ev(th, h); double er = 1e-12 * (Sa + L1 + 1), v = S - er + 0.5 / tan((th + h) / 2); if (th + h > pi) v = S - er - h; double low = v - L1 * h; if (low > 0) { if (v - L1 * h < mn) mn = v - L1 * h; break; } h /= 2; if (h < 1e-12) { printf("FAILED at theta = %.12f\n", th); return 1; } }
    th += h * (1 - 1e-9); h *= 1.6; cnt++; }
  printf("(ii)  q > 0 on [t0,pi-t1]: yes, %ld steps, smallest certified lower bound %.3e\n", cnt, mn);
  printf("%s\n", ok ? "VERIFIED: loop saddle at -1 with exactly n zeros in the bulb" : "NOT VERIFIED"); return 0;
}
