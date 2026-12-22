// Curated by Paata Ivanisvili
// Hostile audit A, N116: end-to-end test.  One function f with corrections on BOTH sides of the fixed point P=(0,1);
// the actual twist map F_f is iterated along both loops; then the body is assembled and its tangent chords are measured
// by geometry (root finding on the boundary curve).
// Environment DISC_N, DISC_P: disc of radius sec(pi p/N) (default N=4, p=1); then K is invariant under rotation by 4 pi/N and
// is compared with its rotation by w = 2 pi/N.
// usage: e1_body delta zetaX_plus zetaX_minus J_plus J_minus nchords
#include "dyn.hpp"
static Side Ap, Am;                       // Ap: type + (left of P), Am: type - (right of P)
static bool corrected = true;
static R f(R u) {                         // (9.1), period pi/2
  R w = u - M_PI_2q * floorq(u / M_PI_2q + 0.5Q);   // in [-pi/4, pi/4)
  if (!corrected) return -del * del * sinq(4 * w);
  if (w == 0) return 0;
  return w < 0 ? Ap.phi(-w) : -Am.phi(w); }
struct Q2 { R u, T; };                    // T = S-1
static Q2 F(Q2 p) { p.T += f(p.u); p.u -= kf(1, p.T); return p; }     // g(1+T) = k_+(T)
static Side stages(int s, R zX, int J) {
  Side A; A.s = s; R X = -logq(zX) / kap; int n0 = (int)ceilq(X + 3 - xibase());
  Track T; T.start(s, X - n0, 3, 60, 30); T.advance(A, n0); T.measure(s);
  printf("type %+d start sup|E'|=%s\n", s, S(T.supEp, 2).c_str());
  for (int j = 0; j < J; j++) { Bump b; b.make(s, T.X, 3, T.Ex); A.B.push_back(b); T.advance(A, 6); T.measure(s); printf("   stage %d zeta_b=%s sup|E'|=%s\n", j + 1, S(expq(-kap * (b.lo + b.hi) / 2), 2).c_str(), S(T.supEp, 2).c_str()); }
  fflush(stdout); return A; }

// one loop, parametrised by total time t: start label xi0 in [a,a+1), n steps.  s=-1: upper (u from pi/2 to 0), s=+1: lower (u from -pi/2 to 0)
static R ta[2]; static int nmax[2]; static R tend[2];
static Q2 loop(int s, R t) {              // point of the invariant curve at time t >= ta
  int i = s > 0 ? 0 : 1; if (t > tend[i]) {        // beyond the last stage: stable curve of the unperturbed map (gluing)
    R x = t - tend[i] + (R)0; (void)x; }
  int n = (int)floorq(t - ta[i]); R xi = t - n; Pt p = leave(s, xi);   // on the unperturbed unstable curve below the last bump
  Q2 q = s < 0 ? Q2{ p.y, -p.q } : Q2{ -p.y, p.q };
  for (int k = 0; k < n; k++) q = F(q);
  return q; }
static R yof(int s, Q2 q) { return s < 0 ? q.u : -q.u; }
// q-deviation from the stable curve at the end
static R T_of_u(int s, R y) {            // T = S-1 on the loop at first standard coordinate y in (0,pi/2)
  int i = s > 0 ? 0 : 1; R zs = expq(kap * ta[i]);
  if (M_PI_2q - y < ser(s).val(zs) * 0.999Q) { R z = ser(s).inv(M_PI_2q - y); R q = Kf(s, ser(s).val(lam * z) - ser(s).val(z)); return s < 0 ? -q : q; }
  if (y < 0.2Q && pos(s, y) > tend[i]) { R q = Wx(s, pos(s, y)); return s < 0 ? -q : q; }
  R t0 = -logq(tanq(y)) / kap; if (t0 < ta[i]) t0 = ta[i]; Q2 a = loop(s, t0); R e0 = -logq(tanq(yof(s, a))) / kap - (-logq(tanq(y)) / kap), t1 = t0 - e0; Q2 b;
  for (int k = 0; k < 40; k++) { b = loop(s, t1); R e1 = -logq(tanq(yof(s, b))) / kap - (-logq(tanq(y)) / kap); if (fabsq(e1) < 3e-31Q || e1 == e0) break; R t2 = t1 - e1 * (t1 - t0) / (e1 - e0); t0 = t1; e0 = e1; t1 = t2; }
  return b.T; }
// disc of radius sec(beta), beta = pi p/N : u = 2 cK * (scaled u), R = TK + sig * (scaled value), sig = cK sec^2(beta).
// For N=4, p=1 this is u = scaled u, R = 1 + (scaled value).  R has period 2 omega = 4 pi/N, f has period omega.
static R beta_ = M_PI_4q, sig = 1, omega = M_PI_2q;
static R Rf(R u) {                        // U on [0,omega], L(.-omega) on [omega,2 omega]
  R w = u / (2 * cK); w -= M_PIq * floorq(w / M_PIq);
  if (w == 0 || w == M_PI_2q) return TK;
  if (w < M_PI_2q) return TK + sig * T_of_u(-1, w);
  return TK + sig * T_of_u(+1, M_PIq - w); }     // L(u') = 1+w_+(pi/2-u'), u' = w-pi/2
static R chord(R v) {                     // geometry: boundary points of K on the line <x,e_v>=1
  // s>0 end: u=v ; s<0 end: root of <x(u),e_v>-1 near v-2 beta
  auto h = [&](R u) { R r = Rf(u); return cosq(u - v) - r * sinq(u - v) - 1; };          // Re[(1+ir)e^{i(u-v)}]-1
  R u0 = v - 2 * beta_, h0 = h(u0), u1 = u0 + 0.01Q, h1 = h(u1);
  for (int k = 0; k < 40; k++) { if (h1 == h0) break; R u2 = u1 - h1 * (u1 - u0) / (h1 - h0); u0 = u1; h0 = h1; u1 = u2; h1 = h(u1); if (fabsq(u1 - u0) < 1e-30Q) break; }
  R r = Rf(u1), sneg = sinq(u1 - v) + r * cosq(u1 - v);
  return Rf(v) - sneg; }

int main(int argc, char** argv) {
  if (getenv("DISC_N")) { int N = atoi(getenv("DISC_N")), p = getenv("DISC_P") ? atoi(getenv("DISC_P")) : 1; cK = (R)2 / N; beta_ = M_PIq * p / N; TK = tanq(beta_); sig = cK * (1 + TK * TK); omega = 2 * M_PIq / N; printf("disc of radius sec(%d pi/%d) = %s\n", p, N, S(1 / cosq(beta_), 5).c_str()); }
  init(strtoflt128(argv[1], nullptr)); stepw = 0.4Q; R zp = strtoflt128(argv[2], nullptr), zm = strtoflt128(argv[3], nullptr); int Jp = atoi(argv[4]), Jm = atoi(argv[5]), nc = atoi(argv[6]);
  printf("delta=%s kappa=%s\n", S(del, 3).c_str(), S(kap, 5).c_str());
  Ap = stages(+1, zp, Jp); Am = stages(-1, zm, Jm);
  // start of the upper loop (type -) : below all corrections of the left side (Ap), start of the lower loop: below those of Am
  ta[1] = -(Ap.hi() + 1.5Q); ta[0] = -(Am.hi() + 1.5Q); tend[0] = Ap.hi() + 0.6Q; tend[1] = Am.hi() + 0.6Q;
  for (int s : { -1, 1 }) {
    int i = s > 0 ? 0 : 1; R dl = 0, d0 = 0, d1 = 0, dmax = 0;
    for (int k = 0; k < 12; k++) {
      R fr = (k + 0.37Q) / 12; R t = ta[i] + fr;
      // while passing the corrections of the leaving side the curve is displaced ...
      for (int n = 0; n < (int)(xibase() - 2 - ta[i]); n++) { Q2 q = loop(s, t + n); R y = yof(s, q), v = M_PI_2q - y; R z = ser(s).inv(v); R q0 = Kf(s, ser(s).val(lam * z) - ser(s).val(z)); R d = fabsq((s < 0 ? -q.T : q.T) - q0) / fabsq(q0); if (d > dmax) dmax = d; }
      // ... and further out it is again the unperturbed leaving curve
      { int n = (int)floorq(xibase() - t); Q2 q = loop(s, t + n); R y = yof(s, q), z = ser(s).inv(M_PI_2q - y); R q0 = Kf(s, ser(s).val(lam * z) - ser(s).val(z)); R d = fabsq((s < 0 ? -q.T : q.T) - q0) / fabsq(q0); if (d > dl) dl = d; }
      // arrival: deviation r (times Y') from the stable curve before the first and after the last correction of the arriving side
      const Side& A = s > 0 ? Ap : Am; { Q2 q = loop(s, ceilq(A.lo() - 3 - t) + t); R x = pos(s, yof(s, q)), r = (s < 0 ? -q.T : q.T) - Wx(s, x); R d = fabsq(r * dYx(s, x)); if (d > d0) d0 = d; }
      { Q2 q = loop(s, ceilq(A.hi() + 0.7Q - t) + t); R x = pos(s, yof(s, q)), r = (s < 0 ? -q.T : q.T) - Wx(s, x); R d = fabsq(r * dYx(s, x)); if (d > d1) d1 = d; }
    }
    printf("%s loop: F_f iterated from zeta=%s near P.  largest relative displacement of the leaving curve inside the corrections %s, after them %s ; arrival: sup|r Y'| before the corrections %s, after them %s\n", s < 0 ? "upper" : "lower", S(expq(kap * ta[i]), 1).c_str(), S(dmax, 2).c_str(), S(dl, 1).c_str(), S(d0, 2).c_str(), S(d1, 2).c_str());
    fflush(stdout);
  }
  R worst = 0, gap = 0, varl = 0, l0 = 0;
  srand(7);
  for (int k = 0; k < nc; k++) {
    int N = (int)roundq(2 * M_PIq / omega); R v = omega * ((R)rand() / RAND_MAX) + (k % N) * omega;
    if (k % 3 == 1) { R z = expq(-kap * (Ap.lo() - 2 + (Ap.hi() - Ap.lo() + 3) * ((R)rand() / RAND_MAX))); v = (k % N) * omega - 2 * cK * z; }      // lines that see the corrections, left side
    if (k % 3 == 2) { R z = expq(-kap * (Am.lo() - 2 + (Am.hi() - Am.lo() + 3) * ((R)rand() / RAND_MAX))); v = (k % N) * omega + 2 * cK * z; }      // right side
    R l1 = chord(v), l2 = chord(v + omega), d = fabsq(l1 - l2), g = fabsq(Rf(v) - Rf(v - omega));
    if (k == 0) l0 = l1; if (fabsq(l1 - l0) > varl) varl = fabsq(l1 - l0);
    if (d > worst) worst = d; if (g > gap) gap = g;
    if (k < 6) printf("   v=%s  ell_K(v)=%s  ell_K(v+w)-ell_K(v)=%s  R(v)-R(v-w)=%s\n", S(v, 6).c_str(), S(l1, 12).c_str(), S(l2 - l1, 2).c_str(), S(Rf(v) - Rf(v - omega), 2).c_str());
    fflush(stdout);
  }
  printf("RESULT over %d tangent lines: sup|ell_K(v+w)-ell_K(v)| = %s ; sup|R(v)-R(v-w)| = %s  (w = 2 pi/N) ; variation of ell_K itself %s\n", nc, S(worst, 2).c_str(), S(gap, 3).c_str(), S(varl, 2).c_str());
}
