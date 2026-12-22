// Curated by Paata Ivanisvili
// Audit program: which maps occur for N=4? Every configuration with a chosen critical point can be rotated so that this point is 0 and
// p(z)=1+c2 z^2+c3 z^3+c4 z^4 with c2 real; c2=-2 is the degenerate case. Samples with c2=-2+2 eta, eta log-uniform of both signs, Im c3 of order eta^{3/2},
// and samples from random walks that start at rare types. usage: types4 seconds seed
#include "skel.hpp"
#include <chrono>
#include <cstdlib>
#include <random>
int main(int argc, char** argv) {
  double T = atof(argv[1]); std::mt19937_64 rng(atoi(argv[2])); auto uni = [&](R a, R b) { return std::uniform_real_distribution<R>(a, b)(rng); }; std::normal_distribution<R> nd;
  struct Rec { long n = 0; std::string d; std::array<C,4> ex; R marg = 0; std::vector<std::array<C,4>> pool; }; std::map<std::string, Rec> tab; long tot = 0, bad = 0, rej = 0; auto t0 = std::chrono::steady_clock::now();
  auto roots4 = [&](C c2, C c3, C c4, std::array<C,4>& r) { C a[4] = {{1,.1},{-.4,.9},{-.7,-.8},{.6,-1.1}}; for (int it = 0; it < 500; it++) { R m = 0; for (int i = 0; i < 4; i++) { C z = a[i], v = (((c4*z+c3)*z+c2)*z)*z+1., q = c4; for (int j = 0; j < 4; j++) if (j != i) q *= z-a[j]; C d = v/q; a[i] -= d; m = std::max(m, std::abs(d)/(1+std::abs(z))); } if (m < 1e-15) break; } for (int i = 0; i < 4; i++) r[i] = a[i]; };
  while (std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count() < T) {
    std::array<C,4> z; R sc = .1; int mode = rng()%4;
    if (mode < 2 || tab.empty()) { R eta = std::pow(10., uni(-4.5, -.3))*(uni(0, 1) < .85 ? 1 : -1), s = uni(0, 1) < .3 ? 0 : uni(-14, 14), mu = std::pow(std::fabs(eta), 1.5)*std::pow(10., uni(-2, 1))*(rng()%2 ? 1 : -1)*(1+std::fabs(s)); C ka = std::polar(40*std::pow(uni(0, 1), .7), uni(0, 2*M_PI)); roots4(-2+2*eta, C(s, mu), ka, z); sc = 3*std::sqrt(std::fabs(eta)); }
    else { auto it = tab.begin(); std::advance(it, rng()%tab.size()); auto& P = it->second.pool; z = P[rng()%P.size()]; R h = std::pow(10., uni(-5, -.7)); for (C& q : z) q += h*(1+std::abs(q))*C(nd(rng), nd(rng)); }
    bool okz = true; for (C q : z) if (!(std::abs(q) < 1e6)) okz = false; if (!okz) continue;
    std::vector<V3> A, ex; for (C q : z) A.push_back(lift(q)); for (R m : {sc, .3*sc, .03}) for (int i = 0; i < 12; i++) ex.push_back(lift(std::polar(m, i*M_PI/6+.1))); ex.push_back(lift(0));
    Skel S; S.set(A, {1,1,1,1}); Result r = S.classify(ex, 120, 1e-7, false); tot++; if (r.ok && (!tab.count(r.code) || tab[r.code].n < 40)) { Result r2 = S.classify(ex, 400, 1e-11, true); if (!r2.ok || r2.code != r.code) { r.ok = false; rej++; } } if (!r.ok || r.margin < 1e-6) { bad++; continue; }
    Rec& q = tab[r.code]; if (!q.n) q.d = Skel::describe(r, 4); q.n++; if (r.margin > q.marg) { q.marg = r.margin; q.ex = z; } if (q.pool.size() < 300) q.pool.push_back(z); else if (uni(0, 1) < .05) q.pool[rng()%300] = z;
  }
  printf("total %ld bad %ld (of these %ld by the second pass) types %zu\n", tot, bad, rej, tab.size());
  for (auto& e : tab) { Rec& q = e.second; printf("%8ld %s code %s margin %.3g\n     example", q.n, q.d.c_str(), e.first.c_str(), q.marg); for (C c : q.ex) printf(" %.9f%+.9fi", c.real(), c.imag()); printf("\n"); }
}
