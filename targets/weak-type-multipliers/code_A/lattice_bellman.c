/* Curated by Paata Ivanisvili
   Numerical evidence (not a proof): Bellman functions of the dyadic A_1(Q) weak-type problem on a lattice, +-1 moves against |eps|<=1 moves.
   Usage: lattice_bellman MODE N Kw Q H
     MODE 1: one-sided level set {psi>=1}.  State p,q in {0,h,...,Nh} (penalty scaled to 1, mesh H=h), target p=0 or q=0, value there w-|p-q|m.
     MODE 2: two-sided level set {|psi|>=1}. State p,q in {0,1/N,...,1}, penalty K=N*H, target = boundary of the square, value there w-K|p-q|m.
   w takes the values 1,1+hs,...,Q (Kw steps), m=1; for w>Q the infimum is raised to w/Q (rule m=min(m_+,m_-), w<=Qm at every node).
   All strategies on the lattice are genuine strategies, so both arrays are lower bounds of the true functions, up to rounding.
   Output: number of iterations and the largest gain of |eps|<=1 moves over the converged +-1 function. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int N, Kw, MODE; static double hs, Q, H;
#define IDX(i,j,k) (((i)*(N+1)+(j))*(2*Kw+1)+(k))
static int bd(int i, int j) { return i == 0 || j == 0 || (MODE == 2 && (i == N || j == N)); }
static void setext(double *v, int i, int j) { for (int k = Kw + 1; k <= 2 * Kw; k++) v[IDX(i,j,k)] = (1 + k * hs) / Q * v[IDX(i,j,Kw)]; }
static double upd(double *v, int i, int j, int k, double best) {
  double d = best - v[IDX(i,j,k)]; if (d > 0) { v[IDX(i,j,k)] = best; if (k == Kw) setext(v, i, j); return d; } return 0; }
static double sweep(double *v, int eps) {
  double ch = 0;
  for (int i = 1; i < N; i++) for (int j = 1; j < N; j++) for (int k = 0; k <= Kw; k++) {
    double best = v[IDX(i,j,k)]; int am = i < N - i ? i : N - i, cm = j < N - j ? j : N - j;
    for (int a = 0; a <= am; a++) for (int b = -k; b <= k; b++) { if (a == 0 && b <= 0) continue; double t = 0.5 * (v[IDX(i+a,j,k+b)] + v[IDX(i-a,j,k-b)]); if (t > best) best = t; }
    for (int c = 1; c <= cm; c++) for (int b = -k; b <= k; b++) { double t = 0.5 * (v[IDX(i,j+c,k+b)] + v[IDX(i,j-c,k-b)]); if (t > best) best = t; }
    if (eps) for (int a = 1; a <= am; a++) for (int c = 1; c <= cm; c++) for (int b = -k; b <= k; b++) { double t = 0.5 * (v[IDX(i+a,j-c,k+b)] + v[IDX(i-a,j+c,k-b)]); if (t > best) best = t; }
    double d = upd(v, i, j, k, best); if (d > ch) ch = d; }
  return ch; }
int main(int argc, char **argv) {
  if (argc < 6) return 1;
  MODE = atoi(argv[1]); N = atoi(argv[2]); Kw = atoi(argv[3]); Q = atof(argv[4]); H = atof(argv[5]); hs = Kw ? (Q - 1) / Kw : 0;
  size_t n = (size_t)(N + 1) * (N + 1) * (2 * Kw + 1); double *v = malloc(n * sizeof *v), *u = malloc(n * sizeof *u);
  for (int i = 0; i <= N; i++) for (int j = 0; j <= N; j++) { for (int k = 0; k <= Kw; k++) { double c = -H * abs(i - j); v[IDX(i,j,k)] = bd(i, j) ? 1 + k * hs + c : c; } setext(v, i, j); }
  int it; for (it = 0; it < 20000; it++) if (sweep(v, 0) < 1e-13) break;
  for (size_t s = 0; s < n; s++) u[s] = v[s];
  int it2; for (it2 = 0; it2 < 20000; it2++) if (sweep(u, 1) < 1e-13) break;
  double md = 0; for (size_t s = 0; s < n; s++) if (u[s] - v[s] > md) md = u[s] - v[s];
  printf("%s Q=%g N=%d Kw=%d H=%g: +-1 iteration converged after %d sweeps; max(V_eps - V_pm) = %.3g after %d further sweeps\n", MODE == 1 ? "one-sided" : "two-sided", Q, N, Kw, H, it, md, it2);
  return 0; }
