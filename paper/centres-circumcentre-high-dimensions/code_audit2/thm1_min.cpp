// Curated by Paata Ivanisvili
// Theorem 1, Sections 2.3 and 2.4: own evaluation (floating point) of the excess
//   E(c,t,y,h) = max_kappa J_kappa + max(A,D) - rhs      (region 1: rhs = rho^+_d(c,t);  region 2: rhs of (2.12))
// by multistart local minimisation; also d = 7 (Section 7 says "too weak by about 0.02") and y = 0 with the second term of D omitted.
// The integrals use Gauss-Legendre on pieces between the kinks (no monotone sums as in the certificate).
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
#include <functional>
using namespace std;
static vector<double> gx, gw;
static void gl(int n) { for (int i = 0; i < n; i++) { double x = cos(M_PI*(i+.75)/(n+.5)), pp = 1; for (int k = 0; k < 100; k++) { double p0 = 1, p1 = 0; for (int j = 0; j < n; j++) { double p2 = p1; p1 = p0; p0 = ((2*j+1)*x*p1-j*p2)/(j+1); } pp = n*(x*p0-p1)/(x*x-1); double dx = p0/pp; x -= dx; if (fabs(dx) < 1e-15) break; } gx.push_back(x); gw.push_back(2/((1-x*x)*pp*pp)); } }
static double integ(const function<double(double)>& f) { const int P = 48; double s = 0; for (int i = 0; i < P; i++) { double a = M_PI/2*i/P, b = M_PI/2*(i+1)/P; for (size_t j = 0; j < gx.size(); j++) s += gw[j]*(b-a)/2*f((a+b)/2+(b-a)/2*gx[j]); } return s/2; }
static double gam(double d) { return exp(lgamma(d/2)-lgamma((d+1)/2))/sqrt(M_PI); }
static double excess(double d, double c, double t, double y, double h, int reg, bool y0omit = false) {
  double n = d-1, th = t*y, m = h*t*sqrt(max(0., 1-y*y)), best = 0;
  for (int k = 0; k <= 5; k++) { double ka = k/5., r = max(0., 1-th+ka*th*(y-t)-ka*ka*m*m), V = th*(1-ka*y)*(1+ka*t);
    best = max(best, integ([&](double p) { double C = cos(p), S = sin(p); return max(t*C, ka*th*C+sqrt(max(0., r*S*S-V*C*C))); })); }
  double A = integ([&](double p) { double C = cos(p), S = sin(p); return max(c*C, sqrt(max(0., S*S-th))); });
  double r2 = th > 1e-14 ? m*m/th : 0, D = t > 0 ? integ([&](double p) { double C = cos(p), S = sin(p); double w = (y0omit || r2 == 0) ? 0 : sqrt(max(0., r2*S*S-th*C*C)); return max(max(c*C, w), .5*((c+y)*C+(m/t-sqrt(1-t*t)/n)*S)); }) : 0;
  double L = best+max(A, D), v = gam(d)/(d-2), z = c+(c-t)/(d-2);
  if (reg == 2) return L-(c+max(0., c-t)/(d-2)+2*(1-t)/(d-2));
  double X = (n*c-t)*t/d, mx = 0; for (int i = 0; i <= 2000; i++) { double mu = .4*i/2000, Z = 1-mu*mu-2/(d+1)*(1-(1+1/d)*mu+X); mx = max(mx, min(z+mu/(d-2), d/(d-2)*sqrt(max(0., Z)))); }
  return L-min(z/(1-v), mx); }
int main() { gl(8); mt19937 g(5); uniform_real_distribution<double> U(0, 1);
  auto c0 = [&](double d, double t) { return 1-(1+gam(d)-t)/(d-1); };
  auto search = [&](double d, int reg, bool y0, int starts) { double lo = reg == 1 ? 0 : .9, hi = reg == 1 ? .9 : .9875; vector<double> B; double bv = 9;
    for (int s = 0; s < starts; s++) { double x[4]; x[1] = lo+(hi-lo)*U(g); x[0] = U(g); x[2] = y0 ? 0 : U(g); x[3] = U(g);
      auto F = [&](double* q) { double t = q[1], cl = min(1., c0(d, t)); return excess(d, cl+(1-cl)*q[0], t, q[2], q[3], reg, y0); }; double v = F(x), st = .3;
      for (int it = 0; it < 260; it++) { double z[4]; for (int i = 0; i < 4; i++) z[i] = x[i]+st*(U(g)-.5)*(U(g) < .6); z[0] = min(1., max(0., z[0])); z[1] = min(hi, max(lo, z[1])); z[2] = y0 ? 0 : min(1., max(0., z[2])); z[3] = min(1., max(0., z[3])); double w = F(z); if (w < v) { v = w; copy(z, z+4, x); } else st = max(1e-4, st*.97); }
      if (v < bv) { bv = v; double cl = min(1., c0(d, x[1])); B = {cl+(1-cl)*x[0], x[1], x[2], x[3]}; } }
    printf("d=%g region %d%s: smallest excess %.5f at c=%.4f t=%.4f y=%.4f h=%.4f\n", d, reg, y0 ? " (y=0, second term of D omitted)" : "", bv, B[0], B[1], B[2], B[3]); fflush(stdout); };
  search(8, 1, false, 60); search(8, 2, false, 40); search(8, 1, true, 20); search(8, 2, true, 15); search(9, 1, false, 30); search(7, 1, false, 60); search(7, 2, false, 30); search(6, 1, false, 30); }
