// Curated by Paata Ivanisvili
// Check 1 of PLANAR_LOWER.md: end-to-end test of pl_check.cpp (floating point, evidence only).  For random rho0 in a cell and random targets (R,r*) an
// admissible polygon S is optimized (small a(S), farthest point near the target); then a(S) must not be below the bound that pl_check claims for the
// cell of (rho0, R(S), r*(S)):  a(S) >= L56(rho0) - 0.10 + slack.   ./test_curves dumpfile runs seed
#define main main_minimize
#include "minimize.cpp"
#undef main
static vector<D> cellsv; static vector<double> T0, T1;
static double L56(double x) { size_t i = 0; while (i+2 < T0.size() && T0[i+1] <= x) i++; return T1[i]+(T1[i+1]-T1[i])*(x-T0[i])/(T0[i+1]-T0[i]); }
static void far(const vector<P2> &V, double &R, double &r) { R = r0; r = 0; for (auto &p : V) { double n = hypot(p.z, p.s); if (n > R) { R = n; r = atan2(p.z, p.s); } } if (r > PI/2) r = PI-r; }
int main(int c, char **v) { { FILE *g = fopen("../code_Q2/lower_target_56.txt", "r"); char ln[600]; while (fgets(ln, 600, g)) { double a, b; if (ln[0] != '#' && sscanf(ln, "%lf %lf", &a, &b) == 2) { T0.push_back(a); T1.push_back(b); } } fclose(g); }
  { FILE *g = fopen(v[1], "r"); D q(8); while (fscanf(g, "%lf %lf %lf %lf %lf %lf %lf %lf", &q[0], &q[1], &q[2], &q[3], &q[4], &q[5], &q[6], &q[7]) == 8) cellsv.push_back(q); fclose(g); }
  int runs = atoi(v[2]); mt19937_64 g(atoi(v[3])); for (int i = 0; i <= 2000; i++) BT[i] = betaF(1+(MS-1)*i/2000); uniform_real_distribution<double> U(0, 1); normal_distribution<double> G; double wr = 1e9; int used = 0, below = 0, nocell = 0; vector<double> df;
  double c0 = cellsv[0][0], c1 = cellsv[0][1]; for (auto &q : cellsv) { c0 = min(c0, q[0]); c1 = max(c1, q[1]); }
  for (int st = 0; st < runs; st++) { r0 = c0+(c1-c0)*U(g); double Rt = max(1.0, r0)+(MS-max(1.0, r0))*sqrt(U(g)), rt = PI/2*U(g); int k = 1+int(U(g)*6); D x(2*k); for (int i = 0; i < k; i++) { x[i] = G(g); x[k+i] = 0.7+0.5*U(g); } double W = 3, W2 = U(g) < 0.7 ? 2 : 0.0;
    auto f = [&](const D &y) { for (int i = 0; i < k; i++) if (fabs(y[i]) > 14 || y[k+i] < 0.05) return 1e9; vector<P2> T; if (!decode(y, T)) return 1e9; double R, r; far(T, R, r); double q = viol(T, false); return aval(T)+W*q+0.02*W*sqrt(q)+W2*(fabs(R-Rt)+0.3*fabs(r-rt)); };
    double cost = 0; for (int rd = 0; rd < 4; rd++) { W = rd == 0 ? 3 : rd == 1 ? 15 : rd == 2 ? 80 : 1000; cost = f(x); double h = rd ? 0.05 : 0.3; while (h > 1e-7) { bool imp = false; for (int t = 0; t < 5*k; t++) { D y = x; if (U(g) < 0.5) { int i = int(U(g)*2*k); y[i] += h*G(g)*(i < k ? 3 : 1); } else for (auto &q : y) q += h*0.5*G(g); double z = f(y); if (z < cost-1e-13) { cost = z; x = y; imp = true; } } if (!imp) h *= 0.7; } }
    vector<P2> T; if (!decode(x, T) || viol(T, true) > 2e-5) continue; double R, r; far(T, R, r); double sl = 1e9; bool in = false; for (auto &q : cellsv) if (r0 >= q[0] && r0 <= q[1] && R >= q[2]-1e-6 && R <= q[3]+1e-6 && r >= q[4]-1e-6 && r <= q[5]+1e-6) { in = true; sl = min(sl, q[6]); }
    if (!in) { nocell++; continue; } used++; double d = aval(T)-(L56(r0)-0.10+sl); df.push_back(d); if (d < -1e-4) { below++; printf("BELOW: rho0 %.5f R %.5f r* %.4f a %.6f bound %.6f viol %.1e\n", r0, R, r, aval(T), aval(T)-d, viol(T, true)); } wr = min(wr, d); }
  sort(df.begin(), df.end()); printf("%s: curves %d, in an empty cell %d, below the bound %d; a(S) - bound: min %.5f, 1%% %.4f, 10%% %.4f, median %.4f\n", v[1], used, nocell, below, wr, used ? df[used/100] : 0, used ? df[used/10] : 0, used ? df[used/2] : 0); }
