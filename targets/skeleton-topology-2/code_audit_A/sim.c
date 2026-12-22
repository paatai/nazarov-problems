/* Hostile audit A, check 5: Monte Carlo for the skeleton of the gradient flow of
   U = log|f| - |z|^2/2, f = sum xi_k z^k/sqrt(k!) (Gaussian entire function).  Own code, written for this audit.

   Field: around every lattice point w (unit lattice) the Taylor coefficients of
   T_w f(u) = f(w+u) exp(-u conj(w) - |w|^2/2) are computed from 48 values on |u| = 1.2; then
   U(w+u) = log|T_w f(u)| - |u|^2/2 exactly.  Critical points: zeros of F = h' - conj(u) h, found by box
   subdivision with a derivative bound + Newton; the winding number of F along every unit cell is compared
   with #saddles - #maxima, that of h with #zeros.  Separatrices: Dormand-Prince 5(4) for the smooth field
   (|h|^2 u - h conj(h'))/(|h|^2+|h'|^2), positively proportional to -grad U.
   Output per run: counts of saddles, loop saddles, zeros in bulbs, degrees of maxima, loops of K, double edges.

   gcc -O3 -march=native -fcx-limited-range -fno-math-errno -o sim sim.c -lm
   ./sim seed0 nsamples                                                                             */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
typedef double complex cd;
#ifndef J
#define J 32
#define MC 48
#define RHO 1.2
#endif
#ifndef RG
#define RG 16            /* lattice centres with |w| <= RG+1.2 */
#endif
#define KMAX 640
#define RS 15.0          /* saddles traced in |z| < RS */
#define RM 10.5          /* maxima counted in |z| < RM */
#define RZ 10.5
static double RSV = RS, RGV = RG + 1.2;

/* ---------- random numbers (xoshiro256++, Box-Muller) ---------- */
static uint64_t S[4];
static uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t nxt(void) { uint64_t r = rotl(S[0] + S[3], 23) + S[0], t = S[1] << 17; S[2] ^= S[0]; S[3] ^= S[1]; S[1] ^= S[2]; S[0] ^= S[3]; S[2] ^= t; S[3] = rotl(S[3], 45); return r; }
static void seed(uint64_t s) { for (int i = 0; i < 4; i++) { s += 0x9e3779b97f4a7c15ULL; uint64_t z = s; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; S[i] = z ^ (z >> 31); } }
static double unif(void) { return ((nxt() >> 11) + 0.5) * 0x1.0p-53; }
static cd cgauss(void) { double r = sqrt(-log(unif())), t = 2 * M_PI * unif(); return r * cos(t) + I * r * sin(t); }   /* E|.|^2 = 1 */

/* ---------- field ---------- */
#define N1 (2 * RG + 5)
static cd xi[KMAX]; static cd co[N1][N1][J]; static char have[N1][N1];
static double isq[KMAX], lg[KMAX];
static cd tw[MC][MC];
static void init(void) {
  for (int k = 1; k < KMAX; k++) isq[k] = 1 / sqrt((double)k);
  for (int k = 0; k < KMAX; k++) lg[k] = 0.5 * lgamma(k + 1.0);
  for (int j = 0; j < MC; j++) for (int m = 0; m < MC; m++) { double a = -2 * M_PI * ((j * m) % MC) / MC; tw[j][m] = cos(a) + I * sin(a); }
}
/* f(z) exp(-|z|^2/2) */
static cd fw(cd z) {
  double r = cabs(z), r2 = r * r; int k0 = (int)(r2 - 9 * r - 25), k1 = (int)(r2 + 9.5 * r + 60);
  if (k0 < 0) k0 = 0;
  if (k1 > KMAX - 1) k1 = KMAX - 1;
  cd t;
  if (k0 == 0) t = exp(-r2 / 2);
  else { double a = carg(z); double m = exp(k0 * log(r) - lg[k0] - r2 / 2); double ph = fmod(k0 * a, 2 * M_PI); t = m * (cos(ph) + I * sin(ph)); }
  cd s = xi[k0] * t;
  for (int k = k0 + 1; k <= k1; k++) { t = t * z * isq[k]; s += xi[k] * t; }
  return s;
}
static cd (*FW)(cd) = NULL;      /* other functions f(z) exp(-|z|^2/2) for deterministic tests (models.c) */
static cd (*FL)(cd) = NULL;      /* or its complex logarithm; then every cell is normalised separately */
static void build(void) {
  memset(have, 0, sizeof have);
  for (int a = -RG - 2; a <= RG + 2; a++) for (int b = -RG - 2; b <= RG + 2; b++) {
    if (a * a + b * b > RGV * RGV) continue;
    cd w = a + I * b, v[MC]; double lref = FL ? creal(FL(w + 0.31 + 0.17 * I)) : 0;
    for (int m = 0; m < MC; m++) {
      double th = 2 * M_PI * m / MC; cd u = RHO * (cos(th) + I * sin(th));
      double im = cimag(u * conj(w));
      v[m] = (FL ? cexp(FL(w + u) - lref) : FW ? FW(w + u) : fw(w + u)) * exp(RHO * RHO / 2) * (cos(im) - I * sin(im));
    }
    double p = 1;
    for (int j = 0; j < J; j++) { cd s = 0; for (int m = 0; m < MC; m++) s += v[m] * tw[j][m]; co[a + RG + 2][b + RG + 2][j] = s / (MC * p); p *= RHO; }
    have[a + RG + 2][b + RG + 2] = 1;
  }
}
static cd *cell(cd z, cd *w) {
  int a = (int)floor(creal(z) + 0.5), b = (int)floor(cimag(z) + 0.5);
  if (abs(a) > RG + 2 || abs(b) > RG + 2 || !have[a + RG + 2][b + RG + 2]) return NULL;
  *w = a + I * b; return co[a + RG + 2][b + RG + 2];
}
static void h01(const cd *c, cd u, cd *h, cd *h1) { cd a = c[J - 1], b = 0; for (int j = J - 2; j >= 0; j--) { b = b * u + a; a = a * u + c[j]; } *h = a; *h1 = b; }
static void h03(const cd *c, cd u, cd *h, cd *h1, cd *h2, cd *h3) {
  cd a = c[J - 1], b = 0, d = 0, e = 0;
  for (int j = J - 2; j >= 0; j--) { e = e * u + d; d = d * u + b; b = b * u + a; a = a * u + c[j]; }
  *h = a; *h1 = b; *h2 = 2 * d; *h3 = 6 * e;
}
/* ---------- lists ---------- */
#define NMAX 4000
typedef struct { cd z; cd w; } pt;       /* w = (h'/h)' = L' at a critical point */
static pt sad[NMAX], mx[NMAX]; static cd ze[NMAX]; static int ns, nm, nz; static double Uof(cd z);
static double Uof(cd z) { cd w; cd *c = cell(z, &w); cd h, h1; h01(c, z - w, &h, &h1); return log(cabs(h)) - 0.5 * creal((z - w) * conj(z - w)); }

static int newtonF(const cd *c, cd *u, cd *wout) {
  cd x = *u;
  for (int it = 0; it < 40; it++) {
    cd h, h1, h2, h3; h03(c, x, &h, &h1, &h2, &h3);
    cd F = h1 - conj(x) * h, Fu = h2 - conj(x) * h1, Fb = -h;     /* F(x+d) = F + Fu d + Fb conj d */
    double D = creal(Fu * conj(Fu)) - creal(Fb * conj(Fb)); if (fabs(D) < 1e-300) return 0;
    cd d = (-F * conj(Fu) + conj(F) * Fb) / D;
    double ad = cabs(d); if (ad > 0.2) d *= 0.2 / ad;
    x += d; if (cabs(x) > 1.15) return 0;
    if (ad < 1e-13 * 10) { h03(c, x, &h, &h1, &h2, &h3); *u = x; *wout = h2 / h - (h1 / h) * (h1 / h); return 1; }
  }
  return 0;
}
static int newtonh(const cd *c, cd *u) {
  cd x = *u;
  for (int it = 0; it < 50; it++) { cd h, h1; h01(c, x, &h, &h1); if (cabs(h1) < 1e-300) return 0; cd d = -h / h1; double ad = cabs(d); if (ad > 0.2) d *= 0.2 / ad; x += d; if (cabs(x) > 1.15) return 0; if (ad < 1e-12) { *u = x; return 1; } }
  return 0;
}
static cd W0; static const cd *C0; static pt loc[200]; static int nloc; static cd zloc[100]; static int nzloc;
static void addcrit(cd u, cd w) { for (int i = 0; i < nloc; i++) if (cabs(loc[i].z - u) < 1e-7) return; if (nloc < 200) { loc[nloc].z = u; loc[nloc++].w = w; } }
static void addzero(cd u) { for (int i = 0; i < nzloc; i++) if (cabs(zloc[i] - u) < 1e-8) return; if (nzloc < 100) zloc[nzloc++] = u; }
static void recF(cd u, double hs) {      /* box centre u, half side hs */
  double r = hs * M_SQRT2; cd h, h1, h2, h3; h03(C0, u, &h, &h1, &h2, &h3);
  cd F = h1 - conj(u) * h, Fu = h2 - conj(u) * h1;
  double B = cabs(Fu) + cabs(h), M = (cabs(h3 - conj(u) * h2) + 2 * cabs(h1));
  if (cabs(F) > B * r + 1.5 * M * r * r) return;
  if (hs < 0.02) { cd x = u, w; if (newtonF(C0, &x, &w) && cabs(x - u) < 6 * r) addcrit(x, w); if (hs < 0.004) return; }
  double q = hs / 2; recF(u + q + I * q, q); recF(u - q + I * q, q); recF(u + q - I * q, q); recF(u - q - I * q, q);
}
static void rech(cd u, double hs) {
  double r = hs * M_SQRT2; cd h, h1, h2, h3; h03(C0, u, &h, &h1, &h2, &h3);
  if (cabs(h) > cabs(h1) * r + 1.0 * cabs(h2) * r * r + 0.5 * cabs(h3) * r * r * r) return;
  if (hs < 0.02) { cd x = u; if (newtonh(C0, &x) && cabs(x - u) < 6 * r) addzero(x); if (hs < 0.004) return; }
  double q = hs / 2; rech(u + q + I * q, q); rech(u - q + I * q, q); rech(u + q - I * q, q); rech(u - q - I * q, q);
}
static cd valF(cd u, int which) { cd h, h1; h01(C0, u, &h, &h1); return which ? h : h1 - conj(u) * h; }
static double dang(cd a, cd b) { return carg(b * conj(a)); }
static double seg(cd p, cd fp, cd q, cd fq, int which, int dep) {
  cd m = 0.5 * (p + q), fm = valF(m, which); double d1 = dang(fp, fm), d2 = dang(fm, fq);
  if (dep > 22 || (fabs(d1) < 0.5 && fabs(d2) < 0.5 && cabs(q - p) < 0.07)) return d1 + d2;
  return seg(p, fp, m, fm, which, dep + 1) + seg(m, fm, q, fq, which, dep + 1);
}
static int wind(int which) { cd v[5] = {-.5 - .5 * I, .5 - .5 * I, .5 + .5 * I, -.5 + .5 * I, -.5 - .5 * I}; double s = 0; for (int i = 0; i < 4; i++) s += seg(v[i], valF(v[i], which), v[i + 1], valF(v[i + 1], which), which, 0); return (int)lrint(s / (2 * M_PI)); }

static long badcells;
static void findall(void) {
  ns = nm = nz = 0;
  for (int a = -RG - 1; a <= RG + 1; a++) for (int b = -RG - 1; b <= RG + 1; b++) {
    if (!have[a + RG + 2][b + RG + 2]) continue;
    W0 = a + I * b; C0 = co[a + RG + 2][b + RG + 2]; nloc = nzloc = 0;
    recF(0, 0.5); rech(0, 0.5);
    int is = 0, im = 0, iz = 0;
    for (int i = 0; i < nloc; i++) { cd u = loc[i].z; if (creal(u) < -.5 || creal(u) >= .5 || cimag(u) < -.5 || cimag(u) >= .5) continue;
      pt p = {W0 + u, loc[i].w}; if (cabs(p.w) > 1) { is++; if (ns < NMAX) sad[ns++] = p; } else { im++; if (nm < NMAX) mx[nm++] = p; } }
    for (int i = 0; i < nzloc; i++) { cd u = zloc[i]; if (creal(u) < -.5 || creal(u) >= .5 || cimag(u) < -.5 || cimag(u) >= .5) continue; iz++; if (nz < NMAX) ze[nz++] = W0 + u; }
    if (wind(0) != is - im || wind(1) != iz) badcells++;
  }
}
/* ---------- tracing ---------- */
static cd Y(const cd *c, cd u, double sg) { cd h, h1; h01(c, u, &h, &h1); double a = creal(h * conj(h)), b = creal(h1 * conj(h1)); return sg * (a * u - h * conj(h1)) / (a + b); }
#define TOL 1e-9
#ifndef ITMAX
#define ITMAX 60000
#endif
/* sg=+1: forward (descending); returns index of the zero, or of the maximum for sg=-1; -1 left the grid, -2 no convergence.
   path: optional polyline */
static cd *Path; static int Np, NpMax;
static int trace(cd z, double sg) {
  double dt = 0.05; if (Path) { Np = 0; }
  for (int it = 0; it < ITMAX; it++) {
    cd w; cd *c = cell(z, &w); if (!c) return -1; cd u = z - w;
    if (Path && Np < NpMax) Path[Np++] = z;
    cd h, h1; h01(c, u, &h, &h1);
    if (sg > 0) {
      if (cabs(h) < 1e-3 * cabs(h1)) { cd x = u; if (newtonh(c, &x) && cabs(x - u) < 3e-3) { cd q = w + x; for (int i = 0; i < nz; i++) if (cabs(ze[i] - q) < 1e-6) { if (Path && Np < NpMax) Path[Np++] = ze[i]; return i; } return -3; } }
    } else {
      cd X = u - conj(h1 / h);
      if (cabs(X) < 2e-2) { cd x = u, ww; if (newtonF(c, &x, &ww)) { double mu = 1 - cabs(ww); if (mu > 0 && cabs(x - u) < 0.03 * mu) { cd q = w + x; for (int i = 0; i < nm; i++) if (cabs(mx[i].z - q) < 1e-6) { if (Path && Np < NpMax) Path[Np++] = mx[i].z; return i; } return -3; } } }
    }
    for (;;) {
      cd k1 = Y(c, u, sg);
      cd k2 = Y(c, u + dt * (k1 / 5), sg);
      cd k3 = Y(c, u + dt * (3. / 40 * k1 + 9. / 40 * k2), sg);
      cd k4 = Y(c, u + dt * (44. / 45 * k1 - 56. / 15 * k2 + 32. / 9 * k3), sg);
      cd k5 = Y(c, u + dt * (19372. / 6561 * k1 - 25360. / 2187 * k2 + 64448. / 6561 * k3 - 212. / 729 * k4), sg);
      cd k6 = Y(c, u + dt * (9017. / 3168 * k1 - 355. / 33 * k2 + 46732. / 5247 * k3 + 49. / 176 * k4 - 5103. / 18656 * k5), sg);
      cd un = u + dt * (35. / 384 * k1 + 500. / 1113 * k3 + 125. / 192 * k4 - 2187. / 6784 * k5 + 11. / 84 * k6);
      cd k7 = Y(c, un, sg);
      cd e = dt * (71. / 57600 * k1 - 71. / 16695 * k3 + 71. / 1920 * k4 - 17253. / 339200 * k5 + 22. / 525 * k6 - 1. / 40 * k7);
      double er = cabs(e) / TOL; double fac = er > 0 ? 0.9 * pow(er, -0.2) : 4; if (fac > 4) fac = 4; if (fac < 0.2) fac = 0.2;
      if (er <= 1 && cabs(un - u) < 0.35) { z = w + un; dt *= fac; if (dt > 2.5) dt = 2.5; break; }
      dt *= (er > 1 ? fac : 0.5);
    }
  }
  return -2;
}
/* zeros enclosed by the closed polyline P[0..n-1] */
static double windpoly(const cd *P, int n, cd q) { double s = 0; for (int i = 0; i < n; i++) { cd a = P[i] - q, b = P[(i + 1) % n] - q; s += carg(b * conj(a)); } return s / (2 * M_PI); }

#ifndef NOMAIN
int main(int argc, char **argv) {
  uint64_t s0 = strtoull(argv[1], 0, 10); long n = atol(argv[2]);
  init();
  long tsad = 0, tloop = 0, tunres = 0, tmax = 0, tmaxunres = 0, dhist[64] = {0}, tdouble = 0, tKloop = 0, tKe = 0, tz = 0, tzz = 0, empt = 0; double tarea = 0;
  long chist[64] = {0}; double minw2 = 9;
  static int za[NMAX][2], ma[NMAX][2]; static int deg[NMAX], unk[NMAX];
  for (long t = 0; t < n; t++) {
    seed(s0 + t); for (int k = 0; k < KMAX; k++) xi[k] = cgauss();
    build(); findall(); tarea += M_PI * RSV * RSV; 
    for (int i = 0; i < nz; i++) { tzz += cabs(ze[i]) < RSV; }
    memset(deg, 0, sizeof deg); memset(unk, 0, sizeof unk);
    int bad = 0;
    static int cntz[NMAX]; memset(cntz, 0, sizeof cntz);
    for (int i = 0; i < ns; i++) {
      za[i][0] = za[i][1] = ma[i][0] = ma[i][1] = -9;
      cd s = sad[i].z; if (cabs(s) > RSV) continue;
      double aw = carg(sad[i].w); cd eu = cexp(I * (M_PI - aw) / 2), es = cexp(-I * aw / 2); double ep = 1e-4;
      for (int k = 0; k < 2; k++) { double g = k ? -1 : 1; za[i][k] = trace(s + g * ep * eu, 1); ma[i][k] = trace(s + g * ep * es, -1); }
      tsad++;
      if (za[i][0] < 0 || za[i][1] < 0) tunres++;
      else { cntz[za[i][0]]++; cntz[za[i][1]]++;
        if (za[i][0] == za[i][1]) { tloop++;
          static cd P1[60000], P2[60000]; int n1, n2; Path = P1; NpMax = 60000; trace(s + ep * eu, 1); n1 = Np; Path = P2; trace(s - ep * eu, 1); n2 = Np; Path = NULL;
          static cd P[120000]; int m = 0; P[m++] = s; for (int q = 0; q < n1; q++) P[m++] = P1[q]; for (int q = n2 - 2; q >= 0; q--) P[m++] = P2[q];
          int inside = 0; for (int q = 0; q < nz; q++) if (q != za[i][0] && fabs(windpoly(P, m, ze[q])) > .5) inside++;
          printf("LOOP seed %lu saddle %.6f %.6f |w| %.4f zero %.6f %.6f zeros in bulb %d\n", (unsigned long)(s0 + t), creal(s), cimag(s), cabs(sad[i].w), creal(ze[za[i][0]]), cimag(ze[za[i][0]]), inside); if (!inside) empt++; } }
      for (int k = 0; k < 2; k++) { if (ma[i][k] >= 0) deg[ma[i][k]]++; else bad++; }
      if (cabs(s) < RM) { tKe++; if (ma[i][0] >= 0 && ma[i][0] == ma[i][1]) tKloop++; }
    }
    /* maxima */
    for (int i = 0; i < nm; i++) if (cabs(mx[i].z) < RM) {
      tmax++; int u = 0;
      for (int q = 0; q < ns; q++) if (cabs(sad[q].z) < RSV && (ma[q][0] < -1 || ma[q][1] < -1) && cabs(sad[q].z - mx[i].z) < 6) u = 1;
      if (u) { tmaxunres++; }
      dhist[deg[i] < 63 ? deg[i] : 63]++;
      if (deg[i] <= 2) { printf("DEG%d seed %lu max %.8f %.8f |w| %.8f unresolved nearby %d; saddles:", deg[i], (unsigned long)(s0 + t), creal(mx[i].z), cimag(mx[i].z), cabs(mx[i].w), u);
        for (int q = 0; q < ns; q++) for (int k = 0; k < 2; k++) if (ma[q][k] == i) printf(" (%.6f,%.6f |w|=%.6f zeros %d %d)", creal(sad[q].z), cimag(sad[q].z), cabs(sad[q].w), za[q][0], za[q][1]);
        printf("\n"); }
    }
    for (int i = 0; i < nz; i++) if (cabs(ze[i]) < RZ) { tz++; chist[cntz[i] < 63 ? cntz[i] : 63]++; }
    for (int i = 0; i < ns; i++) if (za[i][0] >= 0 && za[i][1] >= 0 && za[i][0] != za[i][1]) for (int q = 0; q < i; q++) if ((za[q][0] == za[i][0] && za[q][1] == za[i][1]) || (za[q][0] == za[i][1] && za[q][1] == za[i][0])) { tdouble++; printf("DOUBLE seed %lu saddles %.6f %.6f |w| %.4f and %.6f %.6f |w| %.4f\n", (unsigned long)(s0 + t), creal(sad[i].z), cimag(sad[i].z), cabs(sad[i].w), creal(sad[q].z), cimag(sad[q].z), cabs(sad[q].w)); }
    if ((t + 1) % 200 == 0 || t == n - 1) {
      printf("## samples %ld  saddles %ld  (per zero %.4f)  loop saddles %ld (zero-free bulb %ld)  unresolved descending %ld  bad cells %ld | maxima %ld (unresolved nearby %ld) deg:", t + 1, tsad, tzz ? (double)tsad / tzz : 0., tloop, empt, tunres, badcells, tmax, tmaxunres);
      double md = 0; for (int d = 0; d < 64; d++) md += d * (double)dhist[d]; for (int d = 0; d <= 12; d++) printf(" %d:%ld", d, dhist[d]);
      double mc = 0; for (int d = 0; d < 64; d++) mc += d * (double)chist[d];
      printf(" mean %.4f | saddles per basin mean %.4f | loops of K %ld of %ld edges | double edges %ld\n", md / tmax, mc / tz, tKloop, tKe, tdouble); fflush(stdout);
    }
  }
  return 0;
}
#endif
