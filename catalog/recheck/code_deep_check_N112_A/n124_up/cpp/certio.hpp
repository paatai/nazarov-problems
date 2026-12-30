// Curated by Paata Ivanisvili
// Certificates: text form of the parameters of one cell, and its rigorous evaluation.
//   cell n u pass ra rb ha hb       dimensions n..u ; r=a/N in [ra,rb]/10^5 ; h=H_f/a in [ha,hb]/400 ; pass 1 or 2
//   go m  tag g o ...               for m slices: gamma_0=g/10 and the offset o (see R.3, R.4)
//   tail k slope max ker            tail of degree >=k (10 or 12) ; d_i=min(slope*i/50,max) ; ker 0: basic kernel, 1: N_0=126, 2: N_0=155 (see R.8)
//   row xi Y B X J P C              the row of the determinant estimate, integers/10^7 (see (9.5), (9.6))
// The first line of a file is a comment.
#pragma once
#include "cell.hpp"
struct Rec { int n, u, pass; double ra, rb, ha, hb; Choice ch; Row row; };

static void put_rec(FILE *f, const Rec &r) {
  fprintf(f, "cell %d %d %d %.17g %.17g %.17g %.17g\ngo %zu", r.n, r.u, r.pass, r.ra, r.rb, r.ha, r.hb, r.ch.go.size());
  for (auto &z : r.ch.go) fprintf(f, " %s %d %d", z.first.c_str(), z.second.g, z.second.o);
  const Tail &t = r.ch.kt == 10 ? r.ch.t10 : r.ch.t12;
  fprintf(f, "\ntail %d %d %d %d\nrow", r.ch.kt, t.sl, t.mx, t.ker);
  for (int i = 0; i < 7; i++) fprintf(f, " %.0f", r.row.num[i]);
  fprintf(f, "\n");
}

// reads one record; every number is checked to be in the range for which the statements of PROOFS.md are proved
static bool get_rec(FILE *f, Rec &r) {
  char w[64];
  auto need = [&](bool c) { if (!c) throw Fail("certificate format"); };
  if (ftell(f) == 0) skip_head(f);
  if (fscanf(f, "%60s", w) != 1) return false;
  need(std::string(w) == "cell");
  r = Rec();
  need(fscanf(f, "%d %d %d %lf %lf %lf %lf", &r.n, &r.u, &r.pass, &r.ra, &r.rb, &r.ha, &r.hb) == 7);
  need(r.pass == 1 || r.pass == 2);
  need(0 <= r.ra && r.ra < r.rb && r.rb <= 19000 && 0 <= r.ha && r.ha < r.hb && r.hb <= 400);
  size_t m;
  need(fscanf(f, "%60s %zu", w, &m) == 2 && std::string(w) == "go" && m < 100);
  for (size_t i = 0; i < m; i++) {
    GO g;
    need(fscanf(f, "%60s %d %d", w, &g.g, &g.o) == 3);
    need(30 <= g.g && g.g <= 80 && 0 <= g.o && g.o <= 60);
    r.ch.go[w] = g;
  }
  Tail t;
  need(fscanf(f, "%60s %d %d %d %d", w, &r.ch.kt, &t.sl, &t.mx, &t.ker) == 5 && std::string(w) == "tail");
  need((r.ch.kt == 10 || r.ch.kt == 12) && t.sl >= 0 && t.mx >= 0 && 0 <= t.ker && t.ker <= 2);
  r.ch.t10 = r.ch.t12 = t;
  need(fscanf(f, "%60s", w) == 1 && std::string(w) == "row");
  for (int j = 0; j < 7; j++) need(fscanf(f, "%lf", &r.row.num[j]) == 1);
  need(r.row.num[0] > 0 && r.row.num[0] < 1e7);
  return true;
}

// Rigorous upper bound of p/a (pass 1) resp. of Psi^+_r(p/a) (pass 2) on the cell, for every integer N in [n,u]; throws if a side condition fails.
// Range: the start values of R.1 are proved for N>=116, the input C<1.32 is available for N<=247.
static std::map<std::array<double, 7>, bool> rowok;
static double prove_rec(const Rec &r, Info *f) {
  if (!(116 <= r.n && r.n <= r.u && r.u <= 247)) throw Fail("range of dimensions");
  std::array<double, 7> k;
  for (int i = 0; i < 7; i++) k[i] = r.row.num[i];
  if (!rowok.count(k)) rowok[k] = verify_row(r.row.num);
  if (!rowok[k]) throw Fail("row not verified");
  Choice ch = r.ch;
  ch.row = 0;
  Q2 c1 = r.pass == 1 ? Q2{-132, 100} : Q2{1, 1};          // pass 1: C<1.32 ; pass 2: c<=1
  Info g;
  double s;
  std::vector<Row> save;
  save.swap(lib);
  lib.assign(1, r.row);
  try {
    s = run_cell<I>(r.n, r.u, {r.ra, 1e5}, {r.rb, 1e5}, {r.ha, 400}, {r.hb, 400}, c1, {2995, 1000}, {174, 100}, ch, false, &g);
  } catch (std::exception &) { lib.swap(save); throw; }
  lib.swap(save);
  if (f) *f = g;
  return r.pass == 1 ? g.yup : s;
}
