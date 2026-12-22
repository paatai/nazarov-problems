/* Curated by Paata Ivanisvili
   Value functions U_J of the report blind_reconstruction_A_twosided.md on a lattice.
   Coordinates u = x1+x2, v = x1-x2; the square |x1|+|x2| <= 1 is [-1,1]^2 in (u,v), (N+1)^2 points.
   Outside the open square U_J = M - Cc|x1| (Lemma 3.2(C)); "Cc" always means the product C*c_J. */
#include <math.h>
#include <stdlib.h>

static double outer(int N, double M, double Cc, int i, int j) {
  return M - Cc * fabs(-1.0 + (i + j) * (1.0 / N));
}

static double val(const double *f, int N, double M, double Cc, int i, int j) {
  if (i >= 0 && i <= N && j >= 0 && j <= N) return f[i * (N + 1) + j];
  return outer(N, M, Cc, i, j);
}

/* start function: obstacle -Cc|x1| inside, M-Cc|x1| on the boundary */
void init(double *f, int N, double M, double Cc) {
  for (int i = 0; i <= N; i++)
    for (int j = 0; j <= N; j++) {
      int b = (i == 0 || i == N || j == 0 || j == N);
      f[i * (N + 1) + j] = outer(N, b ? M : 0.0, Cc, i, j);
    }
}

/* f := max(f, S) with S the supremum over sign splits (moves along the axes u and v), including points outside */
void split(double *f, int N, const double *f1, double M1, double C1, const double *f2, double M2, double C2) {
  for (int i = 1; i < N; i++)
    for (int j = 1; j < N; j++) {
      double b = f[i * (N + 1) + j];
      for (int k = -2 * N; k <= 2 * N; k++) {
        double p = .5 * (val(f1, N, M1, C1, i + k, j) + val(f2, N, M2, C2, i - k, j));
        double q = .5 * (val(f1, N, M1, C1, i, j + k) + val(f2, N, M2, C2, i, j - k));
        if (p > b) b = p;
        if (q > b) b = q;
      }
      f[i * (N + 1) + j] = b;
    }
}

/* concave envelope of n values with stride s, in place; returns the largest increase */
static double hull(double *a, int n, int s, int *st) {
  int m = 0;
  double inc = 0;
  for (int k = 0; k < n; k++) {
    while (m >= 2) {
      int p = st[m - 2], q = st[m - 1];
      if ((a[q * s] - a[p * s]) * (k - p) <= (a[k * s] - a[p * s]) * (q - p)) m--;
      else break;
    }
    st[m++] = k;
  }
  for (int r = 0; r + 1 < m; r++)
    for (int k = st[r] + 1; k < st[r + 1]; k++) {
      double t = a[st[r] * s] + (a[st[r + 1] * s] - a[st[r] * s]) * (k - st[r]) / (double)(st[r + 1] - st[r]);
      if (t - a[k * s] > inc) inc = t - a[k * s];
      if (t > a[k * s]) a[k * s] = t;
    }
  return inc;
}

/* least function >= f that is concave in u and in v; alternating envelopes; returns the number of rounds */
int envelope(double *f, int N, double tol, int maxit) {
  int *st = malloc((N + 1) * sizeof(int)), it;
  for (it = 0; it < maxit; it++) {
    double inc = 0;
    for (int j = 1; j < N; j++) inc = fmax(inc, hull(f + j, N + 1, N + 1, st));
    for (int i = 1; i < N; i++) inc = fmax(inc, hull(f + i * (N + 1), N + 1, 1, st));
    if (inc < tol) break;
  }
  free(st);
  return it;
}

/* largest value of (f1(x+y)+f2(x-y))/2 - f(x) over lattice points x of the open square and lattice y = (k,l)
   with kl >= 0, (k,l) != 0, |k|,|l| <= 2N (all moves |dx2| <= |dx1|, points outside the square included) */
double cone_violation(const double *f, int N, const double *f1, double M1, double C1, const double *f2, double M2, double C2) {
  double w = -1e300;
  for (int i = 1; i < N; i++)
    for (int j = 1; j < N; j++)
      for (int k = 0; k <= 2 * N; k++)
        for (int l = 0; l <= 2 * N; l++) {
          if (k == 0 && l == 0) continue;
          double p = .5 * (val(f1, N, M1, C1, i + k, j + l) + val(f2, N, M2, C2, i - k, j - l));
          double q = .5 * (val(f1, N, M1, C1, i - k, j - l) + val(f2, N, M2, C2, i + k, j + l));
          double e = fmax(p, q) - f[i * (N + 1) + j];
          if (e > w) w = e;
        }
  return w;
}

/* one step of value iteration, g = max(f, sup_y (f1(x+y)+f2(x-y))/2), y = (k,l), |k|,|l| <= L,
   cone = 1: kl >= 0 (multipliers in [-1,1]); cone = 0: kl = 0 (signs); returns the largest increase */
double sweep(double *g, const double *f, int N, const double *f1, double M1, double C1, const double *f2, double M2, double C2, int cone, int L) {
  double inc = 0;
  for (int i = 1; i < N; i++)
    for (int j = 1; j < N; j++) {
      double b0 = f[i * (N + 1) + j], b = b0;
      for (int k = -L; k <= L; k++)
        for (int l = -L; l <= L; l++) {
          if (cone ? (long)k * l < 0 : k * l != 0) continue;
          double t = .5 * (val(f1, N, M1, C1, i + k, j + l) + val(f2, N, M2, C2, i - k, j - l));
          if (t > b) b = t;
        }
      g[i * (N + 1) + j] = b;
      if (b - b0 > inc) inc = b - b0;
    }
  return inc;
}
