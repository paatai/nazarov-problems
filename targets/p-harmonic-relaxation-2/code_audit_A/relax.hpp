// Audit A: common code. Graph with interior vertices 0..n-1; boundary neighbours are given per interior vertex as
// (value, multiplicity), so that "many boundary neighbours" is exact. Independent of the constructor's code.
#pragma once
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <random>
#include <string>
#include <utility>
#include <limits>
using std::vector; using std::pair;

static inline double phi(double x, double p) {
  if (x == 0) return 0;
  if (p == 2.0) return x;
  if (p == 3.0) return x * std::fabs(x);
  if (p == 5.0) { double y = x * x; return y * y * (x > 0 ? 1 : -1); }
  double a = std::pow(std::fabs(x), p - 1);
  return x > 0 ? a : -a;
}

struct Graph {
  int n = 0;
  vector<vector<int>> nb;                    // interior neighbours
  vector<vector<pair<double, double>>> bd;   // (boundary value, multiplicity)
  Graph(int n_ = 0) : n(n_), nb(n_), bd(n_) {}
  void edge(int u, int v) {
    if (u == v) return;
    for (int w : nb[u]) if (w == v) return;
    nb[u].push_back(v); nb[v].push_back(u);
  }
  double EI2() const { double s = 0; for (auto &a : nb) s += a.size(); return s; }
  double D() const { return std::max(1.0, EI2() / n); }
};

// zero of y -> sum_v phi(y - f(v)) + sum_b m_b phi(y - b); robust bracketing (bisection safeguarded Newton)
static double pmean(const Graph &g, const vector<double> &F, int u, double p) {
  static thread_local vector<double> x, w;
  x.clear(); w.clear();
  for (int v : g.nb[u]) { x.push_back(F[v]); w.push_back(1); }
  for (auto &b : g.bd[u]) { x.push_back(b.first); w.push_back(b.second); }
  int m = x.size();
  double lo = x[0], hi = x[0], sx = 0, sw = 0;
  for (int i = 0; i < m; i++) { lo = std::min(lo, x[i]); hi = std::max(hi, x[i]); sx += w[i] * x[i]; sw += w[i]; }
  if (hi == lo) return lo;
  double y = sx / sw;
  if (p == 2.0) return y;
  if (y <= lo || y >= hi) y = 0.5 * (lo + hi);
  double width = hi - lo;
  for (int it = 0; it < 200; it++) {
    double s = 0, d = 0;
    for (int i = 0; i < m; i++) {
      double t = y - x[i];
      if (t == 0) { if (p < 2) d = std::numeric_limits<double>::infinity(); continue; }
      double f = phi(t, p); s += w[i] * f; d += w[i] * (p - 1) * f / t;
    }
    if (s == 0) return y;
    if (s > 0) hi = y; else lo = y;
    if (hi - lo <= 4e-16 * (std::fabs(y) + 1e-300) || hi - lo < 1e-300) break;
    double yn = (std::isfinite(d) && d > 0) ? y - s / d : 0.5 * (lo + hi);
    // force bisection if Newton leaves the bracket or the bracket does not shrink fast enough
    if (!(yn > lo && yn < hi) || (it % 4 == 3 && hi - lo > 0.25 * width)) yn = 0.5 * (lo + hi);
    if (it % 4 == 3) width = hi - lo;
    if (std::fabs(yn - y) <= 1e-16 * std::fabs(y)) { y = yn; break; }
    y = yn;
  }
  return y;
}

// dense linear solve (partial pivoting), A is row-major n x n, destroyed
static bool lin_solve(vector<double> &A, vector<double> &b, int n) {
  for (int k = 0; k < n; k++) {
    int pv = k; for (int i = k + 1; i < n; i++) if (std::fabs(A[i * n + k]) > std::fabs(A[pv * n + k])) pv = i;
    if (A[pv * n + k] == 0) return false;
    if (pv != k) { for (int j = 0; j < n; j++) std::swap(A[k * n + j], A[pv * n + j]); std::swap(b[k], b[pv]); }
    double inv = 1 / A[k * n + k];
    for (int i = k + 1; i < n; i++) {
      double f = A[i * n + k] * inv; if (f == 0) continue;
      for (int j = k; j < n; j++) A[i * n + j] -= f * A[k * n + j];
      b[i] -= f * b[k];
    }
  }
  for (int i = n - 1; i >= 0; i--) { double s = b[i]; for (int j = i + 1; j < n; j++) s -= A[i * n + j] * b[j]; b[i] = s / A[i * n + i]; }
  return true;
}

// solve F = M F + lam on I by damped Newton for the nonexpansive map T(F) = M F + lam. Returns sup-residual.
static double solve_barrier(const Graph &g, double p, double lam, vector<double> &F, int maxit = 400, double tol = 1e-13) {
  int n = g.n; vector<double> T(n), r(n), J, d, G(n), Tn(n);
  auto resid = [&](const vector<double> &X, vector<double> &TT) { double m = 0; for (int u = 0; u < n; u++) { TT[u] = pmean(g, X, u, p) + lam; m = std::max(m, std::fabs(X[u] - TT[u])); } return m; };
  double res = resid(F, T);
  double target = tol * std::max(lam, 1e-3);
  if (lam > 0) target = std::min(target, 1e-7 * lam);
  target = std::max(target, 3e-16);
  double shift = 0;
  for (int it = 0; it < maxit && res > target; it++) {
    J.assign(n * n, 0.0); d.assign(n, 0.0);
    for (int u = 0; u < n; u++) {
      double m = T[u] - lam, tot = 0, mx = 0;
      double eta = 1e-9 * res + 1e-18;
      vector<double> w(g.nb[u].size());
      for (size_t i = 0; i < w.size(); i++) { w[i] = std::pow(std::fabs(m - F[g.nb[u][i]]) + eta, p - 2); mx = std::max(mx, w[i]); }
      double wb = 0; for (auto &b : g.bd[u]) wb += b.second * std::pow(std::fabs(m - b.first) + eta, p - 2);
      for (double x : w) tot += x; tot += wb;
      J[u * n + u] = 1 + shift;
      for (size_t i = 0; i < w.size(); i++) J[u * n + g.nb[u][i]] -= w[i] / tot;
      d[u] = T[u] - F[u];
    }
    if (!lin_solve(J, d, n)) { shift = shift == 0 ? 1e-12 : shift * 10; continue; }
    double al = 1; bool ok = false;
    for (int k = 0; k < 40; k++, al *= 0.5) {
      for (int u = 0; u < n; u++) G[u] = F[u] + al * d[u];
      double rn = resid(G, Tn);
      if (rn < res * (1 - 0.1 * al)) { F = G; T = Tn; res = rn; ok = true; break; }
    }
    if (!ok) { // Gauss-Seidel sweeps as fallback
      for (int s = 0; s < 20; s++) for (int u = 0; u < n; u++) F[u] = pmean(g, F, u, p) + lam;
      double rn = resid(F, T);
      if (rn >= res * 0.999999 && it > 60) { res = rn; break; }
      res = rn;
    }
  }
  return res;
}
