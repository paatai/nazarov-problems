// Curated by Paata Ivanisvili
// Rows  U(eta min(d,1)) <= Y d^2+B d h+X h^2+J d h^2+P h^3+C h^4 (all real d,h): float LP (simplex on the dual, columns = points (d,h)) and rigorous verification.
// Identity used in the verification: poly-U = C(h^2+P h/(2C)+t d)^2 + a h^2+(B-P t) d h+(Y-C t^2-U/d^2) d^2 ,  a = X-P^2/(4C)+(J-2Ct) d.
// For each interval of d one t is chosen; the rest is positive if a>0 and 4 a (Y-C t^2-sup U/d^2) > (B-P t)^2 at both end points (a affine in d).
// sup U/d^2: increasing for d<=1 (U(x)/x^2=int_0^1 v/(1-vx)dv), and U(eta)/d^2 decreasing for d>=1.   |d|>=10: t=J/(2C).
#pragma once
#include "ival.hpp"
// ==== part used by the verifier
inline I U_(const I &x) { return -Log(I(1) - x) - x; }
inline double Uf(double x) { return -std::log1p(-x) - x; }
inline bool verify_row(const double *k) {  // k: integers, xi,Y,B,X,J,P,C times 10^7
  double e7 = 1e7;
  I xi = C<I>(k[0], e7), Y = C<I>(k[1], e7), B = C<I>(k[2], e7), X = C<I>(k[3], e7), J = C<I>(k[4], e7), P = C<I>(k[5], e7), Cc = C<I>(k[6], e7),
    eta = I(1) - xi;
  double f[7];
  for (int i = 0; i < 7; i++) f[i] = k[i] / e7;
  double et = 1 - f[0];
  if (!(Cc > I(0)) || k[4] < 0) return false;
  I base = X - P * P / (I(4) * Cc);
  if (!(base > I(0))) return false;
  double bf = f[3] - f[5] * f[5] / (4 * f[6]);
  {
    I t = J / (I(2) * Cc);
    for (int s = 0; s < 2; s++) {
      I r = (s ? U_(I(-10) * eta) : U_(eta)) / I(100);
      I b = Y - r - Cc * t * t, m = B - P * t;
      if (!(b > I(0)) || !(I(4) * base * b > m * m)) return false;
    }
  }
  struct Q {
    double a, b;
    int d;
  };
  std::vector<Q> st;
  for (int i = -80; i < 80; i++) st.push_back({i / 8., (i + 1) / 8., 0});
  auto rf = [&](double d) { return std::fabs(d) < 1e-7 ? et * et / 2 : Uf(et * std::min(d, 1.)) / (d * d); };
  while (!st.empty()) {
    Q z = st.back();
    st.pop_back();
    double r = z.b <= 1 ? rf(z.b) : rf(z.a);
    auto mar = [&](double t) {
      double a = bf + std::min((f[4] - 2 * f[6] * t) * z.a, (f[4] - 2 * f[6] * t) * z.b), b = f[1] - r - f[6] * t * t;
      if (b <= 0 || a <= 0) return -1e9 + std::min(a, 0.) * 1e6 + std::min(b, 0.) * 1e6;
      return 4 * a * b - (f[2] - f[5] * t) * (f[2] - f[5] * t);
    };
    double t1 = std::fabs(f[5]) > 1e-9 ? f[2] / f[5] : 0, t2 = f[4] / (2 * f[6]), l = std::min(std::min(t1, t2), 0.) - .6,
           h = std::max(std::max(t1, t2), 0.) + .6, bt = t2, bm = -1e300;
    if (h - l > 30) {
      l = -15;
      h = 15;
    }
    for (int lev = 0; lev < 5; lev++) {
      int K = lev ? 16 : 160;
      double w = (h - l) / K;
      for (int i = 0; i <= K; i++) {
        double t = l + w * i, m = mar(t);
        if (m > bm) {
          bm = m;
          bt = t;
        }
      }
      l = bt - w;
      h = bt + w;
    }
    bool ok = false;
    if (bm > 0) {
      I t = pt(bt), R;
      if (z.b <= 1) {
        if (z.b == 0) R = eta * eta / I(2);
        else {
          I x = eta * pt(z.b);
          R = U_(x) / (pt(z.b) * pt(z.b));
        }
      } else R = U_(eta) / (pt(z.a) * pt(z.a));
      I b = Y - R - Cc * t * t, m = B - P * t, a1 = base + (J - I(2) * Cc * t) * pt(z.a), a2 = base + (J - I(2) * Cc * t) * pt(z.b);
      ok = b > I(0) && a1 > I(0) && a2 > I(0) && I(4) * a1 * b > m * m && I(4) * a2 * b > m * m;
    }
    if (ok) continue;
    if (z.d > 12) return false;
    double m = .5 * (z.a + z.b);
    st.push_back({z.a, m, z.d + 1});
    st.push_back({m, z.b, z.d + 1});
  }
  return true;
}
// ==== part used only by the search: linear program  minimise c.x subject to a_i.x >= b_i ; x=(Y,B,X,J,P,C)
inline bool solve6(double A[6][6], double *r) {
  for (int c = 0; c < 6; c++) {
    int p = c;
    for (int i = c + 1; i < 6; i++)
      if (std::fabs(A[i][c]) > std::fabs(A[p][c])) p = i;
    if (std::fabs(A[p][c]) < 1e-13) return false;
    if (p != c) {
      for (int j = 0; j < 6; j++) std::swap(A[p][j], A[c][j]);
      std::swap(r[p], r[c]);
    }
    for (int i = 0; i < 6; i++)
      if (i != c) {
        double f = A[i][c] / A[c][c];
        if (f != 0) {
          for (int j = c; j < 6; j++) A[i][j] -= f * A[c][j];
          r[i] -= f * r[c];
        }
      }
  }
  for (int i = 0; i < 6; i++) r[i] /= A[i][i];
  return true;
}
struct Col {
  double a[6], b;
};
struct RowGrid {
  std::vector<double> d, h;
  RowGrid() {
    auto add = [](std::vector<double> &v, double a, double b, int n) {
      for (int i = 0; i < n; i++) v.push_back(a + (b - a) * i / (n - 1));
    };
    add(d, -10, -1.7, 10);
    add(d, -1.6, .7, 60);
    add(d, .72, 1.0, 22);
    add(d, 1.02, 1.6, 14);
    add(d, 1.8, 10, 9);
    add(h, -7, -1.4, 9);
    add(h, -1.35, 1.8, 90);
    add(h, 1.9, 7, 10);
  }
};
inline bool row_lp(double xi, const double *c, double *x) {
  static RowGrid G;
  double et = 1 - xi;
  std::vector<double> U;
  for (double d : G.d) U.push_back(Uf(et * std::min(d, 1.)));
  std::vector<Col> B(6);
  double lam[6];
  for (int k = 0; k < 6; k++) {
    std::memset(&B[k], 0, sizeof(Col));
    B[k].a[k] = c[k] >= 0 ? 1 : -1;
    B[k].b = -200;
  }
  for (int it = 0; it < 400; it++) {
    double A[6][6], r[6];
    for (int i = 0; i < 6; i++) {
      for (int j = 0; j < 6; j++) A[i][j] = B[i].a[j];
      r[i] = B[i].b;
    }
    if (!solve6(A, r)) return false;
    std::memcpy(x, r, sizeof(double) * 6);
    Col e;
    double worst = 1e-7;
    bool found = false;
    auto tr = [&](const Col &q) {
      double v = q.b;
      for (int j = 0; j < 6; j++) v -= q.a[j] * x[j];
      if (v > worst) {
        worst = v;
        e = q;
        found = true;
      }
    };
    {
      Col q;
      std::memset(&q, 0, sizeof q);
      q.a[3] = 1;
      q.b = 0;
      tr(q);
      std::memset(&q, 0, sizeof q);
      q.a[5] = 1;
      q.b = 1e-3;
      tr(q);
    }
    double wd = 0, wh = 0;
    bool pt_ = false;
    for (size_t i = 0; i < G.d.size(); i++) {
      double d = G.d[i], c0 = x[0] * d * d - U[i], c1 = x[1] * d, c2 = x[2] + x[3] * d, c3 = x[4], c4 = x[5];
      for (double h : G.h) {
        double v = -(c0 + h * (c1 + h * (c2 + h * (c3 + h * c4)))), s = d * d + h * h;
        if (v > worst * s && s > 1e-6) {
          worst = v / s;
          wd = d;
          wh = h;
          pt_ = true;
        }
      }
    }
    if (pt_) {
      for (int k = 0; k < 6; k++) {
        double st = .02 / std::pow(2, k);
        double bv = -1e9, bd = wd, bh = wh;
        for (int i = -1; i <= 1; i++)
          for (int j = -1; j <= 1; j++) {
            double d = wd + i * st, h = wh + j * st;
            if (wd <= 1 && d > 1) d = 1;
            double s = d * d + h * h;
            if (s < 1e-6) continue;
            double v = -(x[0] * d * d + x[1] * d * h + x[2] * h * h + x[3] * d * h * h + x[4] * h * h * h + x[5] * h * h * h * h -
                         Uf(et * std::min(d, 1.))) /
                       s;
            if (v > bv) {
              bv = v;
              bd = d;
              bh = h;
            }
          }
        wd = bd;
        wh = bh;
      }
      double d = wd, h = wh, s = d * d + h * h;
      e.a[0] = d * d / s;
      e.a[1] = d * h / s;
      e.a[2] = h * h / s;
      e.a[3] = d * h * h / s;
      e.a[4] = h * h * h / s;
      e.a[5] = h * h * h * h / s;
      e.b = Uf(et * std::min(d, 1.)) / s;
      found = true;
    }
    if (!found) return true;
    double At[6][6], lr[6], w[6];
    for (int i = 0; i < 6; i++) {
      for (int j = 0; j < 6; j++) At[i][j] = B[j].a[i];
      lr[i] = c[i];
      w[i] = e.a[i];
    }
    double At2[6][6];
    std::memcpy(At2, At, sizeof At);
    if (!solve6(At, lr) || !solve6(At2, w)) return false;
    std::memcpy(lam, lr, sizeof lam);
    int out = -1;
    double th = 1e300;
    for (int i = 0; i < 6; i++)
      if (w[i] > 1e-11) {
        double q = std::max(lam[i], 0.) / w[i];
        if (q < th) {
          th = q;
          out = i;
        }
      }
    if (out < 0) return false;
    B[out] = e;
  }
  return true;
}
// LP + inflation + rigorous verification ; k receives integers/10^7
inline bool make_row(double xi, const double *c, double *k) {
  double x[6];
  if (!row_lp(xi, c, x)) return false;
  for (double f : {.0003, .0008, .002, .005, .012, .03}) {
    double w[7] = {xi, x[0] * (1 + f) + f / 3, x[1], x[2] * (1 + f) + f / 3, x[3], x[4], x[5] * (1 + f)};
    for (int i = 0; i < 7; i++) k[i] = std::floor(w[i] * 1e6 + .5) * 10;
    if (verify_row(k)) return true;
  }
  return false;
}
