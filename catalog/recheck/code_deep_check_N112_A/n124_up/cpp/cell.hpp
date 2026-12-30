// Curated by Paata Ivanisvili
// One cell of the comparison: dimensions n<=N<=u, r=a/N in [rm,rp], h=H_f/a in [hm,hp] (rational end points).  The numbers refer to PROOFS.md, Part R.
// run_cell<I>(..., sel=false): rigorous upper bound with the parameters ch of a certificate ; run_cell<double>(..., sel=true): selects ch (search only).
#pragma once
#include "chain.hpp"
#include "rowlp.hpp"
struct Row {
  double num[7];
};  // integers/10^7 : xi,Y,B,X,J,P,C
static std::vector<Row> lib;
static void skip_head(FILE *f) {
  char b[400];
  long p = ftell(f);
  if (!fgets(b, 400, f) || std::strncmp(b, "Curated", 7)) fseek(f, p, SEEK_SET);
}  // first line of every text file is a comment
static void load_rows(const char *fn) {
  FILE *f = fopen(fn, "r");
  if (!f) throw Fail("rows");
  skip_head(f);
  Row r;
  while (fscanf(f, "%lf %lf %lf %lf %lf %lf %lf", &r.num[0], &r.num[1], &r.num[2], &r.num[3], &r.num[4], &r.num[5], &r.num[6]) == 7) lib.push_back(r);
  fclose(f);
}
static void load_cmp(const char *fn) {
  FILE *f = fopen(fn, "r");
  if (!f) throw Fail("cmp");
  skip_head(f);
  int N;
  double t, B;
  while (fscanf(f, "%d %lf %lf", &N, &t, &B) == 3) cmpt[N] = {t, B};
  fclose(f);
}
struct GO {
  int g = 30, o = 0;
};  // gamma_0=g/10, offset o of a slice
struct Choice {
  std::map<std::string, GO> go;
  int kt = 10, row = 0;
  Tail t10{12, 21, 0}, t12{12, 21, 0};
};
struct Info {
  double L, v, alpha, delta, d0, A2, Phi, T0, W4, W6, W8, W10, tw, T4h, T4, F0, G, W, D, y, yup, score, Ke, om3, A3, A3k6;
  int kt, row;
};
struct Q2 {
  double a, b;
};  // rational a/b
// values of gamma_0 and offsets tried by the search
static std::vector<int> GS = {30, 33, 36, 40, 46, 54, 65, 80};
static const std::map<int, std::vector<int>> OS = {{3, {1, 2, 3}},       {4, {3, 4, 5}},    {5, {5, 6, 7, 8}}, {6, {7, 8, 9, 10}},
                                                   {7, {9, 10, 11, 12}}, {8, {11, 12, 13}}, {9, {12, 13, 15}}};
// (5.1) solved for t_j: t<=X+rho(sqrt(om)+sqrt(dw t))^2
template <class T> T solve_t(const T &om, const T &X, const T &rho, const T &dw) {
  T q = C<T>(1) - rho * dw;
  chk(q > C<T>(3, 10), "rho dw");
  T s = (rho * Sqrt(om * dw) + Sqrt(rho * rho * om * dw + q * (rho * om + X))) / q;
  return up(s * s);
}
// (5.3): |Pi:_3 T_4|^2 for orders >=6 ; M2>=|T_4|^2, s1>=A_3
template <class T> T omega3(const T &M2, const T &s1, const T &q4) {
  T best = mn(M2, s1), q9 = C<T>(9) * q4 * q4;
  double f = F(best), arg = -1, a = 9 * F(q4) * F(q4), M = F(M2);
  for (int i = 1; i < 60; i++) {
    double th = F(q4) * F(q4) * i / 6;
    if (a <= th) break;
    double y = (a - th) / (2 * a * th), v = th + M / 10 * (1 - th * y) * (1 + a * y);
    if (v < f) {
      f = v;
      arg = th;
    }
  }
  if (arg > 0) {
    T th = C<T>(std::floor(arg * 100), 100), y = (q9 - th) / (C<T>(2) * q9 * th);
    best = mn(best, up(th + M2 / 10 * (C<T>(1) - th * y) * (C<T>(1) + q9 * y)));
  }
  return best;
}
static const int CELLS = 256;
static int CUSTOM = 0;
static double CUST_LO = .985, CUST_HI = 1.08;  // tailor-made rows for borderline cells (search only)
template <class T> double run_cell(int n, int u, Q2 rm, Q2 rp, Q2 hm, Q2 hp, Q2 c1, Q2 del0, Q2 al0, Choice &ch, bool sel, Info *info = nullptr) {
  T rm_ = C<T>(rm.a, rm.b), rp_ = C<T>(rp.a, rp.b), hm_ = C<T>(hm.a, hm.b), hp_ = C<T>(hp.a, hp.b), one = C<T>(1), zero = C<T>(0);
  Pos<T> P = position<T>(n, u, rp_, hm_, C<T>(c1.a, c1.b), C<T>(del0.a, del0.b), C<T>(al0.a, al0.b));
  T nn = P.nn, uu = P.uu;
  bool hasa = rm.a > 0;
  T alo = hasa ? rm_ * nn : one;
  // R.3
  std::map<int, Par<T>> par;
  {
    std::vector<int> gs;
    if (sel) gs = GS;
    else {
      gs.push_back(30);
      for (auto &z : ch.go)
        if (std::find(gs.begin(), gs.end(), z.second.g) == gs.end()) gs.push_back(z.second.g);
    }
    for (int g : gs) {
      if (sel) {
        try {
          par[g] = parity(g, P);
        } catch (Fail &) {}
      } else par[g] = parity(g, P);
    }
  }
  P.b1three = par.at(30).b1;
  T A2 = P.A2, q4 = up(A2 - C<T>(2) * nn / (nn + 2));
  if (F(q4) < 2) q4 = C<T>(2);
  // slices (4.2) and projected slices (5.1)
  auto plain = [&](const std::string &tag, int j, const T &Ap, const T &mj, bool odd) {
    bool ok;
    if (sel) {
      double best = 1e300;
      for (auto &z : par)
        for (int o : OS.at(j)) {
          T x = slice_val(j, Ap, mj, P, odd ? z.second.Ko : z.second.Ke, z.first, o, ok);
          if (ok && F(x) < best) {
            best = F(x);
            ch.go[tag] = {z.first, o};
          }
        }
    }
    GO c = ch.go.at(tag);
    T x = slice_val(j, Ap, mj, P, odd ? par.at(c.g).Ko : par.at(c.g).Ke, c.g, c.o, ok);
    chk(ok, "slice");
    return mn(x, up(uu * Ap));
  };
  struct PJ {
    T X, rho, dw;
  };
  auto proj = [&](const std::string &tag, int j, const T &Ap) {
    auto data = [&](int g, int o, bool &ok) {
      const Par<T> &p = par.at(g);
      SD<T> s = slice_den(j, P, p.H, g, o);
      PJ r;
      ok = s.ok;
      if (!ok) return r;
      T den = s.be + s.g / uu;
      r.X = up((s.g * (Ap + s.e) + errj(j, P, p.H)) / den);
      r.rho = up(p.q / p.Ke / den);
      r.dw = DW(P, g, s.ar);
      return r;
    };
    bool ok;
    if (sel) {
      double best = 1e300;
      for (auto &z : par)
        for (int o : OS.at(j)) {
          PJ r = data(z.first, o, ok);
          if (!ok || F(r.rho) * F(r.dw) > .5) continue;
          double v = F(solve_t(r.X * C<T>(1, 10), r.X, r.rho, r.dw));
          if (v < best) {
            best = v;
            ch.go[tag] = {z.first, o};
          }
        }
    }
    GO c = ch.go.at(tag);
    PJ r = data(c.g, c.o, ok);
    chk(ok, "proj");
    return r;
  };
  T A[12];
  A[0] = one;
  A[1] = one;
  A[2] = A2;
  T A3K = plain("3K", 3, A2, zero, true);
  PJ pj3 = proj("3P", 3, A2);
  auto t3 = [&](const T &om) { return mn(A3K, solve_t(om, pj3.X, pj3.rho, pj3.dw)); };
  T s1all = t3(A3K);
  T rmh = rm_ * hm_;
  // R.6: for every interval [oa,ob] of |M|^2 the constants I and F of (6.4), T=tau_h(ob)
  struct Ln {
    T oa, ob, Tt, I, Fs;
  };
  auto heatk = [&](int k, const T *As, auto tf, const T &tmax, const T &Bk) {
    HS<T> st = heat_setup(k, As, P, CELLS);
    std::vector<double> fr =
        k == 4 ? std::vector<double>{0, 2, 7, 16, 35, 70, 130, 230, 380, 600, 1000} : std::vector<double>{0, 3, 12, 40, 120, 350, 1000};
    std::vector<Ln> r;
    for (size_t i = 0; i + 1 < fr.size(); i++) {
      Ln l;
      l.oa = i ? lo(tmax * C<T>(fr[i], 1000)) : zero;
      l.ob = up(tmax * C<T>(fr[i + 1], 1000));
      l.Tt = tf(l.ob);
      heat(k, st, P, CELLS, l.Tt, l.oa, Bk, rmh, l.I, l.Fs);
      r.push_back(l);
    }
    return r;
  };
  auto H4 = heatk(4, A, t3, s1all, zero);
  T Imin = H4[0].I;
  for (auto &l : H4)
    if (F(l.I) < F(Imin)) Imin = l.I;
  T T4h = up(C<T>(2) * hp_ * rp_ * uu / Imin), T4 = T4h, s1 = mn(s1all, T4);
  // (7.1): fourth cumulant bound, auxiliary gauge with parameter g/(N+2), g=3 or 3.3
  for (int gi = 0; gi < 2; gi++) {
    T gt = gi ? C<T>(33, 10) : C<T>(3), c2 = gi ? C<T>(1, 4) : C<T>(16, 100), c4 = gi ? C<T>(172, 100) : C<T>(21, 10), w2m = one;
    if (gi) {
      T c_ = gt / (nn + 2), ts = (C<T>(3) - C<T>(3) * c_) / (gt - C<T>(3) * c_);
      w2m = up(ts * ts * ts * Exp(-(nn + 2) * Log(one + c_ * (ts - one))));
      if (F(w2m) < 1) w2m = one;
    }
    T U4 = one - C<T>(3, 2) * Exp((nn - 1) * Log(C<T>(67, 100)) - nn * Log(P.L));
    T pre4 = uu * (uu + 1) / ((uu + 2) * (uu + 3) * U4),
      base4 = up(pre4 * (w2m * w2m * Sqrt(C<T>(28223, 1000) * uu) + C<T>(3) * A2 * (P.m0 + c2 * P.Phi)));
    for (int it = 0; it < 3; it++) {
      T A44 = plain("44", 4, s1all, mn(T4, up(uu * s1all)), false);
      T x = base4 + Sqrt((P.m0 + c4 * P.Phi) * A44);
      T4 = mn(T4, up(x * x));
    }
  }
  // (5.4), (5.3), then the orders 6, 8, 10
  s1 = mn(s1all, T4);
  T m4 = mn(mn(T4, up(uu * s1all)), up((T4 + C<T>(8) * s1 + C<T>(6) * q4 * q4) / 15));
  T om3 = omega3(T4, s1, q4);
  A[3] = mn(s1all, solve_t(om3, pj3.X, pj3.rho, pj3.dw));
  A[4] = plain("4", 4, A[3], m4, false);
  std::map<int, T> WE, mk;
  mk[4] = m4;
  for (int k = 6; k <= 10; k += 2) {
    int j = k - 1;
    std::string sj = std::to_string(j);
    if (j > 5) A[j - 1] = plain(std::to_string(j - 1), j - 1, A[j - 2], mk[j - 1], false);
    T AK = plain(sj + "K", j, A[j - 1], zero, true);
    PJ pj = proj(sj + "P", j, A[j - 1]);
    auto tf = [&](const T &om) { return mn(AK, solve_t(om, pj.X, pj.rho, pj.dw)); };
    T Bk = up(C<T>(k - 1) * Sqrt(mk[k - 2])), tmx = tf(AK);
    auto Hk = heatk(k, A, tf, tmx, Bk);
    T Ik = Hk[0].I;
    for (auto &l : Hk)
      if (F(l.I) < F(Ik)) Ik = l.I;
    WE[k] = up(C<T>(2) * hp_ * Ck<T>(k, n) / (ipow(nn, k - 2) * Ik));
    mk[k] = mn(up(C<T>(2) * hp_ * rp_ * uu / Ik), up(uu * tmx));
    A[j] = tmx;
  }
  // R.8
  std::map<int, T> tails;
  auto dotail = [&](int kt, Tail &o) {
    if (sel) {
      double best = 1e300;
      Tail bo = o;
      for (int ker = 0; ker < 3; ker++) {
        if (ker && kt != 10) continue;
        if (ker == 1 && u > 126) continue;
        if (ker == 2 && u > 155) continue;
        for (int sl : {10, 13, 17, 22})
          for (int mx : {16, 21, 27, 33}) {
            Tail z{sl, mx, ker};
            double v = F(tail_T(kt, n, P, z));
            if (v < best) {
              best = v;
              bo = z;
            }
          }
      }
      o = bo;
    }
    T Tk = zero;
    for (int N = n; N <= u; N++) {
      T x = tail_T(kt, N, P, o);
      if (N == n || F(x) > F(Tk)) Tk = x;
    }
    tails[kt] = ent_tail(Tk, omegak<T>(kt, n), hp_, hasa, alo);
  };
  for (int kt : {10, 12})
    if (sel || ch.kt == kt) {
      Tail &o = kt == 10 ? ch.t10 : ch.t12;
      if (sel) {
        try {
          dotail(kt, o);
        } catch (Fail &) { tails.erase(kt); }
      } else dotail(kt, o);
    }
  // (6.5) for k=4: W_4<=min(W4c, w(1-F(T-tau))) on every interval of omega
  T C4 = Ck<T>(4, n);
  bool hasc = hasa;
  T W4c = hasa ? up(C4 * T4 / (nn * nn * alo)) : one;
  struct WL {
    T ob, Tt, w, Fs;
  };
  std::vector<WL> lines;
  T W4 = zero;
  for (auto &l : H4) {
    WL z{l.ob, l.Tt, up(C<T>(2) * hp_ * C4 / (nn * nn * l.I)), l.Fs};
    lines.push_back(z);
    if (F(z.w) > F(W4)) W4 = z.w;
  }
  if (hasc) W4 = mn(W4, W4c);
  Info inf{};
  // R.9 for one dimension N ; row<0: search for the best row
  auto final = [&](int N, int kt, int row, int &brow) -> T {
    T N_ = C<T>(N), tw = tails.at(kt);
    auto lam = [&](int k) { return C<T>(k) * (one + C<T>(k - 2, N)); };
    auto kap = [&](int k) { return one - (N_ - 2) / (C<T>(k) * (N_ + k - 2)); };
    T G = W4 / lam(4) + tw / lam(kt), Vv = W4 / (lam(4) * lam(4)) + tw / (lam(kt) * lam(kt)),
      Wt = W4 * ipow(one - one / (C<T>(4) * (N_ + 2)), 2) + tw, E = tw;
    for (int k = 6; k < kt; k += 2) {
      G = G + WE[k] / lam(k);
      Vv = Vv + WE[k] / (lam(k) * lam(k));
      Wt = Wt + WE[k] * ipow(one - one / (C<T>(k) * (N_ + k - 2)), 2);
      E = E + WE[k] * kap(k);
    }
    G = up(G);
    Vv = up(Vv);
    Wt = up(Wt);
    E = up(E);
    // (9.1), (1.8), (9.2)
    T Z = up(PiT<T>() * C<T>(2) * N_ * N_ / ((C<T>(2) * N_ + 1) * (N_ + 1)) * Exp(C<T>(3) * rp_ * N_ / (N_ - 1)));
    if (F(P.dev) < .5) Z = mn(Z, up(PiT<T>() * C<T>(2) * N_ * N_ / ((C<T>(2) * N_ + 1) * (N_ + 1)) / (one - P.dev)));
    chk(Z >= C<T>(3), "Z");
    chk(PiT<T>() * (N_ + 2) / (C<T>(6) * (N_ + 1) * P.bp * P.bp * P.alpha) > C<T>(1, 4), "z>=1/2");
    double a = F(G), b = 60, Gf = F(G), Wf = F(Wt), Zf = F(Z), rf = F(rm_);
    for (int i = 0; i < 50; i++) {
      double m = .5 * (a + b), bb = rf * m * m + (m - Gf) * (m - Gf) / (N * Wf);
      if (bb + Gf * (1 + bb / m) * (1 + bb / m) > Gf * Zf) b = m;
      else a = m;
    }
    T F0 = C<T>(std::ceil(b * (1 + 1e-7) * 1e7), 1e7);
    {
      T bb = rm_ * F0 * F0 + (F0 - G) * (F0 - G) / (N_ * Wt);
      chk(F0 > G, "F0");
      chk(bb + G * (one + bb / F0) * (one + bb / F0) > G * Z, "F0 test");
    }
    // (9.5)
    T L4 = C<T>(3) * (N_ + 2) * (N_ + 4) * (N_ + 6) / (C<T>(2) * N_ * (N_ * N_ - 1));
    T d6 = one;
    for (int l = 0; l < 6; l++) d6 = d6 * (N_ + 2 * l) / N_;
    T L6 = C<T>(15) * N_ * N_ * N_ / ((N_ - 1) * (N_ + 1) * (N_ + 3)) * d6 / 24;
    auto ph = [&](const T &s) { return one - C<T>(10) / s + C<T>(36) / (s * (s + 2)); };
    T m2 = C<T>(3, 4) / (one - C<T>(6) / (N_ + 4) + C<T>(16) / ((N_ + 4) * (N_ + 6))), m3 = C<T>(4) * L4 * m2 / (N_ + 4),
      m4_ = m2 * L4 * L4 / (C<T>(2) * (N_ + 4) * (N_ + 6)), c6 = C<T>(12) * L6 * m2 / ((N_ + 4) * (N_ + 6)) * ph(N_ + 8),
      cu = m3 * ph(N_ + 6) + c6 * C<T>(9) * N_ / (N_ + 8);
    double wom = 0, wta = 0;
    auto rowval = [&](const Row &r, bool &ok) -> T {
      ok = false;
      double e7 = 1e7;
      T xi = C<T>(r.num[0], e7), Y = C<T>(r.num[1], e7), B_ = C<T>(r.num[2], e7), X = C<T>(r.num[3], e7), J = C<T>(r.num[4], e7),
        Pc = C<T>(r.num[5], e7), Cc = C<T>(r.num[6], e7);
      T eta = one - xi, Ue = -Log(xi) - eta, cU = J * cu + Pc * m3, uw = F(cU) > 0 ? q4 : C<T>(-2);
      if (IsI<T>::v) {
        T alt = F(cU) > 0 ? C<T>(-2) : q4;
        if (!(cU * alt <= cU * uw)) uw = hull(uw, alt);
      }
      T S0 = Y * kap(4) + C<T>(3, 4) * B_ + m2 * X + J * c6 * C<T>(6) * N_ * N_ / ((N_ + 2) * (N_ + 4)) + cU * uw + C<T>(52) * Cc * m4_ * q4 * q4,
        S1 = J * c6;
      T best = zero;
      for (auto &l : lines) {
        T Si = up(S0 + C<T>(8) * Cc * m4_ * l.ob);
        T S1l = lo(S1);
        T a0 = l.w * (one - l.Fs * l.Tt), a1 = l.w * l.Fs, h = l.Tt;
        std::vector<T> cand;
        std::vector<double> cta;
        if (hasc && F(l.w) > F(W4c)) {
          T tc = (W4c - a0) / a1;
          T tl = lo(tc);
          if (F(tl) < 0) tl = zero;
          cand.push_back(W4c * (Si - S1l * tl));
          cta.push_back(F(tl));
          if (F(tc) < F(h)) h = up(tc);
        }
        if (F(S1l) > 0 && F(a1) > 0) {
          T tv = (a1 * Si - S1l * a0) / (C<T>(2) * a1 * S1l);
          double tvf = F(tv), hf = F(h);
          if (tvf >= hf * (1 + 1e-7)) {
            chk(tv >= h, "vertex");
            cand.push_back((a0 + a1 * h) * (Si - S1l * h));
            cta.push_back(hf);
          } else if (tvf <= -1e-6) {
            chk(tv <= zero, "vertex0");
            cand.push_back(hull(a0 * Si, zero));
            cta.push_back(0);
          } else {
            T z = a1 * Si + S1l * a0;
            cand.push_back(z * z / (C<T>(4) * a1 * S1l));
            cta.push_back(tvf);
          }
        } else {
          cand.push_back((a0 + a1 * h) * Si);
          cta.push_back(F(h));
        }
        for (size_t ic = 0; ic < cand.size(); ic++)
          if (F(up(cand[ic])) > F(best)) {
            best = up(cand[ic]);
            wom = F(l.ob);
            wta = cta[ic];
          }
      }
      // (9.4), (9.3), (9.7)
      T val = best + Y * E, p0 = up((one + eta * eta / xi) / Ue), p1 = up(C<T>(2) + eta * eta / Ue);
      if (F(p1) > F(p0)) p0 = p1;
      if (F(p0) < 4) p0 = C<T>(4);
      p0 = up(p0 * C<T>(1000000001, 1000000000));
      T Bw = one - (p0 / 2) * Sqrt(rp_ * Vv / N_);
      if (F(Bw) <= .3) return one;
      chk(p0 * Ue > one + eta * eta / xi && (p0 - 2) * Ue >= eta * eta, "p0");
      ok = true;
      return up(((G + p0 * Vv) / N_ + val + xi * F0) / Bw + Vv * ((p0 / (Bw * N_)) * (p0 / (Bw * N_)) + C<T>(4) / N_));
    };
    bool ok;
    T best = C<T>(1000);
    if (row < 0) {
      for (size_t i = 0; i < lib.size(); i++) {
        T v = rowval(lib[i], ok);
        if (ok && F(v) < F(best)) {
          best = v;
          brow = i;
        }
      }
      auto sc = [&](double y) { return hasa ? y + std::log(1 + .965 * F(rm_) * y) / (2 * F(rm_)) : 1.4825 * y; };
      if (CUSTOM && (lib.empty() || (sc(F(best)) > CUST_LO && sc(F(best)) < CUST_HI)))
        for (int pass = 0; pass < 3; pass++) {
          double x0 = lib.empty() ? .1 : lib[brow].num[0] / 1e7;
          if (!lib.empty()) rowval(lib[brow], ok);
          double om0 = wom, ta0 = wta, q = F(q4);
          if (!lib.empty() && sc(F(best)) < CUST_LO) break;
          for (double f : (pass < 2 ? std::vector<double>{.72, .85, 1., 1.17, 1.38} : std::vector<double>{.93, .97, 1., 1.03, 1.07})) {
            double xi = std::floor(x0 * f * 1e4 + .5) / 1e4;
            if (xi < .02 || xi > .5) continue;
            double w4 = F(W4);
            double cc[6] = {
                F(kap(4)) + F(E) / w4,          .75, F(m2), F(cu) * q + F(c6) * (6 * F(N_) * F(N_) / ((F(N_) + 2) * (F(N_) + 4)) - ta0), F(m3) * q,
                F(m4_) * (52 * q * q + 8 * om0)};
            Row r;
            if (!make_row(xi, cc, r.num)) continue;
            T v = rowval(r, ok);
            if (ok && F(v) < F(best)) {
              best = v;
              brow = lib.size();
              lib.push_back(r);
            }
          }
        }
    } else {
      best = rowval(lib[row], ok);
      chk(ok, "row");
      brow = row;
    }
    inf.G = F(G);
    inf.W = F(Wt);
    inf.D = F(W4) * F(kap(4)) + F(E);
    inf.F0 = F(F0);
    return best;
  };
  T y = zero;
  if (sel) {
    double best = 1e300;
    for (int kt : {10, 12}) {
      if (!tails.count(kt)) continue;
      int br = 0;
      T v = final(n, kt, -1, br);
      if (F(v) < best) {
        best = F(v);
        ch.kt = kt;
        ch.row = br;
      }
    }
  }
  for (int N = n; N <= u; N++) {
    int br;
    T v = final(N, ch.kt, ch.row, br);
    if (N == n || F(up(v)) > F(y)) y = up(v);
  }
  T score = hasa ? up(y + Log(one + C<T>(965, 1000) * rm_ * y) / (C<T>(2) * rm_)) : up(C<T>(593, 400) * y);
  if (info) {
    inf.L = F(P.L);
    inf.v = F(P.v);
    inf.alpha = F(P.alpha);
    inf.delta = F(P.delta);
    inf.d0 = F(P.d0);
    inf.A2 = F(A2);
    inf.Phi = F(P.Phi);
    inf.T0 = F(P.T0);
    inf.W4 = F(W4);
    inf.W6 = F(WE[6]);
    inf.W8 = F(WE[8]);
    inf.W10 = F(WE[10]);
    inf.tw = F(tails.at(ch.kt));
    inf.T4h = F(T4h);
    inf.T4 = F(T4);
    inf.y = F(y);
    inf.yup = top(y);
    inf.score = F(score);
    inf.kt = ch.kt;
    inf.row = ch.row;
    inf.om3 = F(om3);
    inf.A3 = F(s1all);
    inf.A3k6 = F(A[3]);
    inf.Ke = F(par.at(ch.go.at("3P").g).Ke);
    *info = inf;
  }
  return top(score);
}
