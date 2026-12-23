// Curated by Paata Ivanisvili
// Audit program: Morse-Smale classification of the potential U(x)=sum w_j log|x-a_j| on the unit sphere.
// Independent of the constructor's code: critical points by Newton's method on the sphere from a grid (plus starts supplied by the caller),
// separatrices by Dormand-Prince 5(4) in R^3 with unit speed, map type from the rotation system of the zero graph.
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <map>
#include <set>
#include <string>
#include <vector>
#ifndef REAL
#define REAL double
#endif
typedef REAL R; typedef std::complex<R> C;
struct V3 { R x, y, z; };
inline V3 operator+(V3 a, V3 b) { return {a.x+b.x, a.y+b.y, a.z+b.z}; }
inline V3 operator-(V3 a, V3 b) { return {a.x-b.x, a.y-b.y, a.z-b.z}; }
inline V3 operator*(R s, V3 a) { return {s*a.x, s*a.y, s*a.z}; }
inline R dot(V3 a, V3 b) { return a.x*b.x+a.y*b.y+a.z*b.z; }
inline V3 cross(V3 a, V3 b) { return {a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x}; }
inline R norm(V3 a) { return std::sqrt(dot(a, a)); }
inline V3 unit(V3 a) { return (1/norm(a))*a; }
inline V3 lift(C z) { R n = std::norm(z); return {2*z.real()/(1+n), 2*z.imag()/(1+n), (n-1)/(n+1)}; }

struct Crit { V3 p; int type; R U; V3 up, dn; R l1, l2; };          // type 2 = maximum, 1 = saddle; up/dn = unit eigenvectors
struct Result { bool ok; std::string why; int M, S; std::vector<Crit> c; std::vector<std::array<int,2>> down, asc; std::vector<std::array<R,2>> ang; std::string code; R margin; std::vector<int> faces; };

struct Skel {
  std::vector<V3> a; std::vector<R> w; R W;
  void set(const std::vector<V3>& A, const std::vector<R>& ww) { a = A; w = ww; W = 0; for (R t : w) W += t; }
  // |x-a|^2 computed as |x-a|^2 (no cancellation)
  R U(V3 x) const { R s = 0; for (size_t j = 0; j < a.size(); j++) { V3 d = x-a[j]; s += .5*w[j]*std::log(dot(d, d)); } return s; }
  V3 grad(V3 x) const { V3 g{0,0,0}; for (size_t j = 0; j < a.size(); j++) { V3 d = x-a[j]; g = g+(w[j]/dot(d, d))*d; } return g-dot(g, x)*x; }
  // Hessian on the tangent plane in the basis e1,e2 (covariant: second derivative along geodesics)
  void hess(V3 x, V3 e1, V3 e2, R H[3]) const {
    H[0] = H[1] = H[2] = 0;
    for (size_t j = 0; j < a.size(); j++) {
      V3 d = x-a[j]; R q = dot(d, d), u = dot(d, e1), v = dot(d, e2), r = dot(d, x);     // geodesic: x'' = -x
      H[0] += w[j]*((1-r)/q-2*u*u/(q*q)); H[1] += w[j]*(-2*u*v/(q*q)); H[2] += w[j]*((1-r)/q-2*v*v/(q*q));
    }
  }
  static void frame(V3 x, V3& e1, V3& e2) { V3 t = std::fabs(x.x) < .6 ? V3{1,0,0} : V3{0,1,0}; e1 = unit(t-dot(t, x)*x); e2 = cross(x, e1); }
  bool newton(V3& x) const {
    for (int it = 0; it < 80; it++) {
      V3 g = grad(x), e1, e2; frame(x, e1, e2); R H[3]; hess(x, e1, e2, H);
      R g1 = dot(g, e1), g2 = dot(g, e2), D = H[0]*H[2]-H[1]*H[1]; if (D == 0) return false;
      R s = -(H[2]*g1-H[1]*g2)/D, t = -(-H[1]*g1+H[0]*g2)/D, l = std::hypot(s, t);
      if (!(l < 1e300)) return false;
      R c = l > .1 ? .1/l : 1; x = unit(x+(c*s)*e1+(c*t)*e2);
      if (l < 1e-16L) return norm(grad(x)) < 1e-6*W;
    }
    return false;
  }
  std::vector<Crit> critical(const std::vector<V3>& extra, int grid) const {
    std::vector<V3> st = extra; const R ga = M_PI*(3-std::sqrt(5.0));
    for (int i = 0; i < grid; i++) { R z = 1-(2*i+1.0)/grid, r = std::sqrt(1-z*z); st.push_back({r*std::cos(ga*i), r*std::sin(ga*i), z}); }
    std::vector<Crit> out;
    for (V3 x : st) {
      if (!newton(x)) continue;
      bool old = false; for (auto& c : out) if (norm(c.p-x) < 1e-8) { old = true; break; }
      if (old) continue;
      bool sink = false; for (auto& q : a) if (norm(q-x) < 1e-10) sink = true;
      if (sink) continue;
      Crit c; c.p = x; c.U = U(x); V3 e1, e2; frame(x, e1, e2); R H[3]; hess(x, e1, e2, H);
      R m = (H[0]+H[2])/2, d = std::hypot((H[0]-H[2])/2, H[1]); c.l1 = m+d; c.l2 = m-d;      // l1 >= l2
      R th = .5*std::atan2(2*H[1], H[0]-H[2]);                                             // eigenvector of l1
      c.up = std::cos(th)*e1+std::sin(th)*e2; c.dn = -std::sin(th)*e1+std::cos(th)*e2;
      c.type = c.l1 > 0 ? 1 : 2; out.push_back(c);
    }
    return out;
  }
  // unit-speed flow, sg=+1 ascending, -1 descending
  V3 f(V3 x, int sg) const { V3 g = grad(x); R n = norm(g); return (sg/(n+1e-300))*g; }
  // returns index of the sink (sg=-1) or of the critical point (sg=+1, a maximum); -1 failure
  int follow(V3 x, int sg, const std::vector<Crit>& c, const std::vector<R>& rs, const std::vector<R>& rm, V3* last, R tol) const {
    static const R c21=1.L/5, c31=3.L/40,c32=9.L/40, c41=44.L/45,c42=-56.L/15,c43=32.L/9, c51=19372.L/6561,c52=-25360.L/2187,c53=64448.L/6561,c54=-212.L/729,
      c61=9017.L/3168,c62=-355.L/33,c63=46732.L/5247,c64=49.L/176,c65=-5103.L/18656, b1=35.L/384,b3=500.L/1113,b4=125.L/192,b5=-2187.L/6784,b6=11.L/84,
      e1=71.L/57600,e3=-71.L/16695,e4=71.L/1920,e5=-17253.L/339200,e6=22.L/525,e7=-1.L/40;
    R h = 1e-4;
    for (int it = 0; it < 400000; it++) {
      R dmin = 1e9; int im = -1;
      if (sg < 0) { for (size_t j = 0; j < a.size(); j++) { R d = norm(x-a[j]); if (d < rs[j]) { *last = x; return j; } if (d < dmin) dmin = d; } }
      else for (size_t j = 0; j < c.size(); j++) if (c[j].type == 2) { R d = norm(x-c[j].p); if (d < rm[j]) { *last = x; return j; } if (d < dmin) { dmin = d; im = j; } }
      (void)im; if (h > .3*dmin) h = .3*dmin; if (h > .05) h = .05;
      V3 k1=f(x,sg),k2=f(x+(h*c21)*k1,sg),k3=f(x+h*(c31*k1+c32*k2),sg),k4=f(x+h*(c41*k1+c42*k2+c43*k3),sg),k5=f(x+h*(c51*k1+c52*k2+c53*k3+c54*k4),sg),
         k6=f(x+h*(c61*k1+c62*k2+c63*k3+c64*k4+c65*k5),sg); V3 y=x+h*(b1*k1+b3*k3+b4*k4+b5*k5+b6*k6); V3 k7=f(y,sg);
      R er = h*norm(e1*k1+e3*k3+e4*k4+e5*k5+e6*k6+e7*k7);
      if (er <= tol || h < 1e-15) x = unit(y);
      R q = er > 0 ? .9*std::pow(tol/er, .2) : 4; h *= std::min((R)4, std::max((R).2, q));
    }
    return -1;
  }
  Result classify(const std::vector<V3>& extra = {}, int grid = 400, R tol = 1e-11, bool wantAsc = true) const {
    Result r; r.ok = false; r.margin = 1e9; int k = a.size(); r.c = critical(extra, grid); auto& c = r.c; r.M = r.S = 0;
    for (auto& q : c) (q.type == 2 ? r.M : r.S)++;
    if (r.S-r.M != k-2) { r.why = "index"; return r; }
    std::vector<R> rs(k, 1e9), rm(c.size(), 1e9);
    for (int j = 0; j < k; j++) { for (int i = 0; i < k; i++) if (i != j) rs[j] = std::min(rs[j], norm(a[i]-a[j])); for (auto& q : c) rs[j] = std::min(rs[j], norm(q.p-a[j])); rs[j] *= 1e-7L; }
    for (size_t i = 0; i < c.size(); i++) { for (size_t j = 0; j < c.size(); j++) if (i != j) rm[i] = std::min(rm[i], norm(c[i].p-c[j].p)); for (auto& q : a) rm[i] = std::min(rm[i], norm(q-c[i].p)); rm[i] *= .05; }
    struct Dart { int v; R ang; }; std::vector<Dart> D; r.down.clear(); r.asc.clear();
    for (size_t i = 0; i < c.size(); i++) if (c[i].type == 1) {
      R e = std::min((R)1e-5, (R)1e-3*rm[i]/(R).05); std::array<int,2> dn, as; std::array<R,2> an;
      for (int s = 0; s < 2; s++) {
        V3 x = unit(c[i].p+((s ? -e : e))*c[i].dn), l; dn[s] = follow(x, -1, c, rs, rm, &l, tol);
        if (dn[s] < 0) { r.why = "descend"; return r; }
        V3 e1, e2, p = a[dn[s]]; frame(p, e1, e2); an[s] = std::atan2(dot(l-p, e2), dot(l-p, e1)); D.push_back({dn[s], an[s]});
        if (wantAsc) { x = unit(c[i].p+((s ? -e : e))*c[i].up); as[s] = follow(x, 1, c, rs, rm, &l, tol); if (as[s] < 0) { r.why = "ascend"; return r; } }
      }
      r.down.push_back(dn); r.asc.push_back(as); r.ang.push_back(an);
    }
    // rotation system of the zero graph; darts 2s, 2s+1
    int nd = D.size(); std::vector<int> nxt(nd); std::vector<std::vector<int>> at(k);
    for (int i = 0; i < nd; i++) at[D[i].v].push_back(i);
    for (auto& v : at) { std::sort(v.begin(), v.end(), [&](int i, int j) { return D[i].ang < D[j].ang; });
      for (size_t i = 0; i < v.size(); i++) { int j = v[(i+1)%v.size()]; nxt[v[i]] = j; if (v.size() > 1) { R d = D[j].ang-D[v[i]].ang; if (d < 0) d += 2*M_PI; r.margin = std::min(r.margin, d); } } }
    // faces and connectivity
    std::vector<int> seen(nd, 0); int F = 0; for (int i = 0; i < nd; i++) if (!seen[i]) { F++; int j = i, L = 0; do { seen[j] = 1; L++; j = nxt[j^1]; } while (j != i); r.faces.push_back(L); }
    if (F != r.M) { r.why = "faces"; return r; }
    std::vector<int> pr(nd); for (int i = 0; i < nd; i++) pr[nxt[i]] = i;
    std::string best; for (int o = 0; o < 2; o++) for (int st = 0; st < nd; st++) {
      std::vector<int> id(nd, -1), q; id[st] = 0; q.push_back(st); std::string s; const std::vector<int>& N = o ? pr : nxt;
      for (size_t h = 0; h < q.size(); h++) { int d = q[h]; for (int t : {N[d], d^1}) { if (id[t] < 0) { id[t] = q.size(); q.push_back(t); } s += char('A'+id[t]); } }
      if ((int)q.size() != nd) { r.why = "disconnected"; return r; }
      if (best.empty() || s < best) best = s; }
    r.code = best; r.ok = true; return r;
  }
  // degrees of K from ascending ends, degrees of G, multiplicities, number of loops
  static std::string describe(const Result& r, int k) {
    std::map<int,int> dk; std::vector<int> dg(k, 0); std::map<std::pair<int,int>,int> mu; int loops = 0;
    
    for (auto& s : r.down) { dg[s[0]]++; dg[s[1]]++; if (s[0] == s[1]) loops++; else mu[{std::min(s[0], s[1]), std::max(s[0], s[1])}]++; }
    std::vector<int> K, m; K = r.faces; (void)dk; for (auto& q : mu) m.push_back(q.second);
    std::sort(K.begin(), K.end()); std::sort(dg.begin(), dg.end()); std::sort(m.rbegin(), m.rend());
    std::string o = "M="+std::to_string(r.M)+" S="+std::to_string(r.S)+" loops="+std::to_string(loops)+" mult="; for (int t : m) o += std::to_string(t);
    o += " degG="; for (int t : dg) o += std::to_string(t)+","; o += " degK="; for (int t : K) o += std::to_string(t)+","; return o;
  }
};
