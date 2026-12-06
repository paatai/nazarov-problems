# Blind reconstruction 3 (level 1) — Lemma 4.7: P{Dep(a_0) > K} >= e^{-2K}/600 for K >= 9

Reconstructor: blind reconstructor, level 1. Sources read: `targets/ROLES.md`, `NOTE.md` §§1–3 only, and the companion paper
`paper/gef-basins/main.tex` (§2 preliminaries, §6 Palm expectations, Lemma `mtp`, Proposition `palm`). Not opened: the
gradient-curve-tail paper, constructor files, other audits/reconstructions, `AUDIT.md`, code. Scratch in `/tmp/br3`.

Status: IN PROGRESS (skeleton written first; sections are filled in as they are checked).

## 0. Statement reconstructed

- f GEF, U = log|f| - |z|^2/2, grad U = conj(f'/f) - z.
- C(a,rho): for all z in closed D(a,rho) minus {a}: f(z) != 0 and <grad U(z), z-a> >= |grad U(z)||z-a|/2 > 0.
- rho(a) = largest 2^{-j} <= 1/2 (j >= 1) with C(a,2^{-j}); Dep(a) = -min_{|z-a| = rho(a)} U(z).
- a_0 = sink of the basin containing 0. Claim: for every K >= 9, P{Dep(a_0) > K} >= e^{-2K}/600.

## 1. Plan
1. Palm identity: E Phi(T_{a_0} f) = E[|xi_1|^2 Phi(g)], g = sum_{k>=1} xi_k z^k/sqrt(k!).
2. Deterministic lemma on E = {0 < |xi_1| = s <= 1/250, |xi_2| >= 1, T <= 10}: rho(0) < c_1 s and Dep_g(0) >= 2 log(1/s) - c.
3. Integrate: E[s^2; s <= eps] ~ eps^4/2, eps = e^{-(K+c)/2}  ==> exponent e^{-2K} (NOT e^{-4K}: the depth is 2 log(1/s)).
4. Independent upper bound (consistency with the companion bound 14620 e^{-2K}).
5. Monte Carlo of Dep_g(0) under the size-biased law.

(details below)
