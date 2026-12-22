// Curated by Paata Ivanisvili
// Audit A (d=3), 113-bit arithmetic: maximal section areas M1, M2 of K1 (polynomial H1) and K2 (p2(+-y)^2=p1(+-y)^2 +- zeta(y), y>=y0,
// zeta piecewise Chebyshev on given panels), computed directly from the geometry:  A(x,tau)=(2/x) int sqrt(N) q dy, dA/dtau=0.
// input (text): nH H1[]; y0 P ND ub[0..P] Z[j][k] (coefficient j on panel k); nx x[] tau0[].   output: x M1 tau1 M2 tau2 (M2-M1)
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; typedef __float128 Q; typedef vector<Q> V;
static Q rd() { char b[256]; if (scanf("%255s", b) != 1) exit(1); return strtoflt128(b, 0); }
static void pr(Q x) { char b[128]; quadmath_snprintf(b, 128, "%.33Qe", x); printf("%s ", b); }
static const int NG = 40, NJ = 44; static V gx, gw; static V H, D1, D2; static Q y0; static int P, ND; static V ub, mid, hl; static vector<V> Z, dZ, J[2];
static Q pv(const V& c, Q y) { Q r = 0; for (int i = c.size() - 1; i >= 0; --i) r = r*y + c[i]; return r; }
static V pd(const V& c) { V r; for (size_t k = 1; k < c.size(); ++k) r.push_back(c[k]*(Q)k); return r; }
static Q cl(const V& c, Q t) { Q b1 = 0, b2 = 0; for (int i = c.size() - 1; i > 0; --i) { Q b = 2*t*b1 - b2 + c[i]; b2 = b1; b1 = b; } return t*b1 - b2 + c[0]; }
static void gauss(int n) { gx.resize(n); gw.resize(n); for (int i = 0; i < n; ++i) { Q x = cosq(M_PIq*(i + 0.75Q)/(n + 0.5Q)), dp = 0; for (int it = 0; it < 100; ++it) { Q p0 = 1, p1 = x; for (int k = 2; k <= n; ++k) { Q p = ((2*k - 1)*x*p1 - (k - 1)*p0)/k; p0 = p1; p1 = p; } dp = n*(x*p1 - p0)/(x*x - 1); Q d = p1/dp; x -= d; if (fabsq(d) < 1e-33Q) break; } gx[i] = x; gw[i] = 2/((1 - x*x)*dp*dp); } }
static V cheb_from(const V& f) { int n = f.size(); V c(n); for (int j = 0; j < n; ++j) { Q s = 0; for (int k = 0; k < n; ++k) s += f[k]*cosq(M_PIq*j*(2*k + 1)/(2*(Q)n)); c[j] = s*(j ? 2 : 1)/n; } return c; }
static V cheb_int(const V& c) { int n = c.size(); V d(n + 1); V e = c; e.push_back(0); e.push_back(0); d[1] = e[0] - e[2]/2; for (int j = 2; j <= n; ++j) d[j] = (e[j-1] - e[j+1])/(2*j); Q s = 0; for (int j = 1; j <= n; ++j) s += (j % 2 ? -1 : 1)*d[j]; d[0] = -s; return d; }
static V cheb_der(const V& c) { int n = c.size(); V d(n + 1, 0); for (int j = n - 1; j > 0; --j) d[j-1] = (j + 1 < n ? d[j+1] : 0) + 2*j*c[j]; d[0] /= 2; d.resize(n); return d; }
static int loc(Q a, Q& t) { int k = int(upper_bound(ub.begin(), ub.end(), a - y0) - ub.begin()) - 1; if (k < 0) k = 0; if (k > P - 1) k = P - 1; t = (a - y0 - mid[k])/hl[k]; if (t > 1) t = 1; if (t < -1) t = -1; return k; }
static void pqX(Q y, bool two, Q& p, Q& q, Q& X) { Q h = pv(H, y), h1 = pv(D1, y), h2 = pv(D2, y); p = h - y*h1; q = p + (1 - y*y)*h2; X = y*h + (1 - y*y)*h1; if (!two) return; int sg = y > 0 ? 1 : -1; Q a = sg*y; if (a <= y0) return; if (a > 1) a = 1;
  Q t; int k = loc(a, t); Q z = cl(Z[k], t), dz = cl(dZ[k], t), j = cl(J[sg > 0 ? 0 : 1][k], t), p1 = p, p2 = sqrtq(p1*p1 + sg*z), H2 = h - a*j, dp1 = -y*h2, dp2 = (2*p1*dp1 + dz)/(2*p2); p = p2; q = p2 - (1 - a*a)*dp2/y; X = (H2 - (1 - a*a)*p2)/y; }
static Q endp(Q x, Q tau, int sg, bool two) { if (x == 1) return 1; Q t = sqrtq(x); for (int it = 0; it < 60; ++it) { if (t > 1) t = 1; Q y = sg*t, p, q, X; pqX(y, two, p, q, X); Q f = x*(1 - y*y)*p*p - (1 - x)*(tau - X)*(tau - X), d = -2*x*y*p*q + 2*(1 - x)*(tau - X)*q, e = -f/(sg*d); t += e; if (fabsq(e) < 1e-33Q || (it > 10 && fabsq(e) < 1e-31Q)) break; } return t > 1 ? (Q)1 : t; }
static void AD(Q x, Q tau, bool two, Q& A, Q& D) { Q yp = endp(x, tau, 1, two), ym = endp(x, tau, -1, two), c = (yp - ym)/2, h = (yp + ym)/2; V b; b.push_back(-M_PI_2q); for (int k = P; k >= 0; --k) if (y0 + ub[k] < ym) b.push_back(asinq((-(y0 + ub[k]) - c)/h)); for (int k = 0; k <= P; ++k) if (y0 + ub[k] < yp) b.push_back(asinq((y0 + ub[k] - c)/h)); b.push_back(M_PI_2q);
  A = D = 0; for (size_t i = 0; i + 1 < b.size(); ++i) { int m = (int)ceilq((b[i+1] - b[i])/0.4Q); if (m < 1) m = 1; for (int s = 0; s < m; ++s) { Q lo = b[i] + (b[i+1] - b[i])*s/m, hi = b[i] + (b[i+1] - b[i])*(s + 1)/m, md = (lo + hi)/2, r = (hi - lo)/2; for (int g = 0; g < NG; ++g) { Q th = md + r*gx[g], sn, cs; sincosq(th, &sn, &cs); Q y = c + h*sn, p, q, X; pqX(y, two, p, q, X); cs *= h; Q R = sqrtq((x*(1 - y*y)*p*p - (1 - x)*(tau - X)*(tau - X))/(cs*cs)); A += r*gw[g]*R*cs*cs*q; D += r*gw[g]*(tau - X)*q/R; } } } A *= 2/x; }
static Q M(Q x, Q& tau, bool two) { Q A, D; if (x == 1) { AD(x, 0, two, A, D); tau = 0; return A; } Q a = tau, b = tau + 1e-6Q, fa, fb; AD(x, a, two, A, fa); AD(x, b, two, A, fb); for (int it = 0; it < 12; ++it) { Q c = b - fb*(b - a)/(fb - fa); a = b; fa = fb; b = c; AD(x, b, two, A, fb); if (fabsq(b - a) < 1e-19Q) break; } tau = b; return A; }
int main() { gauss(NG); int n = (int)rd(); H.resize(n); for (auto& v : H) v = rd(); D1 = pd(H); D2 = pd(D1); y0 = rd(); P = (int)rd(); ND = (int)rd(); ub.resize(P + 1); for (auto& v : ub) v = rd(); mid.resize(P); hl.resize(P); for (int k = 0; k < P; ++k) { mid[k] = (ub[k+1] + ub[k])/2; hl[k] = (ub[k+1] - ub[k])/2; }
  Z.assign(P, V(ND + 1)); for (int j = 0; j <= ND; ++j) for (int k = 0; k < P; ++k) Z[k][j] = rd(); for (int k = 0; k < P; ++k) { V d = cheb_der(Z[k]); for (auto& v : d) v /= hl[k]; dZ.push_back(d); }
  for (int s = 0; s < 2; ++s) { int sg = s ? -1 : 1; Q off = 0; for (int k = 0; k < P; ++k) { V f(NJ); for (int i = 0; i < NJ; ++i) { Q t = cosq(M_PIq*(2*i + 1)/(2*(Q)NJ)), a = y0 + mid[k] + hl[k]*t, p, q, X; pqX(sg*a, false, p, q, X); Q z = cl(Z[k], t); f[i] = sg*z/(sqrtq(p*p + sg*z) + p)/(a*a); } V c = cheb_int(cheb_from(f)); Q tot = 0; for (auto& v : c) { v *= hl[k]; tot += v; } c[0] += off; off += tot; J[s].push_back(c); } }
  int nx = (int)rd(); V xs(nx), t0(nx); for (auto& v : xs) v = rd(); for (auto& v : t0) v = rd();
  for (int i = 0; i < nx; ++i) { Q t1 = t0[i], m1 = M(xs[i], t1, false), t2 = t1, m2 = M(xs[i], t2, true); pr(xs[i]); pr(m1); pr(t1); pr(m2); pr(t2); pr(m2 - m1); printf("\n"); fflush(stdout); } }
