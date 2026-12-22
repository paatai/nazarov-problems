// Audit A, test 5: every inequality inside the proof of Lemma 2 (p >= 2) on random multi-scale instances.
// F is arbitrary on I; where F would not be superharmonic, a lower boundary neighbour is attached. lam := max s_u.
// Checked: (4.1), (4.3), (4.4)/(4.5), boundary-edge bounds of 4.3, (4.10), the masses in 4.5, (4.12), (4.14) (upper ends <= 4, lower ends <= 1),
// and the size of A_y, D_y, max g relative to n D^theta iota_y^vt and n^2 D^theta lam.
// g++ -O2 -march=native -o a5 a5_chain.cpp ; nice -n 10 ./a5 p instances
#include "relax.hpp"
std::mt19937_64 rng(99);
double U(double a = 0, double b = 1) { return a + (b - a) * std::uniform_real_distribution<double>(0, 1)(rng); }
int R(int a, int b) { return std::uniform_int_distribution<int>(a, b)(rng); }
double pw(double x, double e) { return (e == 0) ? 1.0 : (x == 0 ? 0.0 : std::pow(x, e)); }
int main(int argc, char **argv) {
  double p = atof(argv[1]); int N = atoi(argv[2]); double vt = (p - 2) / (p - 1), th = std::max(0.0, (3 - p) / (p - 1));
  double w41 = 0, w43 = 0, w45 = 0, wb1 = 0, wb2 = 0, w410 = 0, w412 = 0, wup = 0, wlo = 0, w414 = 0, wmass = 0, wid = 0; int used = 0, skipped = 0;
  double rA[4] = {0, 0, 0, 0}, rD[4] = {0, 0, 0, 0}, rg[4] = {0, 0, 0, 0};
  for (int inst = 0; inst < N; inst++) {
    int n = R(1, 24); Graph g(n); double q0 = U(.05, 1);
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (U() < q0) g.edge(i, j);
    if (U() < .5) for (int i = 0; i + 1 < n; i++) g.edge(i, i + 1);
    vector<double> F(n); int style = R(0, 3);
    for (int i = 0; i < n; i++) {
      if (style == 0) F[i] = U();
      else if (style == 1) F[i] = std::exp(U(std::log(1e-5), 0));
      else if (style == 2) F[i] = R(0, 3) / 3.0 + std::exp(U(std::log(1e-6), std::log(0.2)));
      else F[i] = double(i) / n + 1e-3 * U();
      if (U() < .05 && i) F[i] = F[i - 1];
    }
    for (int u = 0; u < n; u++) { if (U() < .25) g.bd[u].push_back({U(-.2, 1.2), U() < .7 ? 1.0 : std::floor(std::exp(U(0, 12)))}); }
    vector<double> s(n), q(n); double lam = 0;
    for (int u = 0; u < n; u++) {
      auto Q = [&]() { double a = 0; for (int v : g.nb[u]) a += phi(F[u] - F[v], p); for (auto &b : g.bd[u]) a += b.second * phi(F[u] - b.first, p); return a; };
      double a = Q();
      if (a < 0 || (g.nb[u].empty() && g.bd[u].empty())) { double t = std::pow(std::fabs(a), 1 / (p - 1)) * (1 + (U() < .5 ? 1e-9 : U() * U())) + 1e-12; int M = U() < .7 ? 1 : R(1, 50); g.bd[u].push_back({F[u] - t * std::pow(1.0 / M, 1 / (p - 1)) * (1 + 1e-12), (double)M}); a = Q(); }
      q[u] = std::max(0.0, a);
    }
    // F0: every component must reach B
    { vector<char> seen(n, 0); vector<int> st; for (int u = 0; u < n; u++) if (!g.bd[u].empty()) { seen[u] = 1; st.push_back(u); }
      while (!st.empty()) { int u = st.back(); st.pop_back(); for (int v : g.nb[u]) if (!seen[v]) { seen[v] = 1; st.push_back(v); } }
      bool good = true; for (int u = 0; u < n; u++) if (!seen[u]) good = false; if (!good) { skipped++; continue; } }
    for (int u = 0; u < n; u++) { s[u] = F[u] - pmean(g, F, u, p); if (s[u] < 0) s[u] = 0; lam = std::max(lam, s[u]); }
    if (lam < 1e-7) { skipped++; continue; }
    vector<double> h = F; double r0 = solve_barrier(g, p, 0.0, h, 400, 1e-13);
    if (r0 > 1e-10 * lam) { skipped++; continue; }
    vector<double> gg(n); double mg = 0; bool bad = false; for (int u = 0; u < n; u++) { gg[u] = F[u] - h[u]; if (gg[u] < -1e-7 * lam) bad = true; if (gg[u] < 0) gg[u] = 0; mg = std::max(mg, gg[u]); }
    if (bad) { printf("comparison violated?\n"); continue; }
    used++; double D = g.D();
    // (4.1)
    for (int u = 0; u < n; u++) { double d = g.nb[u].size(); for (auto &b : g.bd[u]) d += b.second; double l = std::pow(2, 2 - p) * d * pw(s[u], p - 1); if (q[u] > 1e-13) w41 = std::max(w41, l / q[u]); }
    // conductances
    auto cond = [&](double dF, double dh) { double dg = dF - dh; if (std::fabs(dg) < 1e-11 * (std::fabs(dF) + std::fabs(dh)) + 1e-300) return (p - 1) * pw(std::fabs(dF), p - 2) + 1e-300; return (phi(dF, p) - phi(dh, p)) / dg; };
    vector<double> A(n * n, 0.0);
    for (int u = 0; u < n; u++) {
      double SB = 0, wB = 0, dB = 0;
      for (int v : g.nb[u]) { double a = std::max(cond(F[u] - F[v], h[u] - h[v]), 1e-200); A[u * n + u] += a; A[u * n + v] -= a; double f1 = .5 * pw(std::fabs(F[u] - F[v]), p - 2), f2 = std::pow(2, 2 - p) * pw(std::fabs(F[u] - F[v] - h[u] + h[v]), p - 2); if (a > 1e-12) w43 = std::max(w43, std::max(f1, f2) / a); }
      for (auto &b : g.bd[u]) { double a = std::max(cond(F[u] - b.first, h[u] - b.first), 1e-200) * b.second; A[u * n + u] += a; SB += a; wB += b.second * pw(std::fabs(F[u] - b.first), p - 2); dB += b.second; }
      if (SB > 1e-12) { wb1 = std::max(wb1, wB / SB / 2); wb2 = std::max(wb2, dB * pw(s[u], p - 2) / SB / std::pow(2, p - 2)); }
    }
    // Green function by n solves
    vector<double> Gd(n * n); bool okk = true;
    for (int x = 0; x < n && okk; x++) { vector<double> M = A, b(n, 0.0); b[x] = 1; okk = lin_solve(M, b, n); for (int u = 0; u < n; u++) Gd[u * n + x] = b[u]; }
    if (!okk) { skipped++; continue; }
    for (int x = 0; x < n; x++) { double t = 0, t2 = 0; for (int u = 0; u < n; u++) { t += Gd[x * n + u] * q[u]; t2 += Gd[u * n + u] * q[u]; } if (gg[x] > 1e-4 * lam) wid = std::max(wid, std::fabs(t / gg[x] - 1)); w45 = std::max(w45, gg[x] / t2); }
    // chain
    vector<double> io(n, 0.0), im(n, 0.0); vector<int> o(n); for (int i = 0; i < n; i++) o[i] = i;
    std::sort(o.begin(), o.end(), [&](int a, int b) { return F[a] > F[b]; });
    for (int u = 0; u < n; u++) { for (int v : g.nb[u]) { double J = pw(std::fabs(F[u] - F[v]), p - 1); if (F[u] > F[v]) io[u] += J; else if (F[v] > F[u]) im[u] += J; } for (auto &b : g.bd[u]) { double J = b.second * pw(std::fabs(F[u] - b.first), p - 1); if (F[u] > b.first) io[u] += J; else if (b.first > F[u]) im[u] += J; } }
    // rho_y(u): probability to visit y from u
    vector<double> rho(n * n, 0.0); // rho[u*n+y]
    for (int k = n - 1; k >= 0; k--) { int u = o[k]; rho[u * n + u] = 1; if (io[u] <= 0) continue; for (int v : g.nb[u]) if (F[u] > F[v]) { double P = pw(F[u] - F[v], p - 1) / io[u]; for (int y = 0; y < n; y++) if (y != u) rho[u * n + y] += P * rho[v * n + y]; } }
    // masses
    { vector<double> m(n, 0.0); for (int u = 0; u < n; u++) { m[u] = q[u]; for (auto &b : g.bd[u]) if (b.first > F[u]) m[u] += b.second * pw(b.first - F[u], p - 1); }
      vector<double> mm = m; for (int k = 0; k < n; k++) { int u = o[k]; for (int v : g.nb[u]) if (F[u] > F[v] && io[u] > 0) mm[v] += mm[u] * pw(F[u] - F[v], p - 1) / io[u]; }
      for (int u = 0; u < n; u++) if (io[u] > 1e-9) wmass = std::max(wmass, std::fabs(mm[u] / io[u] - 1)); }
    for (int u = 0; u < n; u++) if (q[u] > 1e-12 && io[u] > 0) { double t = 0; for (int y = 0; y < n; y++) if (rho[u * n + y] > 0 && io[y] > 0) t += rho[u * n + y] * rho[u * n + y] * std::pow(io[y], -vt); w410 = std::max(w410, Gd[u * n + u] / (2 * t)); }
    int cls = n <= 6 ? 0 : n <= 12 ? 1 : n <= 18 ? 2 : 3;
    for (int y = 0; y < n; y++) if (io[y] > 1e-12) {
      double t = 0; for (int u = 0; u < n; u++) t += q[u] * rho[u * n + y]; w412 = std::max(w412, t / io[y]);
      for (int k = 0; k + 1 < n; k++) { double hi = F[o[k]], lo = F[o[k + 1]]; if (hi - lo < 1e-14) continue; double up = 0, dn = 0, bo = 0;
        for (int i = 0; i <= k; i++) for (int v : g.nb[o[i]]) if (F[v] <= lo) { int x = o[i]; double J = pw(F[x] - F[v], p - 1), a = rho[x * n + y], b = rho[v * n + y]; up += J * a * a; dn += J * b * b; bo += J * std::max(a, b) * std::max(a, b); }
        wup = std::max(wup, up / io[y]); wlo = std::max(wlo, dn / io[y]); w414 = std::max(w414, bo / io[y]); }
      double Ay = 0, Dy = 0; for (int u = 0; u < n; u++) if (io[u] > 0) { double wI = 0; for (int v : g.nb[u]) wI += pw(std::fabs(F[u] - F[v]), p - 2); double r2 = rho[u * n + y] * rho[u * n + y]; Ay += r2 * wI; if (q[u] > 0) Dy += r2 * pw(g.nb[u].size(), 1 - vt) * pw(q[u], vt); }
      double nrm = n * std::pow(D, th) * std::pow(io[y], vt); rA[cls] = std::max(rA[cls], Ay / nrm); rD[cls] = std::max(rD[cls], Dy / nrm); }
    rg[cls] = std::max(rg[cls], mg / (double(n) * n * std::pow(D, th) * lam));
  }
  printf("p=%.2f used %d skipped %d\n  (each ratio must be <= 1): (4.1) %.4f (4.3) %.4f (4.5) %.4f  R_u w_u^B/2 %.4f  R_u d_u^B s^(p-2)/2^(p-2) %.4f  (4.10) %.4f  (4.12) %.4f\n", p, used, skipped, w41, w43, w45, wb1, wb2, w410, w412);
  printf("  Green identity error %.1e, mass error in 4.5 %.1e;  (4.14): upper ends %.3f (<=4), lower ends %.3f (<=1), total %.3f (<=5)\n", wid, wmass, wup, wlo, w414);
  printf("  sizes for n<=6 / <=12 / <=18 / <=24:  A_y %.3f %.3f %.3f %.3f | D_y %.3f %.3f %.3f %.3f | max g/(n^2 D^th lam) %.3f %.3f %.3f %.3f\n", rA[0], rA[1], rA[2], rA[3], rD[0], rD[1], rD[2], rD[3], rg[0], rg[1], rg[2], rg[3]);
}
