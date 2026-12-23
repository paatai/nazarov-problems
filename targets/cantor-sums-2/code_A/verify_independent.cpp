// Curated by Paata Ivanisvili
// Second, independent verification for Theorem 1 of constructor_A.md (a = 1413/5000, b = 751/2000).
//
// Input: only the grid and the list of deleted cells (first lines of the certificate); the words of the certificate are NOT read.
// The program looks for its own words and its own subdivisions.  Arithmetic: integers, numbers are intervals [lo,hi] of
// multiples of 2^-52, every operation is rounded outwards.  It works in the coordinates (s,x) with the formulas
//     to a piece of C_a :  s -> s/a,  x -> A x   or  1-x -> A(1-x),   A = (1+s)/(a+s)   (decreasing in s)
//     to a piece of C_b :  s -> b s,  1-x -> B(1-x)  or  x -> B x,    B = (1+s)/(1+bs)  (increasing in s)
// and does not use the affine structure in (s,t) on which verify_words.py is based.
// Statement proved by a successful run: every cell of L is a union of finitely many closed boxes, each of which is mapped
// into L by a nonempty word of at most MAXLEN moves.
//   g++ -O2 -o verify_independent verify_independent.cpp ;  xz -dc certificate.txt.xz | ./verify_independent
// (negative control, must fail:  g++ -O2 -DAN=1 -DAD=4 -DBN=1 -DBD=3 ...  replaces the pair by (1/4,1/3))
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
#ifndef AN
#define AN 1413                  // a = AN/AD,  b = BN/BD
#define AD 5000
#define BN 751
#define BD 2000
#endif
typedef __int128 I;
static const int F = 52; static const I ONE = (I)1 << F;
static const int MAXLEN = 30, MAXSPLIT = 12;
static int NU, NX, BL; static vector<long> S; static vector<int> P; static vector<I> Sup, Sdn, Xup, Xdn;   // grid points rounded up / down
static I fl(I n, I d) { return n / d; }                       // n >= 0, d > 0
static I ce(I n, I d) { return (n + d - 1) / d; }
struct Box { I s1, s2, x1, x2; };
static long nboxes = 0, maxl = 0, maxd = 0;
static int cnt(int i, int j1, int j2) { return P[(size_t)i * (NX + 1) + j2] - P[(size_t)i * (NX + 1) + j1]; }
static int last_le(const vector<I>& G, I v) { int lo = -1, hi = (int)G.size(); while (hi - lo > 1) { int m = (lo + hi) / 2; if (G[m] <= v) lo = m; else hi = m; } return lo; }
static int first_ge(const vector<I>& G, I v) { int lo = -1, hi = (int)G.size(); while (hi - lo > 1) { int m = (lo + hi) / 2; if (G[m] >= v) hi = m; else lo = m; } return hi; }
static bool inside(const Box& z) {                             // is z contained in a rectangular block of cells of L ?
  int i1 = last_le(Sup, z.s1), i2 = first_ge(Sdn, z.s2), j1 = last_le(Xup, z.x1), j2 = first_ge(Xdn, z.x2);
  if (i1 < 0 || j1 < 0 || i2 > NU || j2 > NX || i1 >= i2 || j1 >= j2) return false;
  for (int i = i1; i < i2; i++) if (cnt(i, j1, j2) != j2 - j1) return false;
  return true; }
static bool search(const Box& z, int len, int target) {
  if (len == target) return inside(z);
  if (z.x1 < 0 || z.x2 > ONE || (z.x2 - z.x1) > Xup[NX] - Xdn[0]) return false;     // no descendant can be contained in L
  // A move on C_a and a move on C_b commute; so it is enough to try words for which s stays in the range [S_0,S_NU].
  if (z.s1 * BN > Sup[0] * BD) {
    I Bl = fl(ONE * BD * (ONE + z.s1), BD * ONE + BN * z.s1), Bh = ce(ONE * BD * (ONE + z.s2), BD * ONE + BN * z.s2);
    Box y; y.s1 = fl(z.s1 * BN, BD); y.s2 = ce(z.s2 * BN, BD);
    y.x1 = fl(z.x1 * Bl, ONE); y.x2 = ce(z.x2 * Bh, ONE); if (search(y, len + 1, target)) return true;
    y.x1 = ONE - ce((ONE - z.x1) * Bh, ONE); y.x2 = ONE - fl((ONE - z.x2) * Bl, ONE); if (search(y, len + 1, target)) return true; }
  if (z.s2 * AD < Sdn[NU] * AN) {
    I Al = fl(ONE * AD * (ONE + z.s2), AN * ONE + AD * z.s2), Ah = ce(ONE * AD * (ONE + z.s1), AN * ONE + AD * z.s1);
    Box y; y.s1 = fl(z.s1 * AD, AN); y.s2 = ce(z.s2 * AD, AN);
    y.x1 = ONE - ce((ONE - z.x1) * Ah, ONE); y.x2 = ONE - fl((ONE - z.x2) * Al, ONE); if (search(y, len + 1, target)) return true;
    y.x1 = fl(z.x1 * Al, ONE); y.x2 = ce(z.x2 * Ah, ONE); if (search(y, len + 1, target)) return true; }
  return false; }
static bool word(const Box& z) { for (int m = 1; m <= MAXLEN; m++) if (search(z, 0, m)) { nboxes++; if (m > maxl) maxl = m; return true; } return false; }
static bool cell(const Box& z, int d) {
  if (word(z)) { if (d > maxd) maxd = d; return true; }
  if (d >= MAXSPLIT) return false;
  I sm = (z.s1 + z.s2) / 2, xm = (z.x1 + z.x2) / 2;
  return cell({z.s1, sm, z.x1, xm}, d + 1) && cell({sm, z.s2, z.x1, xm}, d + 1) && cell({z.s1, sm, xm, z.x2}, d + 1) && cell({sm, z.s2, xm, z.x2}, d + 1); }
static long covered = 0;
static void block(int i1, int i2, int j1, int j2) {            // all cells of L in this block
  int c = 0; for (int i = i1; i < i2; i++) c += cnt(i, j1, j2);
  if (c == 0) return;
  Box z = {Sdn[i1], Sup[i2], Xdn[j1], Xup[j2]};
  if (i2 - i1 == 1) { if (!cell(z, 0)) { printf("FAILED: cell %d %d\n", i1, j1); exit(1); } covered++; return; }
  if (word(z)) { covered += c; return; }
  int im = (i1 + i2) / 2, jm = (j1 + j2) / 2; block(i1, im, j1, jm); block(i1, im, jm, j2); block(im, i2, j1, jm); block(im, i2, jm, j2); }
int main() {
  if (scanf("%d %d %d", &NU, &NX, &BL) != 3) return 2;
  S.resize(NU + 1); for (auto& v : S) if (scanf("%ld", &v) != 1) return 2;
  long nd; if (scanf("%ld", &nd) != 1) return 2;
  vector<unsigned char> L((size_t)NU * NX, 1); for (long k = 0; k < nd; k++) { int i, j; if (scanf("%d %d", &i, &j) != 2) return 2; L[(size_t)i * NX + j] = 0; }
  P.assign((size_t)NU * (NX + 1), 0); long live = 0; int minrow = NX;
  for (int i = 0; i < NU; i++) { for (int j = 0; j < NX; j++) P[(size_t)i * (NX + 1) + j + 1] = P[(size_t)i * (NX + 1) + j] + L[(size_t)i * NX + j]; live += cnt(i, 0, NX); if (cnt(i, 0, NX) < minrow) minrow = cnt(i, 0, NX); }
  for (int i = 0; i <= NU; i++) { Sdn.push_back(fl((I)S[i] * ONE, 1000000)); Sup.push_back(ce((I)S[i] * ONE, 1000000)); if (i && S[i] <= S[i - 1]) return 2; }
  for (int j = 0; j <= NX; j++) { I n = (I)34 * NX + (I)32 * j, d = (I)100 * NX; Xdn.push_back(fl(n * ONE, d)); Xup.push_back(ce(n * ONE, d)); }
  for (int i = 0; i < NU; i += BL) for (int j = 0; j < NX; j += BL) block(i, i + BL, j, j + BL);
  printf("Curated by Paata Ivanisvili\nOutput of verify_independent.cpp (integer interval arithmetic with outward rounding, own search of words)\n");
  printf("grid %d x %d, cells of L: %ld, covered: %ld; boxes: %ld, longest word: %ld, subdivision inside a cell: at most %ld times\n", NU, NX, live, covered, nboxes, maxl, maxd);
  int full1 = 1; for (int i = 0; i < NU; i++) if (S[i] <= 1000000 && 1000000 <= S[i + 1] && cnt(i, 0, NX) != NX) full1 = 0;
  printf("smallest number of cells of L in a row: %d; row(s) containing s = 1 complete: %s\n", minrow, full1 ? "yes" : "no");
  bool ok = covered == live && minrow > 0 && full1 && S[NU] * AN > S[0] * AD && S[NU] * BN > S[0] * BD;
  printf(ok ? "ALL CHECKS PASSED\n" : "FAILED\n"); return ok ? 0 : 1; }
