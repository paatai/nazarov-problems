// Curated by Paata Ivanisvili
// Audit of Theorem PL (a) (PLANAR_LOWER.md): own program, written from Sections 1-3 of that file, not from code_PL/.
// Differences from code_PL/lower.cpp:
//  * the point P = beta' u(w), w = r*+pi/2, is replaced on every cell of r* by ONE fixed point P0 = b0 u(wc), wc a node, that lies below every arc of the cell
//    (chord from V* to P, or from P to -A_0). So P is never rounded, no neighbour can change its order with P, and Proposition 2 is used with P0;
//  * the errors of the rounding of the circle vertices come from one-variable convexity of F + sum (C_j/2)[(r_j-a)(r_j-b)+delta^2/4]; between circle vertices C_j = lambda R sin(gap/2)/2 for each edge;
//  * other nodes, other cells of r*, scalar type REAL (long double by default).
// usage: own_lower table MU rows_from rows_to slack [step in degrees] [ratio of the steps near the axes]    (table: rho0 L; L linear between the rows)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
#ifndef REAL
#define REAL long double
#endif
typedef REAL D; const D PI = 3.14159265358979323846264338327950288L; const int NL = 24; static D lam[NL], MU, MS, b1 = (D)1e-4L;
static vector<D> ph, S, C, dl; static int n, m;                       // nodes ph[0..n-1], ph[m] = pi/2
static vector<D> E1, E0, Bt;                                         // circle edges (radius 1): lam*E1 - E0 ; best chains
static inline D cl(D x) { return min((D)1, max((D)-1, x)); }
static D beta(D v) { D t = PI * PI / 4 - v * v, b = t > 1 ? sqrt(t) : (D)1, K = PI / 2 * (1 - 1 / b), lo = 0, hi = PI / 2; for (int i = 0; i < 80; i++) { D x = (lo + hi) / 2; if (x - sin(x) < K) lo = x; else hi = x; } return max(MU, b * cos(hi) - (D)1e-12L); }
static inline D II(D z1, D s1, D z2, D s2) { D t = (z2 - z1) / z1; return (s1 * z2 - s2 * z1) * (fabs(t) < (D)1e-8L ? (1 - t / 2 + t * t / 3) / z1 : log1p(t) / (z2 - z1)); }     // int rho dr/sin r over an edge
static void setup(D step, D ratio) {
  vector<D> h; for (D x = b1; x < PI / 4 - step / 2; x += min(step, ratio * x)) h.push_back(x); h.push_back(PI / 4); vector<D> B = h; for (int i = (int)h.size() - 2; i >= 0; i--) B.push_back(PI / 2 - h[i]); m = B.size();
  ph = B; ph.push_back(PI / 2); for (D x : B) ph.push_back(PI / 2 + x); n = ph.size(); for (int i = 0; i < n; i++) { S.push_back(sin(ph[i])); C.push_back(cos(ph[i])); dl.push_back(max(i ? ph[i] - ph[i - 1] : (D)0, i + 1 < n ? ph[i + 1] - ph[i] : (D)0)); }
  E1.assign(n * n, 0); E0 = E1; Bt.assign((size_t)n * n * NL, -(D)1e30L);
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { D x = ph[j] - ph[i], e = (dl[i] * dl[i] + dl[j] * dl[j]) / 16 * sin(min(PI / 2, (x + dl[i] + dl[j]) / 2)); if (j - i <= 2) e = max(e, x * x * x / 24); E1[i * n + j] = 2 * sin(x / 2) + e; E0[i * n + j] = II(S[i], C[i], S[j], C[j]); }
  for (int i = n - 1; i >= 0; i--) { D *bi = &Bt[(size_t)i * n * NL]; for (int l = 0; l < NL; l++) bi[i * NL + l] = 0; for (int k = i + 1; k < n; k++) { D f[NL]; for (int l = 0; l < NL; l++) f[l] = lam[l] * E1[i * n + k] - E0[i * n + k]; const D *bk = &Bt[(size_t)k * n * NL]; for (int j = k; j < n; j++) for (int l = 0; l < NL; l++) bi[j * NL + l] = max(bi[j * NL + l], f[l] + bk[j * NL + l]); } } }
#define BT(i, j) (&Bt[((size_t)(i) * n + (j)) * NL])
// sup of (R cos r - rho0)_+/sin^2 r over a node interval that contains an admissible vertex: R cos r' <= rho0 + t R sin r'
static D pole(D lo, D hi, D t, D R1, D r0) { if (lo >= PI / 2 - (D)1e-15L) return 0; D a = R1 * cos(lo) - r0, b = t * R1 * sin(hi) + R1 * (cos(lo) - cos(hi)); return max((D)0, min(a, b)) / (sin(lo) * sin(lo)); }
struct Box { D r[2], R[2]; vector<D> toA[4], fr[4]; vector<D> pA, pE; };
static void prep(Box &q) { D r0 = q.r[0], r1 = q.r[1], R1 = q.R[1], tm = sqrt(max((D)0, r1 * r1 / MU / MU - 1)) + (D)1e-12L, wd = (q.R[1] - q.R[0]) + (r1 - r0); q.pA.assign(n, 0); q.pE.assign(n, 0);
  for (int k = 0; k < n; k++) for (int u = k - 1; u <= k; u++) if (u >= 0 && u + 1 < n) { q.pA[k] = max(q.pA[k], pole(ph[u], ph[u + 1], tm, R1, r0)); q.pE[k] = max(q.pE[k], pole(PI - ph[u + 1], PI - ph[u], 1, R1, r0)); }
  for (int c = 0; c < 4; c++) { D r = q.r[c / 2], R = q.R[c % 2]; vector<D> G(n * NL), H(n * NL); for (int k = 0; k < n; k++) { D z = R * S[k], y = R * C[k], la = hypot(z, y - r), le = hypot(z, y + r), lg = r * log(z / (2 * r)), e = dl[k] * dl[k] / 8; for (int l = 0; l < NL; l++) { G[k * NL + l] = lam[l] * (la + e * (la + wd + R1 * dl[k]) / 4) - lg + e * q.pA[k]; H[k * NL + l] = lam[l] * (le + e * (le + wd + R1 * dl[k]) / 4) - lg + e * q.pE[k]; } }
    q.toA[c].assign(n * NL, -(D)1e30L); q.fr[c] = q.toA[c]; for (int i = 0; i < n; i++) { D *o = &q.toA[c][i * NL]; for (int k = 0; k <= i; k++) { const D *b = BT(k, i), *g = &G[k * NL]; for (int l = 0; l < NL; l++) o[l] = max(o[l], g[l] + R * b[l]); } o = &q.fr[c][i * NL]; for (int k = i; k < n; k++) { const D *b = BT(i, k), *g = &H[k * NL]; for (int l = 0; l < NL; l++) o[l] = max(o[l], g[l] + R * b[l]); } } } }
static long evals = 0; extern int ONE;                 // ONE >= 0: only this lambda (for dirmax.cpp)
// X = radius at the angle wc of a chord between points at the angles rU <= wc <= rV
static vector<vector<float>> TI, TS;                       // [k+1][i*(n-kw-1)+j-kw-1]: lower and upper bound (rounded outwards)
static void crossings() { TI.resize(m); TS.resize(m); for (int k = -1; k < m - 1; k++) { int kw = k < 0 ? m : m + 1 + k, w = n - kw - 1; D wc = ph[kw]; auto &I = TI[k + 1]; auto &Q = TS[k + 1]; I.assign((size_t)kw * max(w, 0), 0); Q = I;
  for (int i = max(0, k - 1); i < kw; i++) { D a = i ? ph[i - 1] : ph[0], b = ph[i + 1]; for (int j = kw + 1; j < n; j++) { D c = ph[j - 1], d = j + 1 < n ? ph[j + 1] : ph[n - 1]; D qa = (a + c) / 2 - wc, qb = (b + d) / 2 - wc, tM = max(fabs(qa), fabs(qb)), tm = qa <= 0 && qb >= 0 ? (D)0 : min(fabs(qa), fabs(qb)), cM = cos((d - a) / 2), lo = cos(tM) / cos((c - b) / 2), hi = cM > (D)1e-12L ? cos(tm) / cM : (D)1e30L;      // R/X = cos(wc-(rU+rV)/2)/cos((rV-rU)/2)
      I[(size_t)i * w + j - kw - 1] = (float)(lo * (1 - 1e-6)); Q[(size_t)i * w + j - kw - 1] = (float)min((D)1e30L, hi * (1 + 1e-6)); } } } }
// cell k of r*: k=-1: [0,ph0], wc = pi/2 ; 0<=k<m-1: [(ph[k-1]+ph[k])/2 , (ph[k]+ph[k+1])/2] (from ph0 for k=0), wc = ph[k]+pi/2 = ph[m+1+k] ; k = m-1: up to pi/2, no condition at P
static D cell(const Box &q, int k, const D L[2], int *bl) { evals++; D r0 = q.r[0], r1 = q.r[1], R0 = q.R[0], R1 = q.R[1], bp = beta(R0), tm = sqrt(max((D)0, r1 * r1 / MU / MU - 1)) + (D)1e-12L, wd = (R1 - R0) + (r1 - r0);
  D lo = k < 0 ? 0 : k == 0 ? ph[0] : (ph[k - 1] + ph[k]) / 2, hi = k < 0 ? ph[0] : k == m - 1 ? PI / 2 : (ph[k] + ph[k + 1]) / 2; int kw = k < 0 ? m : m + 1 + k;
  if (R0 * cos(hi) - r1 > tm * R1 * sin(hi)) return (D)1e9L; if (1 / r1 > sin(hi) / bp + cos(lo) / R0 + (D)1e-12L) return (D)1e9L;      // (c), (d) of Section 1
  vector<D> F(4 * NL, -(D)1e30L); bool voidP = k == m - 1 || (k >= 0 && 1 / (r0 * sin(lo)) + cos(lo) / (sin(lo) * R0) <= 1 / bp - (D)1e-12L);
  int v0 = max(0, k - 1), v1 = min(k + 1, m);
  if (voidP) { for (int c = 0; c < 4; c++) for (int v = v0; v <= v1; v++) for (int l = 0; l < NL; l++) F[c * NL + l] = max(F[c * NL + l], q.toA[c][v * NL + l] + q.fr[c][v * NL + l]); }
  else { D wc = ph[kw], h2 = hi - (wc - PI / 2), h1 = (wc - PI / 2) - lo, oc = PI - wc, x = 1 / bp + sin(h2) / R0; if (h1 > 0) { D u = tan(h1); x = max(x, max(1 / (bp * cos(h1)), (sin(oc) / (bp * cos(h1)) + u / r0) / (sin(oc) + u * cos(oc)))); }
    D b0 = 1 / x * (1 - (D)1e-14L), pz = b0 * sin(wc), ps = b0 * cos(wc);                                 // every arc of the cell passes above P0 = (pz,ps)
    int i0 = max(0, k - 1);                                                                             // circle vertices before P0: nodes i0..kw ; after P0: nodes kw..n-1 ; index n: A_0
    vector<char> aE(n + 1, 0), bE(n + 1, 0); vector<int> jA(n + 1, 0), jB(n + 1, n);      // admitted: edges over P0 to j <= jA (type A), neighbours j >= jB of P0 (type B); supersets
    vector<D> ze(n + 1, 0);
    D zc = (sqrt(max((D)0, 2 * R1 * R1 - r0 * r0)) - r0) / 2;
    for (int i = (k < 0 ? -1 : i0); i < kw; i = (i < 0 ? i0 : i + 1)) { int id = i < 0 ? n : i; D a = i < 0 ? 0 : i ? ph[i - 1] : ph[0], b = i < 0 ? b1 : ph[i + 1], Ua = i < 0 ? r0 : R0, Ub = i < 0 ? r1 + 4 * b1 : R1;           // U: angle in [a,b] (b <= wc), radius in [Ua,Ub]
      int w = n - kw - 1; const float *I_ = i < 0 ? 0 : &TI[k + 1][(size_t)i * w], *Q_ = i < 0 ? 0 : &TS[k + 1][(size_t)i * w]; int jmax = kw, jmin = n;
      for (int j = kw + 1; j <= n; j++) { D inf, sup; if (i >= 0 && j < n) { inf = I_[j - kw - 1] / R1; sup = Q_[j - kw - 1] / R0; }
        else { D c = j == n ? PI - b1 : ph[j - 1], d = j == n ? PI : j + 1 < n ? ph[j + 1] : ph[n - 1], Va = j == n ? r0 : R0, Vb = j == n ? r1 + (D)2.5L * b1 : R1;       // -A_0 / pole zone, or U = A_0 / pole zone
          // 1/X = [ sin(rV-wc)/|U| + sin(wc-rU)/|V| ] / sin(rV-rU): numerators and denominator are bounded separately on 12 parts of the interval of rU (concavity of sin on [0,pi])
          inf = (D)1e30L; sup = 0; for (int t = 0; t < 12; t++) { D a1 = a + (b - a) * t / 12, a2 = a + (b - a) * (t + 1) / 12, n1 = sin(c - wc), n2 = sin(d - wc), w1 = max((D)0, wc - a2), w2 = max((D)0, wc - a1), m1 = min(sin(w1), sin(w2)), m2 = w1 <= PI / 2 && w2 >= PI / 2 ? (D)1 : max(sin(w1), sin(w2)), g1 = c - a2, g2 = d - a1, sM = g1 <= PI / 2 && g2 >= PI / 2 ? (D)1 : max(sin(g1), sin(g2)), sm = min(sin(g1), sin(min(g2, PI)));
            inf = min(inf, (max((D)0, n1) / Ub + m1 / Vb) / sM); sup = max(sup, sm > (D)1e-14L ? (n2 / Ua + m2 / Va) / sm : (D)1e30L); } }
        bool A = 1 / b0 >= inf * (1 - (D)1e-12L) - (D)1e-12L, Bq = 1 / b0 <= sup * (1 + (D)1e-12L) + (D)1e-12L;
        if (j < n) { if (A) jmax = j; if (Bq && j < jmin) jmin = j; } else { aE[id] = A; bE[id] = Bq; } } jA[id] = jmax; jB[id] = jmin;
      // line from U through P0 meets s = -rho0 - z at zeta = pz - tau (zU - pz), tau = (rho0+pz+ps)/((sU+zU)-(ps+pz)): upper bound over the box
      D zM = 0, zm = (D)1e9L, gM = -(D)1e9L, gm = (D)1e9L; for (int t = 0; t <= 16; t++) { D g = a + (b - a) * t / 16; for (D rr : {Ua, Ub}) { zM = max(zM, rr * sin(g)); zm = min(zm, rr * sin(g)); D e = rr * (sin(g) + cos(g)); gM = max(gM, e); gm = min(gm, e); } } D er = Ub * (b - a) * (b - a) / 256 / 4 + (D)1e-12L; gM += er * 2; gm -= er; zm = min(zm, zm - er * 0);
      D Nm = max((D)0, r0 + pz + ps), NM = max((D)0, r1 + pz + ps), dM = gM - (pz + ps), dm = gm - (pz + ps), g = zm - pz, Z = 0; if (dM > 0) { if (g >= 0) Z = pz - Nm / dM * g; else Z = dm > (D)1e-9L ? pz - NM / dm * g : (D)1e9L; } ze[id] = min(Z, zc); }
    vector<D> eU(4 * (n + 1), 0), cU(n + 1, 0); for (int i = i0; i < kw; i++) { D rh = ph[i + 1], sm = min(sin(i ? ph[i - 1] : ph[0]), sin(rh)); cU[i] = rh > PI / 2 ? max((D)0, R1 * fabs(cos(rh)) - b0 * fabs(cos(wc))) / (sm * sm) : 0; }
    for (int c = 0; c < 4; c++) { D r = q.r[c / 2], R = q.R[c % 2]; const vector<D> &fr = q.fr[c], &toA = q.toA[c]; vector<D> T((n + 1) * NL, -(D)1e30L), P(n * NL, -(D)1e30L);
      for (int j = kw + 1; j < n; j++) { D z = R * S[j], y = R * C[j], le = hypot(z - pz, y - ps), e = dl[j] * dl[j] / 8 * (le + wd + R1 * dl[j]) / 4, I = II(pz, ps, z, y); for (int l = 0; l < NL; l++) P[j * NL + l] = lam[l] * (le + e) - I + fr[j * NL + l]; }
      for (int j = n - 2; j > kw; j--) for (int l = 0; l < NL; l++) P[j * NL + l] = max(P[j * NL + l], P[(j + 1) * NL + l]);      // best right neighbour >= j
      D lE = hypot(pz, ps + r), IE = r * log(pz / (2 * r));
      for (int l = 0; l < NL; l++) T[kw * NL + l] = fr[kw * NL + l];                                                   // a circle vertex rounded to the node wc: no further condition
      for (int i = (k < 0 ? -1 : i0); i < kw; i = (i < 0 ? i0 : i + 1)) { int id = i < 0 ? n : i; D *o = &T[id * NL], le, I, e1 = 0, e0 = 0;
        if (i >= 0) { D z = R * S[i], y = R * C[i]; le = hypot(z - pz, y - ps); I = II(z, y, pz, ps); e1 = dl[i] * dl[i] / 8 * (le + wd + R1 * dl[i]) / 4; e0 = dl[i] * dl[i] / 8 * cU[i]; } else { le = hypot(pz, ps - r); I = r * log(pz / (2 * r)); }
        for (int j = kw + 1; j <= jA[id]; j++) { const D *f = &fr[j * NL]; if (i >= 0) { D a1 = R * E1[i * n + j], a0 = R * E0[i * n + j]; for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * a1 - a0 + f[l]); } else { D z = R * S[j], y = R * C[j], la = hypot(z, y - r), lg = r * log(z / (2 * r)), e = dl[j] * dl[j] / 8; for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (la + e * (la + wd + R1 * dl[j]) / 4) - lg + e * q.pA[j] + f[l]); } }
        if (i >= 0) { D a1 = R * E1[i * n + kw], a0 = R * E0[i * n + kw]; for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * a1 - a0 + fr[kw * NL + l]); }        // edge that ends at the node wc
        else { D z = R * S[kw], y = R * C[kw], la = hypot(z, y - r), lg = r * log(z / (2 * r)), e = dl[kw] * dl[kw] / 8; for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (la + e * (la + wd + R1 * dl[kw]) / 4) - lg + e * q.pA[kw] + fr[kw * NL + l]); }
        if (i >= 0 && aE[id]) { D z = R * S[i], y = R * C[i], l2 = hypot(z, y + r), lg = r * log(z / (2 * r)), e = dl[i] * dl[i] / 8; for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (l2 + e * (l2 + wd + R1 * dl[i]) / 4) - lg + e * q.pE[i]); }
        if (jB[id] < n) for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (le + e1) - I + e0 + P[jB[id] * NL + l]);                                            // type (B)
        if (bE[id]) { for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (le + e1 + lE) - I - IE + e0); D Z = ze[id]; if (Z > 0) { D vs = -r - Z, lV = hypot(pz - Z, ps - vs) + sqrt((D)2) * Z, IV = II(pz, ps, Z, vs) + r * log(Z / (2 * r)); for (int l = 0; l < NL; l++) o[l] = max(o[l], lam[l] * (le + e1 + lV) - I - IV + e0); } } }   // P0 -> -A_0 and type (C)
      if (k < 0) { for (int l = 0; l < NL; l++) F[c * NL + l] = T[n * NL + l]; for (int i = 0; i <= kw; i++) for (int l = 0; l < NL; l++) F[c * NL + l] = max(F[c * NL + l], toA[i * NL + l] + T[i * NL + l]); }
      else for (int v = v0; v <= v1; v++) for (int i = v; i <= kw; i++) { const D *b = BT(v, i), *t = &T[i * NL], *g = &toA[v * NL]; for (int l = 0; l < NL; l++) F[c * NL + l] = max(F[c * NL + l], g[l] + R * b[l] + t[l]); } } }
  D best = -(D)1e30L; for (int l = 0; l < NL; l++) { if (ONE >= 0 && l != ONE) continue; D w = (D)1e30L; for (int s = 0; s < 2; s++) w = min(w, lam[l] * (PI - 16 * b1) - max(F[2 * s * NL + l], F[(2 * s + 1) * NL + l]) - L[s] - (D)1e-9L); if (w > best) { best = w; *bl = l; } } return best; }
#ifndef main
int ONE = -1;
#endif
int main(int argc, char **v) { MU = atof(v[2]); int a0 = atoi(v[3]), a1 = atoi(v[4]); D goal = atof(v[5]), step = (argc > 6 ? atof(v[6]) : 1.2) * PI / 180; for (int l = 0; l < NL; l++) lam[l] = (D)0.45L + (D)0.15L * l; MS = sqrt(PI * PI / 4 - 1); D ratio = argc > 7 ? atof(v[7]) : 0.28; setup(step, ratio); crossings();
  vector<D> X, Y; FILE *f = fopen(v[1], "r"); char buf[400]; double x, y; while (fgets(buf, 400, f)) if (buf[0] != '#' && sscanf(buf, "%lf %lf", &x, &y) == 2) { X.push_back(x); Y.push_back(y); } fclose(f);
  printf("# own program: nodes %d, step %.2Lf deg, ratio %.2Lf, %d values of lambda in [%.2Lf,%.2Lf], bytes per number %d, mu_* = %.2Lf\n", n, (long double)(step * 180 / PI), (long double)ratio, NL, (long double)lam[0], (long double)lam[NL - 1], (int)sizeof(D), (long double)MU); fflush(stdout); D tot = 1e9;
  for (int t = a0; t <= a1 && t + 1 < (int)X.size(); t++) { D L[2] = {Y[t], Y[t + 1]}, worst = (D)1e9L, wR = 0, wr = 0, wl = 0; long e0 = evals; int bad = 0; vector<pair<pair<D, D>, vector<int>>> st; D Ra = max((D)1, X[t]), Rb = MS + (D)1e-15L; int nb = max(1, (int)ceil((Rb - Ra) / (D)0.02L)); vector<int> all; for (int k = -1; k < m; k++) all.push_back(k); for (int i = 0; i < nb; i++) st.push_back({{Ra + (Rb - Ra) * i / nb, Ra + (Rb - Ra) * (i + 1) / nb}, all});
    while (!st.empty()) { auto u = st.back(); st.pop_back(); Box q; q.r[0] = X[t]; q.r[1] = X[t + 1]; q.R[0] = u.first.first; q.R[1] = u.first.second; prep(q); vector<int> re; for (int k : u.second) { int bl = 0; D g = cell(q, k, L, &bl); if (g < goal && q.R[1] - q.R[0] > (D)3e-4L) { re.push_back(k); continue; } if (g < goal) bad++; if (g < worst) { worst = g; wR = q.R[0]; wr = k < 0 ? (D)0 : ph[k] * 180 / PI; wl = lam[bl]; } } if (!re.empty()) { D md = (q.R[0] + q.R[1]) / 2; st.push_back({{md, q.R[1]}, re}); st.push_back({{q.R[0], md}, re}); } }
    printf("row %d rho0 [%.5Lf,%.5Lf] L %.4Lf %.4Lf : smallest slack %.5Lf at R=%.4Lf r*=%.2Lf lambda=%.2Lf  cells %ld %s\n", t, (long double)X[t], (long double)X[t + 1], (long double)L[0], (long double)L[1], (long double)worst, (long double)wR, (long double)wr, (long double)wl, evals - e0, bad ? "NOT VERIFIED" : "ok"); fflush(stdout); tot = min(tot, worst); }
  printf("# smallest slack %.5Lf\n", (long double)tot); return 0; }
