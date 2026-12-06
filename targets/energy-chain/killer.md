# Killer + computation report — target energy-chain (Nazarov W001-Q7)

Role: killer (try to show the answer is NO) and computation. Code: `targets/energy-chain/code_K/`.
Chain: $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $0\le u_j(0)\le1$, $0\le f\le1$.
Tags: [proved] (short proof given here, NOT audited), [numerical] (evidence only), [heuristic] (an argument, not a proof), [failed].

## 0. Verdict

**E1 (uniform bound) SURVIVES every attack.** No counterexample and no growth mechanism was found.

- Largest value found: $\sup_{j,t}u_j(t)=1.4461429$ (attained at $j=10$, $t=5.1185$) [numerical]. Data (sites 0..21, zero beyond):
  `1, 0, 1, 0,0,0,0,0,0,0,0,0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189`, forcing $f\equiv1$.
  The value $1.4461429$ for $f\equiv1$ comes from DOP853 at rtol $10^{-12}$ (`verify_clean.py`). With the CMA-optimized forcing ($f\approx1$,
  `res09_…_K24_s1.json`), the value $1.4461391$ was confirmed by RK4 (three step sizes), DOP853 and Radau (rtol $10^{-11}$), for $N=120$
  and $N=400$ and both right-end closures (`verify_best.py`). Clean binary version: data `10100000000010101010`, $f\equiv1$, gives
  $1.4447647$.
- Apparent sharp constant: $C^*\approx1.446$. Numerical lower bound $C^*\ge1.44614$ [numerical; two independent integrators agree to
  $10^{-8}$; not interval-certified]. Extensive search did not exceed $1.44615$.
- The maximum comes from a **one-time boundary-layer effect at early times** (§4). Away from the boundary the robust maximum is the per-site
  peak of the steady front, $M_{\rm front}=1.4006910$; optimized structure ahead of a fully developed front adds at most about $+0.0025$.
- Every amplification mechanism listed in the task saturates: there is no compounding (§5), sup does not grow with $T$ or $N$, pulses decay
  like $t^{-1/3}$, and closed-loop or resonant forcing never beats $f\equiv1$.
- I found no proof in either direction. §6 lists elementary facts (with short proofs) and §7 gives guidance for the constructors.

## 1. Numerical method and reliability

- `core.py`: numba fixed-step RK4. Forcing is piecewise constant, with steps aligned to the switching times. Sup is sampled at the end of
  each step. Step-end sampling underestimates peaks by at most about $2\cdot10^{-5}$ at $dt=0.01$, so final values use scipy DOP853 dense
  output plus local maximization (`exp16_profiles.py`, `verify_clean.py`, `verify_best.py`).
- **Truncation.** The array has length $N$ and the last site is closed by either bc0 ($u_N:=0$) or bc1 ($u_N:=u_{N-1}$).
  - Data with compact support: $N\ge L+3.2T+60$, so the front never reaches the end. bc0 and bc1 agree to all printed digits (exp02c,
    `verify_best.py`).
  - Data supported everywhere (periodic or random): sup is measured on $j<N-300$. Comparing $N=3000$ with $3600$ and bc0 with bc1 gives
    identical window sups to 8 digits up to $T=400$ (`trunc_check.py`). The closure changes the solution only on the last $\approx40$ sites
    (to $10^{-12}$), and this reach does not grow with $T$ (`trunc_reach.py`) [numerical].
  - **Warning (forbidden numerical route).** bc0 creates *spurious unbounded growth* when the data reach the end: energy piles up at the
    last site, which reaches $u_{N-1}=5.8, 11.4, 16.5$ at $T=50,200,400$ (roughly $t^{1/3}$). Any "blow-up" seen in a truncated chain
    closed with $u_{N+1}=0$ is an artifact.
- The machine was heavily oversubscribed (load average 30–65), so search budgets were moderate. The exhaustive binary searches are complete.

## 2. Basic structures

All items in this section are [numerical] unless tagged otherwise.

- **Steady front** ($f\equiv1$, zero data). It is a traveling wave $u_j(t)=\phi(j-2t)$.
  - Speed $2$: measured $1.99999998$. Exact traveling fronts must have speed $2a$ by energy balance: flux $2a^3$ over density $a^2$
    [heuristic/elementary].
  - Per-site peak $M_{\rm front}=\sup_tu_j(t)=1.4006909981$, identical for $j=120,\dots,180$.
  - $\max_ju_j(t)$ oscillates between $1.2816$ and $1.4007$ with period $1/2$.
  - Profile at the moment site $j$ peaks: $(u_{j-3},\dots,u_{j+3})=(0.9476,0.8891,1.0986,\mathbf{1.4007},0.8616,0.1225,0.0011)$, with
    $u_{j-1}^2=u_ju_{j+1}$ at that moment.
  - Development from the boundary: $M_j$ increases monotonically, $1.129,1.214,1.270,\dots$, toward $M_{\rm front}$ (gap about
    $e^{-0.2j}$).
- **Front into a constant state $b$** (data $u_j(0)=b$, $f\equiv1$). The sup decreases with $b$:

  | $b$ | 0 | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 0.9 |
  |---|---|---|---|---|---|---|---|---|
  | sup | 1.4007 | 1.347 | 1.299 | 1.219 | 1.156 | 1.067 | 1.019 | 1.004 |

  An empty region ahead is therefore the most favourable environment for a front.
- **Pulses decay; there is no snowplow.** A single site of value 1 on zero background has windowed max $0.51,0.38,0.29,0.23$ at
  $t=20,50,100,200$, i.e. decay like $t^{-1/3}$, which is the continuum triangular-wave rate. Blocks of width 5–20 and backgrounds
  $b\in\{0.1,0.3,0.5,0.7\}$ behave the same way (`exp04_pulse.py`).
- **Continuum picture** [heuristic]. For $w=u^2$, Taylor expansion gives $w_t+(2w^{3/2})_x=\tfrac13(u^3)_{xx}+O(\partial^3)$, a viscous
  Burgers-type law (characteristic speed $3u$).
  - The lattice is an upwind scheme with numerical flux $G(a,b)=2a^2b$ from site $j-1$ to $j$. Because $G$ increases in the downstream
    argument $b$, the scheme is non-monotone, which explains the overshoot.
  - There is a discrete entropy identity (§6), so the large-scale limit should be the entropy solution. That solution obeys the maximum
    principle $w\le1$. Any excess over 1 must therefore come from lattice-scale transients.

## 3. Attack log (all [numerical]; "sup" means $\sup_{j,t}u_j$)

| # | Mechanism / setting | Best sup | Outcome |
|---|---|---|---|
| 1 | Basic front, $f\equiv1$, zero data (exp01, exp16) | 1.4006910 | reference value |
| 2 | Periodic 0/1 data, every pattern with period $\le12$, $f\in\{0,1\}$ (exp02) | 1.44389 (`101000000000`, $f=1$); 1.3275 ($f=0$) | gain only at the first encounter near $j=0$; afterwards the pattern relaxes to a nonzero bulk and the front *weakens* (exp05) |
| 3 | Front mergers: two- and three-level staircases, geometric staircases $r^k$ (exp06) | 1.40118 | no amplification; merged front relaxes to the steady front |
| 4 | Compression ramps focusing into a shock (linear, cos, sqrt, $\sqrt{1-x}$; $L=2..128$) (exp15) | 1.40070 | shock formation adds nothing |
| 5 | Pulse sweeping a background ("snowplow") (exp04) | decays like $t^{-1/3}$ | [failed] |
| 6 | Periodic bang-bang $f$ (period $0.05$–$40$, duty $0.1$–$0.9$), $T=200$, zero data or all-ones data (exp12) | 1.40071 (zero data); 1.2968 (ones) | no resonance |
| 7 | Closed-loop bang-bang $f$ (5 feedback laws × 21 thresholds) and greedy look-ahead control (exp17) | 1.43702 = value for $f\equiv1$ with `101` | the best feedback / look-ahead control found is $f\equiv1$ |
| 8 | CMA-ES over $f$ alone (80 pieces), zero data, $T=50$ (exp03) | 1.40075 | forcing alone does not help |
| 9 | CMA-ES over data (40 sites), $f\equiv1$ / $f\equiv0$ (exp03) | 1.42338 / 1.40012 | rugged landscape; dominated by 10–11 |
| 10 | **Exhaustive binary data** on $[0,L)$, $f\equiv1$: $L=12,16,20$ ($2^{20}$ patterns, $T=30$–$40$) (exp07) | 1.43983 / 1.44389 / **1.444765** | saturates; every pattern above 1.43 starts with $u_0=1,u_1=0$; only 0.03% exceed 1.44 |
| 11 | Exhaustive binary data, $f\equiv0$: $L=12$, $L=18$ (exp07) | 1.37016 / 1.39250 | best is a plain block of ones; tends to $M_{\rm front}$ from below |
| 12 | Best 12-site prefix plus exhaustive next 16 bits (exp08) | 1.44478 | later structure only lifts the *same* peak (site 10) |
| 13 | Continuous CMA refinement of the best patterns, data plus $f$ (24–70 pieces) (exp09) | **1.44613** ($f\equiv1$: 1.4461429) | local optimum; optimal $f\approx1$ |
| 14 | Optimized window ahead of a developed front: $f\equiv1$ at offsets 6/20/40; $f\equiv0$ with a source block (exp13, exp18) | 1.40072 / 1.40181 / 1.40306; 1.40313 | a developed front gains at most about $+0.0025$ |
| 15 | Compounding test: record prefix fixed, maximize the *second* peak ($j\ge16$) over 24 more sites (exp14) | 1.40069 | **no compounding** (§5) |
| 16 | Random data: Bernoulli($p$), uniform, random blocks; $N=3000$, $T=400$; $f\equiv1$, $0$, telegraph (exp11) | 1.4023 | max at $t<50$; late-window sups $\le1.22$ and decreasing |

## 4. The record and its mechanism

At the record moment ($j=10$, $t=5.1185$): $(u_7,\dots,u_{14})=(0.965,0.916,1.119,\mathbf{1.4461},0.866,0.306,0.202,0.227)$.
Compare the steady front: $(\dots,1.099,\mathbf{1.4007},0.862,0.123,0.001)$. Two effects add up.

1. **Boundary-layer pre-boost** (about $+0.036$). Take data `101` with $f\equiv1$.
   - The boundary acts as a site $u_{-1}=\sqrt f\equiv1$ that does **not respond** when $u_0$ overshoots.
   - With $u_1(0)=0$ and $u_2(0)=1$, site 1 is held small by site 2, so $u_0$ rises to $1.339$.
   - The front launched from this state develops *above* the steady value: $M_j-M_{\rm front}=+0.024,+0.032,+0.0355,+0.0363$ at
     $j=8,\dots,11$, then decays back to 0 by $j\approx35$ (exp10).
   - An interior source cannot do this. A block of ones drains when its right neighbour overshoots ($u_{j-1}'=u_{j-2}^2-u_{j-1}u_j$), and
     the $f\equiv0$ searches (rows 11 and 14 of §3) never exceed $1.4031$.
2. **"Dam" ahead** (about $+0.009$). An alternating block `x 0 1 0 1 0 1 …` at sites 12–21 is still partly fresh when the front arrives
   ($u_{12}=0.306$ instead of $0.12$). It drains $u_{11}$ faster, so the outflow $u_{10}u_{11}$ from the peak site is delayed. This is the
   local mechanism that lets a site rise above its feed:
   - at a maximum, $u_j'=0$ forces $u_{j+1}=u_{j-1}^2/u_j$;
   - holding $u_{j+1}$ small requires $u_{j+2}\gtrsim u_j^2/u_{j+1}$.

## 5. Why the boosts do not compound (evidence)

- A lattice-scale structure of amplitude $a$ relaxes on time scale $1/a$, because periodic patterns relax to constants: $\sum u_j$ is a
  Lyapunov function on rings (§6).
- The front reaches site $j$ only at time $j/2$. Fresh structure ahead of a developed front must therefore be small, and small structure
  acts mostly as a nonzero background, which *lowers* the overshoot (table in §2).
- After a dam has boosted the front, the relaxed dam is a nonzero bulk, and the front drops well below $M_{\rm front}$ (to between 1.02
  and 1.37 over sites 11–45 in exp10). With the record prefix fixed, the best later peak found is $1.40069$ (exp14).
- Forcing cannot rebuild a `101` boundary layer later on. Switching $f$ off creates a rarefaction, with $u$ increasing in $j$ near the
  boundary. No forcing optimization (rows 6–8 and 13 of §3) beats $f\equiv1$ by more than $10^{-4}$.
- No growth with $T$ (to 400) or $N$ (to 3000), for any data class tried.

## 6. Elementary facts (short proofs; not audited)

- [proved] **Entropy identity.** For any $J$:
  $\frac{d}{dt}\sum_{j=0}^Ju_j=f+\tfrac12u_0^2-\tfrac12u_J^2-u_Ju_{J+1}+\tfrac12\sum_{j=0}^{J-1}(u_j-u_{j+1})^2$.
  *Proof:* summing the equations gives $f+\sum_{j=0}^{J-1}u_j^2-\sum_{j=0}^Ju_ju_{j+1}$. Then use
  $\sum_{j<J}(u_j^2-u_ju_{j+1})=\tfrac12\sum_{j<J}(u_j-u_{j+1})^2+\tfrac12(u_0^2-u_J^2)$.
  On a periodic ring, $\frac{d}{dt}\sum u_j=\tfrac12\sum(u_j-u_{j+1})^2\ge0$ while $\sum u_j^2$ is conserved, so by Cauchy–Schwarz the
  dynamics relaxes to constants.
- [proved] **Energy identity.** $\frac{d}{dt}\sum_{j\le J}u_j^2=2fu_0-2u_J^2u_{J+1}$ (telescoping).
- [proved] **Bounded steady states are constants.** With $f\equiv c>0$, a steady state is positive and satisfies
  $\ell_{j+1}=2\ell_{j-1}-\ell_j$ for $\ell_j=\log u_j$, so $\ell_j=\alpha+\beta(-2)^j$; boundedness forces $\beta=0$ and hence
  $u\equiv\sqrt c$. The unstable branch $(-2)^j$ is exactly the "big–small–big" pattern of §4.
- [proved] **Linearization at $u\equiv a>0$.** $v_j'=2av_{j-1}-av_j-av_{j+1}$, with symbol $\lambda(k)=a(\cos k-1)-3ia\sin k$, so
  $\operatorname{Re}\lambda\le0$ (strongest damping at $k=\pi$) and the group velocity is $3a\cos k$.
- [proved] **Short-time bound.** For an $\ell^\infty$ solution, $u_j(t)\le u_j(0)+\int_0^tu_{j-1}^2$ for $j\ge1$ and
  $u_0(t)\le u_0(0)+\int_0^tf$. With $\tilde M(t):=\max(1,\sup_ju_j(t))$ and $f\le1\le\tilde M^2$, this gives
  $\tilde M(t)\le1+\int_0^t\tilde M^2$, hence $\sup_ju_j(t)\le1/(1-t)$ for $t<1$. This yields local existence time $\ge1$, nothing
  global.

## 7. Guidance for the constructors

- An invariant region must contain the record state, so **any proof must allow values at least $1.4461$**. The target constant 100 is
  very generous: a proof with a constant around 2–10 is consistent with all the numerics.
- The worst case uses a **non-responsive source** (the forced boundary) together with **4-site structure** $(j-1,j,j+1,j+2)$. In the
  interior (or with $f\equiv0$) the apparent sharp constant is about $1.4007$–$1.4031$. A proof could treat the interior first (sources
  that drain) and handle the boundary layer separately.
- [heuristic] **Two-site regions appear to fail.** Regions of the form $\{u_j\le M\}\cap\{u_j\le\phi(u_{j+1})\}$, with $\phi$
  increasing and $\phi(M)=M$, cannot be invariant at leading order near the corner $(M,M)$, assuming $p$ below is regularly varying.
  - At the face $x=\phi(y)$ the worst case is $u_{j-1}=\phi(x)$, $u_{j+2}=M$.
  - Writing $\phi(M-s)=M-p(s)$, invariance near the corner needs $-2p(p(s))+p(s)+s\le p'(s)(s-2p(s))$.
  - This fails for $p=cs$ (it reduces to $1\le0$) and for every power law $p=cs^\alpha$.
  - So coupling at least three consecutive sites, or using time-integrated quantities, seems necessary.
- Useful quantitative inputs:
  - the steady front profile and $M_{\rm front}$ (§2);
  - overshoot as a function of the state ahead (§2 table);
  - at any time where $u_j$ attains a local-in-time maximum, $u_{j+1}=u_{j-1}^2/u_j$;
  - the identities of §6.

## 8. What the numerics do and do not show

- They show robust saturation at $\approx1.446$ across all mechanism classes in the task:
  - bang-bang, resonant and closed-loop forcing;
  - front collisions and mergers;
  - structured infinite-energy data (periodic, alternating, blocks, random);
  - backward influence and the $j=0$ boundary;
  - exhaustive binary searches up to $2^{20}$ patterns and continuous local optimization.
- They do **not** exclude finely tuned configurations outside the explored windows ($L\le40$ sites for optimization, $T\le400$,
  $N\le3600$). The compounding test and the dissipative structure (§5, §6) argue against such configurations, but none of this is a proof.

## 9. Reproduction (`code_K/`)

| Files | Purpose |
|---|---|
| `core.py` | integrators |
| `exp01_front.py` … `exp18_interior.py` | experiments (the file used is cited in each row of §3) |
| `verify_best.py res09_1010000000001010101010_K24_s1.json 15` | scipy check of the record |
| `verify_clean.py` | values with $f\equiv1$ |
| `trunc_check.py`, `trunc_reach.py` | truncation tests |

Saved results: `res07_L20_f1.0.npy` (all $2^{20}$ sups), `res07_L18_f0.0.npy`, `res09_*.json`, `log07_*.txt`.
