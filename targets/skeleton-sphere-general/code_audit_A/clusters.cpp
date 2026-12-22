// Curated by Paata Ivanisvili
// Audit program: Theorem 1 (weighted points replaced by clusters), Theorem 4 for N=6,8,9,12, Theorem 2 for random trees, Theorem 3 (two families).
#include "skel.hpp"
#include <cstdlib>
#include <random>
static std::mt19937_64 rng(20261222);
static R uni(R a, R b) { return std::uniform_real_distribution<R>(a, b)(rng); }
// chart centred at p (orientation of the global chart z): z -> point; rotation taking 0 (south pole) to p
static V3 fromChart(V3 p, C z) {            // p = lift(c): Moebius rotation  z -> (z+c)/(1-conj(c) z)
  if (p.z > 1-1e-15) { C u = z; R n = std::norm(u); return {2*u.real()/(1+n), -2*u.imag()/(1+n), (1-n)/(1+n)}; }   // w = 1/z
  C c = C(p.x, p.y)/(1-p.z); C d = 1.-std::conj(c)*z; return lift((z+c)/d);
}
static C toChart(V3 p, V3 x) { if (p.z > 1-1e-15) { C z = C(x.x, x.y)/(1-x.z); return 1./z; } C c = C(p.x, p.y)/(1-p.z), z = C(x.x, x.y)/(1-x.z); return (z-c)/(1.+std::conj(c)*z); }
struct Poly { std::vector<C> zero, crit; std::vector<C> val; };
static C ev(const std::vector<C>& z, C x) { C p = 1; for (C a : z) p *= x-a; return p; }
static Poly make(std::vector<C> z) {        // critical points by Newton on sum 1/(x-a), many starts
  Poly q; C m = 0; for (C a : z) m += a; m /= (R)z.size(); for (C& a : z) a -= m; q.zero = z; R rad = 0; for (C a : z) rad = std::max(rad, std::abs(a));
  for (int i = 0; i < 4000 && q.crit.size()+1 < z.size(); i++) { C x(uni(-rad, rad), uni(-rad, rad)); bool ok = false;
    for (int k = 0; k < 100; k++) { C s = 0, d = 0; for (C a : z) { s += 1./(x-a); d -= 1./((x-a)*(x-a)); } C h = s/d; if (std::abs(h) > .3*rad) h *= .3*rad/std::abs(h); x -= h; if (std::abs(h) < 1e-15*rad) { ok = true; break; } }
    if (!ok || std::abs(x) > 2*rad) continue; bool old = false; for (C c : q.crit) if (std::abs(c-x) < 1e-8*rad) old = true; if (!old) { q.crit.push_back(x); q.val.push_back(ev(z, x)); } }
  return q;
}
// zero of q reached from infinity in the asymptotic direction phi
static int vq(const Poly& q, R phi) { int n = q.zero.size(); C x = 1e6*std::polar(1., phi); C Q = ev(q.zero, x); R arg = std::arg(Q), l = std::log(std::abs(Q)); (void)arg;
  for (int it = 0; it < 200000; it++) { C s = 0; for (C a : q.zero) s += 1./(x-a); R dm = 1e99; int j = 0; for (int i = 0; i < n; i++) { R d = std::abs(x-q.zero[i]); if (d < dm) { dm = d; j = i; } } if (dm < 1e-3) return j;
    R h = -.02*std::min(1., dm*std::abs(s)); C k1 = h/s; C y = x+.5*k1, s2 = 0; for (C a : q.zero) s2 += 1./(y-a); x += h/s2; } (void)l; return -1; }
struct Base { std::vector<V3> a; std::vector<R> w; };
static Result run(const Base& b, const std::vector<Poly>& q, const std::vector<R>& phi, R t, const char* name, bool print = true) {
  std::vector<V3> A, ex; for (size_t j = 0; j < b.a.size(); j++) { if (b.w[j] < 1.5) { A.push_back(b.a[j]); continue; }
    for (C z : q[j].zero) A.push_back(fromChart(b.a[j], t*std::polar(1., phi[j])*z)); for (C z : q[j].crit) ex.push_back(fromChart(b.a[j], t*std::polar(1., phi[j])*z)); }
  Skel s0; s0.set(b.a, b.w); std::vector<V3> e0; for (int i = -20; i <= 20; i++) for (int j = -20; j <= 20; j++) e0.push_back(lift(C(i*.004, j*.004)));
  Result r0 = s0.classify(e0, 3000, 1e-11); for (auto& c : r0.c) ex.push_back(c.p); for (V3 x : e0) ex.push_back(x);
  Skel s; s.set(A, std::vector<R>(A.size(), 1.)); Result r = s.classify(ex, 3000, 1e-12);
  if (print) { printf("%s: base %s | t=%g N=%zu -> %s\n", name, r0.ok ? Skel::describe(r0, b.a.size()).c_str() : ("base FAILED "+r0.why).c_str(), t, A.size(), r.ok ? Skel::describe(r, A.size()).c_str() : ("FAILED "+r.why+" M="+std::to_string(r.M)+" S="+std::to_string(r.S)).c_str()); }
  return r;
}
static Base sec7(R n, R k0, R ep, R eta, R mult) { R nu = n/4-eta; C ka(k0, ep), D = std::sqrt(C(nu*nu)-ka), u1 = (nu+D)/ka, u2 = (nu-D)/ka; Base b;
  b.a = {lift(std::sqrt(u2)), lift(-std::sqrt(u2)), lift(std::sqrt(u1)), lift(-std::sqrt(u1))}; b.w.assign(4, mult); if (n > 4.0001) { b.a.push_back({0,0,1}); b.w.push_back(std::round(mult*(n-4))); } return b; }
int main() {
  // path of k points on a line (zeros slightly perturbed so that the critical values have different arguments)
  auto path = [](int k) { std::vector<C> z; for (int i = 0; i < k; i++) z.push_back(C(i-(k-1)*.5, .13*std::sin(2.1*i+.4))); return make(z); };
  // Theorem 4 with weights: the leaf arc of q_1 and q_2 must contain both arrival directions
  for (auto P : std::vector<std::array<R,6>>{{6,1,3,6,1.5,5e-4}, {8,2,4,3,1,2e-3}, {9,2,4.5,4,1,5e-4}, {10,2,5,4,1,5e-4}, {12,3,4,3,1,2e-3}, {13,3,13./3,4,1,5e-4}}) {
    int N = P[0], k = P[1]; R n = (R)N/k; Base b = sec7(n, P[3], P[4], P[5], k); Skel s; s.set(b.a, b.w); std::vector<V3> e0; for (int i = -20; i <= 20; i++) for (int j = -20; j <= 20; j++) e0.push_back(lift(C(i*.004, j*.004)));
    Result r = s.classify(e0, 3000, 1e-12); if (!r.ok) { printf("base N=%d failed %s\n", N, r.why.c_str()); continue; }
    std::map<std::pair<int,int>, std::vector<int>> mu; for (size_t i = 0; i < r.down.size(); i++) mu[{std::min(r.down[i][0], r.down[i][1]), std::max(r.down[i][0], r.down[i][1])}].push_back(i);
    std::vector<Poly> q(b.a.size()); std::vector<R> phi(b.a.size(), 0.); int d1 = -1, d2 = -1; std::vector<int> pr; for (auto& e : mu) if (e.second.size() == 2) { d1 = e.first.first; d2 = e.first.second; pr = e.second; }
    for (size_t j = 0; j < b.a.size(); j++) if (b.w[j] > 1.5) { q[j] = path((int)std::lround(b.w[j])); phi[j] = uni(0, 2*M_PI); }
    for (int v : {d1, d2}) if (v >= 0 && b.w[v] > 1.5) { R x = 0, y = 0; std::vector<R> an; for (int i : pr) for (int e = 0; e < 2; e++) if (r.down[i][e] == v) { V3 e1, e2; Skel::frame(b.a[v], e1, e2); V3 dir = std::cos(r.ang[i][e])*e1+std::sin(r.ang[i][e])*e2; C z = toChart(b.a[v], unit(b.a[v]+1e-4*dir)); an.push_back(std::arg(z)); x += std::cos(an.back()); y += std::sin(an.back()); }
      R mean = std::atan2(y, x); int leaf = 0; for (int it = 0; it < 2000; it++) { R p = uni(0, 2*M_PI); int u = vq(q[v], an[0]-p), u2 = vq(q[v], an[1]-p); if (u == u2 && u >= 0 && (u == 0 || u == (int)q[v].zero.size()-1) && vq(q[v], mean-p+.35) == u && vq(q[v], mean-p-.35) == u) { phi[v] = p; leaf = 1; break; } } if (!leaf) printf("  no leaf direction found at a%d\n", v); }
    for (R t : {3e-3, 1e-3}) run(b, q, phi, t, ("Theorem 4, N="+std::to_string(N)+" k="+std::to_string(k)).c_str());
  }
  // Theorem 2: one point of weight N replaced by random polynomials: zero graph = tree T(q); compare with the tree computed in the plane
  int good = 0, tot = 0; std::set<std::string> codes; for (int it = 0; it < 200; it++) { int N = 4+it%5; std::vector<C> z; for (int i = 0; i < N; i++) z.push_back(C(uni(-1, 1), uni(-1, 1))); Poly q = make(z); if ((int)q.crit.size() != N-1) continue; Base b; b.a = {lift(C(.3, .2))}; b.w = {(R)N}; tot++;
    Result r = run(b, {q}, {uni(0, 6.28)}, 1e-3, "tree", false); if (r.ok && r.M == 1 && r.S == N-1) { good++; codes.insert(std::to_string(N)+r.code); } }
  printf("Theorem 2: %d random clusters, one maximum and a tree in %d cases; %zu different trees (N=4..8)\n", tot, good, codes.size());
  // Theorem 3: k=3, weights m=L+R+1, base radius r with L < x m < L+1; the two attaching arcs are matched by a search over the lengths (random polynomials with v_0 an inner vertex)
  for (auto Q : std::vector<std::array<int,3>>{{3,1,0}, {3,0,1}, {3,1,1}, {4,1,1}, {3,2,0}}) { int k = Q[0], L = Q[1], Rr = Q[2], m = L+Rr+1; int done = 0; for (int tr = 0; tr < 400 && !done; tr++) {
      R x = (L+uni(.3, .7))/m, lo = 1e-3, hi = 1e3; Base b; auto mk = [&](R rad) { Base c; for (int j = 0; j < k; j++) { c.a.push_back(lift(std::polar(rad, 2*M_PI*j/k))); c.w.push_back(m); } return c; };
      auto ang = [&](R rad) { Base c = mk(rad); Skel s; s.set(c.a, c.w); Result r = s.classify({}, 1500, 1e-11); if (!r.ok || r.M != 2) return -1.; std::vector<R> an; for (size_t i = 0; i < r.down.size(); i++) for (int e = 0; e < 2; e++) if (r.down[i][e] == 0) { V3 e1, e2; Skel::frame(c.a[0], e1, e2); V3 dir = std::cos(r.ang[i][e])*e1+std::sin(r.ang[i][e])*e2; an.push_back(std::arg(toChart(c.a[0], unit(c.a[0]+1e-5*dir)))); } R d = std::fabs(an[0]-an[1]); /* angle containing direction pi (towards 0) */ R u = std::min(an[0], an[1]), v = std::max(an[0], an[1]); (void)d; return (u < 0 && v > 0) ? (2*M_PI-(v-u))/(2*M_PI) : -2.; };
      lo = .15; hi = 6; for (int i = 0; i < 30; i++) { R mid = std::sqrt(lo*hi), a = ang(mid); if (a < 0) { lo = -1; break; } (a < x ? lo : hi) = mid; } if (lo < 0) { printf("angle failed\n"); break; } b = mk(lo);
      R half = M_PI*x;                                                               // arrival directions at a_0: pi-half, pi+half
      for (int it = 0; it < 4000; it++) { std::vector<C> z; for (int i = 0; i < m; i++) z.push_back(C(uni(-1, 1), uni(-1, 1))); Poly q = make(z); if ((int)q.crit.size() != m-1) continue; R p = uni(0, 2*M_PI); int u = vq(q, M_PI-half-p), v = vq(q, M_PI+half-p); if (u < 0 || u != v) continue;
        std::set<int> in, out; for (int i = 1; i < 120; i++) { int s = vq(q, M_PI-half+2*half*i/120-p); if (s != u) in.insert(s); s = vq(q, M_PI+half+(2*M_PI-2*half)*i/120-p); if (s != u) out.insert(s); } if ((int)in.size() != L || (int)out.size() != Rr) continue;
        std::vector<Poly> qs(k, q); std::vector<R> ph; for (int j = 0; j < k; j++) ph.push_back(p+2*M_PI*j/k); Result r = run(b, qs, ph, 1e-3, ("Theorem 3, k="+std::to_string(k)+" L="+std::to_string(L)+" R="+std::to_string(Rr)).c_str()); if (r.ok) done = 1; break; } } if (!done) printf("Theorem 3 k=%d L=%d R=%d: no example found\n", k, L, Rr); }
}
