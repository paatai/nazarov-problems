// Curated by Paata Ivanisvili
// Search program: finds the certificate of one group n..u of dimensions.  It proves nothing by itself that verify.cpp does not prove again.
// usage: ./cover n u ../cert/cmp.txt ../cert/rows.txt outfile
// pass 1: uses C=bc<1.32 and shows p/a<1 (so log c<=(p-a)/N<0, c<1) ; pass 2: uses c<=1 and shows Psi^+_r(p/a)<1.
// Parameters are selected in double precision; every cell is then evaluated with the interval functions before it is written.
// The file rows.txt is a library of rows of the determinant estimate; new rows are found by linear programming and appended to it.
#include "certio.hpp"
#include <ctime>
struct Cell { double ra, rb, ha, hb, val; };                       // r in 1e-5, h in 1/400
static int n, u, pass_;
static Q2 c1;
static long evals = 0;

// value of a cell in double precision with the best parameters found
static double score(const Cell &c, Choice *out = nullptr) {
  evals++;
  Choice ch;
  Info f{};
  try {
    double s = run_cell<double>(n, u, {c.ra, 1e5}, {c.rb, 1e5}, {c.ha, 400}, {c.hb, 400}, c1, {2995, 1000}, {174, 100}, ch, true, &f);
    if (out) *out = ch;
    return pass_ == 1 ? f.y : s;
  } catch (Fail &) { return 1e9; }
}

// covers [ra,rb]x[0,400] from above by cells with value < lim
static bool strip(double ra, double rb, double lim, std::vector<Cell> &out) {
  double top = 400;
  std::vector<Cell> loc;
  while (top > 0) {
    Cell c{ra, rb, 0, top, 0};
    c.val = score(c);
    if (c.val < lim) { loc.push_back(c); break; }
    Cell t{ra, rb, top - 1, top, 0};
    t.val = score(t);
    if (!(t.val < lim)) return false;
    double bad = 0, good = top - 1, gv = t.val, step = 4;
    while (good - bad > 1) {
      double m = good - step > bad ? good - step : std::floor((good + bad) / 2);
      if (m <= bad) m = bad + 1;
      if (m >= good) break;
      Cell q{ra, rb, m, top, 0};
      q.val = score(q);
      if (q.val < lim) { good = m; gv = q.val; step *= 2; }
      else { bad = m; step = 1e9; }
    }
    loc.push_back({ra, rb, good, top, gv});
    top = good;
    if (loc.size() > 40) return false;
  }
  out.insert(out.end(), loc.begin(), loc.end());
  return true;
}

int main(int argc, char **argv) {
  if (argc < 6) { printf("usage: ./cover n u ../cert/cmp.txt ../cert/rows.txt outfile\n"); return 2; }
  fesetround(FE_UPWARD);
  self_test();
  CUSTOM = 1;
  n = atoi(argv[1]); u = atoi(argv[2]);
  load_cmp(argv[3]);
  load_rows(argv[4]);
  size_t nlib0 = lib.size(), ncell = 0;
  FILE *fo = fopen(argv[5], "w");
  fprintf(fo, "Curated by Paata Ivanisvili\n");
  bool all = true;
  clock_t t0 = clock();
  for (pass_ = 1; pass_ <= 2 && all; pass_++) {
    c1 = pass_ == 1 ? Q2{-132, 100} : Q2{1, 1};
    double lim = pass_ == 1 ? .995 : .9994;
    CUST_LO = pass_ == 1 ? 1.35 : .9988;
    CUST_HI = pass_ == 1 ? 1.6 : 1.07;
    std::vector<double> gr = pass_ == 1 ? std::vector<double>{0, 100, 300, 1000, 2000, 4000, 7000, 10000, 13000, 16000, 19000}
                                        : std::vector<double>{0, 30, 100, 200, 350, 600, 1000, 1500, 2200, 3200, 4500, 6000, 8000, 10000, 12500, 15500, 19000};
    std::vector<std::pair<double, double>> todo, failr;
    for (size_t i = gr.size() - 1; i > 0; i--) todo.push_back({gr[i - 1], gr[i]});
    std::vector<Cell> cells;
    while (!todo.empty()) {
      auto z = todo.back();
      todo.pop_back();
      if (strip(z.first, z.second, lim, cells)) continue;
      double m = std::floor((z.first + z.second) / 2);
      if (z.second - z.first <= std::max(2., z.second / 90) || m <= z.first) { failr.push_back(z); if (failr.size() > 3) break; continue; }
      todo.push_back({m, z.second});
      todo.push_back({z.first, m});
    }
    for (auto &z : failr) { all = false; printf("  n=%d-%d pass %d: no cells found for r in [%.5f,%.5f]\n", n, u, pass_, z.first / 1e5, z.second / 1e5); }
    double worst = 0;
    if (failr.empty()) for (auto &c : cells) {
      Choice ch;
      double s = score(c, &ch);
      Rec rec{n, u, pass_, c.ra, c.rb, c.ha, c.hb, ch, lib[ch.row]};
      try { s = prove_rec(rec, nullptr); } catch (std::exception &e) { printf("  %s\n", e.what()); s = 1e9; }
      if (!(s < 1)) { all = false; printf("  cell not verified: r[%g,%g] h[%g,%g] %g (float %g)\n", c.ra, c.rb, c.ha, c.hb, s, c.val); continue; }
      worst = std::max(worst, s);
      put_rec(fo, rec);
    }
    if (all) printf("n=%d-%d pass %d: %zu cells, max %.9f\n", n, u, pass_, cells.size(), worst);
    ncell += cells.size();
    fflush(stdout);
  }
  fclose(fo);
  if (lib.size() > nlib0) {
    FILE *fr = fopen(argv[4], "w");
    fprintf(fr, "Curated by Paata Ivanisvili\n");
    for (auto &r : lib) for (int i = 0; i < 7; i++) fprintf(fr, "%.0f%c", r.num[i], i == 6 ? '\n' : ' ');
    fclose(fr);
  }
  printf("RESULT n=%d-%d %s cells %zu evaluations %ld cpu %.1f s\n", n, u, all ? "CLOSED" : "OPEN", ncell, evals, double(clock() - t0) / CLOCKS_PER_SEC);
  return all ? 0 : 1;
}
