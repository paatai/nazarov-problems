# Paper audit 1 — chemotaxis-bound (N178), version 2

**Verdict: PASS WITH FIXES.**

Object: `paper/chemotaxis-bound/main.tex`, md5 `4ce1ea32dbc62d7b2949cef80911dda9` (source commit e49f59f6), and the
working-tree `main.pdf`, md5 `9fffb679da8b29afda2fb072f40a53af` (24 pp.). This audit was written independently: no other
auditor's report was read. Scratch files are in `paper/chemotaxis-bound/code_audit1_v2/`. `main.tex` was not edited, and no git
writes were made.

The mathematics of version 2 is correct. I checked every new statement and proof of §§1.5–1.8, 7 and 10.2 line by line,
including all items flagged in STATUS.md as new in the paper, and recomputed every constant (71 checks). No proof has a gap.

Six required fixes, all local, none of which changes a theorem:
- **R1.** The abstract omits the hypothesis γ ≥ 100 of Theorem G.
- **R2.** Remark 7.4(b) states a small-u asymptotic without proof. The replacement text supplies a short proof of the lower
  bound that the remark needs.
- **R3.** §1.8 says the audit "re-derived every step and constant", but some proof details in the paper were never seen by
  either check.
- **R4.** One digit is mis-rounded: 18.976 should be 18.975.
- **R5.** "0.1995 … below 0.19947" contradicts itself at face value; the unrounded value is 0.19946.
- **R6.** The claimed limiting bound after Proposition 10.3 is off by a factor 2 for the choice of h made in the proof.

All 12 bibliography entries are correct, including [BCK], [FOT], [IM] and [Ku], and every cited location exists and says what
is claimed. The novelty claim survives a fresh search. All 13 v2 script outputs were reproduced byte for byte. The build is
clean, and the front matter is exactly as required.

I applied fixes R1–R6 to a scratch copy (`code_audit1_v2/apply_fixes_test.py`, producing `code_audit1_v2/build_fixed/`). Every old
text occurs exactly once in `main.tex`. The patched copy builds in three passes with no warnings and no overfull or underfull
boxes, and it is still 24 pp.

---

## 1. Required fixes

Each old text below occurs exactly once in `main.tex`.

### R1. Abstract: the hypothesis γ ≥ 100 of Theorem G is missing
Theorem G (and Theorem P of the constructor and of AUDIT.md) is proved only for γ ≥ 100; the abstract states the bound with no
condition on γ.

Old:
```latex
$\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $t\ge1$ and $|x|\le1/\sqrt2$
```
New:
```latex
$\rho(x,t)\le(320+34\gamma^{1/4})\|\rho_0\|_1$ for $\gamma\ge100$, $t\ge1$ and $|x|\le1/\sqrt2$
```

### R2. Remark 7.4(b): the small-u asymptotic is stated without proof
The conclusion "the factor u^{-1/2} cannot be removed" needs only a lower bound of order u^{-1/2}. The replacement proves one in
three lines and labels the sharp asymptotic as not proved and not used.

Old:
```latex
As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients, so the factor $u^{-1/2}$ cannot be removed.
```
New:
```latex
As $u\to0$, $e^{H(0)}q_u(r_1,r_1)\ge u^{-1/2}/4$ for all small $u$, so the factor $u^{-1/2}$ cannot be removed. Indeed, let $J:=(r_1-\sqrt u,r_1+\sqrt u)$. By the Chapman--Kolmogorov equations, the symmetry of $q_{u/2}$ and the Cauchy--Schwarz inequality, $q_u(r_1,r_1)=\int q_{u/2}(r_1,y)^2\,m(dy)\ge\P_{r_1}(R_{u/2}\in J)^2/m(J)$. Here $m(J)\le e^{H(0)}\int_Jr\,dr=\sqrt{2u}\,e^{H(0)}$, since $H\le H(0)$; and $\P_{r_1}(R_{u/2}\in J)\to\P(|N|<1)>0.68$ for a standard Gaussian $N$, since $dR=b(R)\,dt+\sqrt2\,d\beta$ for a Brownian motion $\beta$, with $b$ bounded near $r_1$. As $0.68^2/\sqrt2>1/4$, the claim follows. (The sharp asymptotic $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, standard for diffusions with continuous coefficients, is not proved here and is not used.)
```
Checks on the new text:
- ∫_J r dr = 2r₁√u = √(2u).
- H is nonincreasing, so H ≤ H(0) on J.
- b = H′ + 1/r is continuous near r₁.
- P(|N| < 1) = 0.68269, and 0.68²/√2 = 0.3270 > 1/4.
- The sharp constant (r₁√(4π))^{-1} = 0.3989 agrees with the 0.40 of Remark 7.4(d).

Acceptable alternative if a proof is not wanted: replace the old text by
```latex
As $u\to0$ one expects $e^{H(0)}q_u(r_1,r_1)\sim(r_1\sqrt{4\pi u})^{-1}$, as for any diffusion with continuous coefficients, so that the factor $u^{-1/2}$ cannot be removed [heuristic; not proved here and not used].
```

### R3. §1.8: the verification statement covers proof details that neither check saw
STATUS.md (flagged item 2 and the item table) lists proof details written for the paper that neither check saw in this form.
The sentence "The audit re-derived every step and constant" reads as covering them. This audit checked all of them and found
them correct (§3 below), but the paper should not credit them to the second-pass audit. Two edits are needed, so that the
following sentence ("Its minor corrections …") keeps its subject.

R3a. Old:
```latex
The audit re-derived every step and constant and reran independent numerics; it found no fatal or serious error.
```
New:
```latex
The audit re-derived every step and constant of the proofs it was given and reran independent numerics; it found no fatal or serious error.
```
R3b. Old:
```latex
and a precise statement of what Conjecture~\ref{conj:F} still needs.
```
New:
```latex
and a precise statement of what Conjecture~\ref{conj:F} still needs. Some proof details were written for this paper, and neither check saw them in this form: the measure form of Lemma~\ref{lem:H}(b), the a.e.\ form of~\eqref{eq:firstpassage} and its use in the proofs of Theorems~\ref{thm:G} and~\ref{thm:layer}, the constant $10.3$ in Corollary~\ref{cor:delay}, the formula for $C_F$ in Proposition~\ref{prop:Freduction}, and the scaling for $a>1$ in Remark~\ref{rem:conditional}.
```
If both paper audits confirm these details, the coordinator may append "They were checked by the two paper audits."

### R4. Proof of Lemma 7.8: wrong last digit
δ₀γ^{3/2} = 16·(μ/(μ−1))·(μ/(μ−2))^{1/2}. At γ = 100 (μ = 12.5) this is 18.975469, which rounds to 18.975, not 18.976. The
constructor's "18.97" was a truncation; STATUS.md flagged item 1 also has 18.976. The bound 19 is unaffected.

Old:
```latex
from $18.976$ at $\gamma=100$ to the limit $16$
```
New:
```latex
from $18.975$ at $\gamma=100$ to the limit $16$
```

### R5. After Proposition 10.3: "0.1995 … below 0.19947" contradicts itself
The stored output (`code/radial_kernel/besq_density_sup_out.txt`, column "sup over x>2(mu+1)") gives 0.19014, 0.19799,
0.19846 and 0.19946. At four decimals the last value prints as 0.1995, which is above the printed 0.19947.

Old:
```latex
is $0.1901$, $0.1980$, $0.1985$ and $0.1995$, below $(2\sqrt{2\pi})^{-1}=0.19947$
```
New:
```latex
is $0.19014$, $0.19799$, $0.19846$ and $0.19946$, below $(2\sqrt{2\pi})^{-1}=0.199471$
```
(`code/README.txt`, Section 10.2 map: change "0.1901, 0.1980, 0.1985, 0.1995" to "0.19014, 0.19799, 0.19846, 0.19946".)

### R6. After Proposition 10.3: "the bound in the proof" in the limit μs → ∞ is off by a factor 2
With the choices made in the proof (h = 1/μ, and s − h ≥ s/2), the case s ≥ 2/μ gives
2C₂(2√μ + π^{-1/2}) = (√2·C₂ + o(1))γ^{1/2}, not (C₂/√2 + o(1))γ^{1/2}. Even without the factor 2 from s − h ≥ s/2, the choice h = 1/μ
leaves the additive term C₂π^{-1/2}, which is o(γ^{1/2}) only if γ → ∞.

The claimed limit does hold for the same argument with h = o(s) and μh → ∞; for example h = (s/μ)^{1/2} exists when μs → ∞. Then
p_{s−h} ≤ (1 + o(1))C₂μ^{-1/2}/s and Φ′(h) ≤ 2μ(1 + o(1)), so s·f(s) ≤ (1 + o(1))·2C₂√μ = (C₂/√2 + o(1))γ^{1/2}.

Old:
```latex
As $\mu s\to\infty$ the bound in the proof is $(C_2/\sqrt2+o(1))\gamma^{1/2}=(0.14105+o(1))\gamma^{1/2}$, the Gaussian value above, so the reduction loses nothing in this limit.
```
New:
```latex
As $\mu s\to\infty$, the argument of the proof with $h=o(s)$ and $\mu h\to\infty$ in place of $h=1/\mu$ gives $(C_2/\sqrt2+o(1))\gamma^{1/2}=(0.14105+o(1))\gamma^{1/2}$, the Gaussian value above, so the reduction loses nothing in this limit.
```

---

## 2. Optional suggestions

- **O1 (abstract, precision).** Make "bounded uniformly in γ" quantitative.
  - Old: `is bounded uniformly in $\gamma$, by a one-ball resistance estimate`
  - New: `is at most $16+4\sqrt2\,u^{-1/2}$ at time $u$, after normalization by $e^{H(0)}$, uniformly in $\gamma$, by a one-ball resistance estimate`
- **O2 (pinpoints, verified against the sources).**
  - Old: `(compare~\cite{Ku,BCK})`
  - New: `(compare~\cite[Proposition~4.1]{Ku} and~\cite[Section~3.1]{BCK})`
  - [Ku], Proposition 4.1 (§4.1, pp. 806–807) is the on-diagonal bound (DUE(h)). Its proof sets ψ(t) = ‖p_t(x,·)‖² = p_{2t}(x,x)
    and uses the resistance estimate. It assumes (UVD), but uses it only through the volume of one ball.
  - [BCK] §3.1, "On-diagonal upper heat kernel estimate", has Theorem 3.1 and Proposition 3.2. The text before Proposition 3.2
    says: "in the following statement, we do not assume (VD)".
- **O3 ([RY, Ch. XI] for negative dimension).** [RY, Ch. XI] treats nonnegative dimensions. The displayed killed density
  (x/y)^{μ/2}…I_μ for dimension 2 − 2μ < 0 follows from the density in dimension 2 + 2μ and the h-transform with h(y) = y^μ. I
  checked this; the mass check in `besq_density_sup_out.txt` confirms ∫p₁ dy = P(G_μ < x/2) numerically.
  - Old: `By~\cite[Ch.~XI]{RY},`
  - New: `By~\cite[Ch.~XI]{RY}, applied in dimension $2+2\mu$, and the $h$-transform with $h(y)=y^{\mu}$ (compare~\cite{GJY}),`
- **O4 (§1.6, precision).** Lemma 7.8 is a window bound for τ₁ (the arrival at the unit circle), not for τ.
  - Old: `The law of $\tau$ has density $O(\gamma^{1/2})$ on time scales longer than $\gamma^{-3/2}$ and density $O(\gamma)$ on all time scales (Lemmas~\ref{lem:H} and~\ref{lem:W})`
  - New: `The arrival time at the unit circle has density $O(\gamma^{1/2})$ on time scales longer than $\gamma^{-3/2}$ (Lemma~\ref{lem:W}), and the passage from there to the rim has density $O(\gamma)$ on all time scales (Lemma~\ref{lem:H})`
- **O5 (related work).** Consider citing J. An, A. Kiselev and Y. Yao, *Reaction enhancement by flux-limited chemotaxis*,
  J. Math. Biol. **92** (2026), no. 4, Paper No. 57 (arXiv:2508.13704; DOI 10.1007/s00285-026-02383-5). Its abstract motivates
  flux limitation by "possible over concentration" in the KNRY model and by KNRY's restriction to radial data. It does not
  treat Remark 6.3, so the novelty claim stands. A possible sentence after `or on the delay in Theorem~6.2.` (unique in `main.tex`): `The closest
  related work~\cite{AKY} replaces the chemotactic term of~\cite{KNRY} by a flux-limited one, partly to avoid
  over-concentration.` with `\bibitem[AKY]{AKY} J.~An, A.~Kiselev, and Y.~Yao, \emph{Reaction enhancement by flux-limited
  chemotaxis}, J. Math. Biol. \textbf{92} (2026), no.~4, Paper No.~57.`
- **O6 ((D2) location).** [FOT] is cited without a location. For the identification of the Dirichlet form of the minimal
  diffusion when both ends are non-approachable, one could add M. Fukushima, *On general boundary conditions for
  one-dimensional diffusions with symmetry*, J. Math. Soc. Japan **66** (2014), no. 1, 289–316 (DOI 10.2969/jmsj/06610289).
  I checked the metadata only. The paper already notes that (D2) can be avoided by killed Sturm–Liouville problems.
- **O7 (Green function in Lemma 10.4).** [IM, §4.11] constructs the α-Green function B^{-1}g₁(a)g₂(b) for α > 0. The 0-order
  kernel s(x∧y) − s(a′) used here is its monotone limit as α ↓ 0. Writing "[IM, §4.11] (let α ↓ 0)" would make this explicit.
- **O8 (bookkeeping, outside `main.tex`).**
  - STATUS.md flagged item 1: 18.976 → 18.975.
  - STATUS.md item 3: the entries are now checked against the sources (§5 below).
  - STATUS.md item 6: a fresh novelty search was run by this audit (§6 below).
  - README: the change listed under R5.
- **O9 (DOIs, optional).** Every entry has a DOI that could be added: [BCK] 10.1002/cpa.20091; [Ku] 10.2977/prims/1145475493;
  [FOT] 10.1515/9783110218091; [IM] 10.1007/978-3-642-62025-6 (the 1996 Classics reprint of the 1965/1974 Grundlehren 125);
  [GJY] 10.3150/bj/1068128980; [KNRY] 10.4171/jems/1247.

---

## 3. Scope and proofs (line by line)

### New statements against the verified scope (AUDIT.md, second-pass verdict)
| Statement in v2 | Verified scope | Result |
|---|---|---|
| Thm F: e^{H(0)}q_u(x,x) ≤ 8/x² + 4/(x√u), all γ > 0, 0 < x ≤ r₁; at r₁, 16 + 4√2u^{-1/2} | Theorem K: both checks | match |
| Thm G: γ ≥ 100, t ≥ 1, radial probability densities: ≤ 320 + 34γ^{1/4} on \|x\| ≤ r₁, and ≤ 320 + 2.6γ^{1/2} without Lemma 7.8 | Theorem P: both checks | match |
| Cor H: γ ≥ 4·10²⁰, 1 ≤ T ≤ 10⁻⁴γ^{1/2}: sup over the open plateau ≥ 2·10⁻³γ^{1/4}T^{-1/2} | Corollary LB: both checks (statement), hostile only (proof) | match |
| Two-sided display; "exact order γ^{1/4}" | consequence of G and H | match |
| Theorems 7.5, 7.13; Lemmas 7.6–7.8, 7.11; Propositions 7.9, 7.12, 10.3; Corollary 7.15; Lemma 10.4 | hostile only | all marked (†) |
| Remarks 7.4(e), 7.10(d), 7.14 (blind constants: R1 variant; max{320, 5.1 + 7.0γ^{1/4}}, 5.2γ^{1/4}; γ ≥ 10⁸ with 4.9·10⁻³) | blind only | match `blind_reconstruction_B.md`; labelled as not checked by the audit |
| Abstract: 320 + 34γ^{1/4} with no condition on γ | Theorem P needs γ ≥ 100 | **R1** |
| §1.8: "re-derived every step and constant" | some proof details are new in the paper | **R3** |
| Conjectures 10.1, 10.2, 10.5, Remark 10.6, Problems | labelled as conjectures, sketch or problems | fine |

### Proofs not seen in this form by either check (STATUS.md item 2): all correct
- **Lemma 7.6(b), measure form.**
  - Step 4: sup_x Ψ_x(t) ≤ γψ_γ(γt), from (m(r₁)/m(x))^{1/2} ≤ e^{γd²/4} and max_d de^{−cd²} = (2ec)^{−1/2}. ψ_γ(½) = 0.89143 ≤ 0.8915
    at γ = 35, and ψ_γ is continuous.
  - Markov property at t − t₀: on {τ ∈ A} we have τ > t − t₀ and R_{t−t₀} > r₁. Then (a) applies on [t₀, t₀ + h], and partitioning
    into windows of length h gives (b).
  - Step 1: V ≥ b′/2 ≥ −(γ/2 + 1), since b′ ≥ −2 − γ on (r₁, 1) and b′ ≥ 0 on (1, ∞).
  - Step 2: b̄ is bounded and Lipschitz, because b is continuous at 1 (H′(1±) = −γ/4). Itô's formula for C¹ functions with
    Lipschitz derivative applies, and Λ_τ = (m(r₁)/m(x))^{1/2}e^{−∫V}.
  - Step 5: H(0) = (γ/8)(1 − log 2) and H(1) = 0. The values 0.01918, 0.04289, 1/70 ≤ d²/6 = 0.014298, 1.31, 0.30614 ≤ 0.307 and
    2.78590 ≤ 2.786 all check, and 0.307·2.786 = 0.8553 ≤ 0.86.
- **(18) in a.e. form, with continuity**, as used in the proofs of Theorems G and 7.13. q_t(r₀, ·) is continuous by (D1), so a
  bound for a.e. y ∈ [r₁, r) extends to y = r.
- **Theorem 7.13.** The case analysis is complete:
  - r₀ = r: Theorem 7.5 directly.
  - r₀ > r: (18) at a = r, then Remark 7.4(c) with Theorem 7.5 at r and at y ∈ [r₁, r), then Proposition 7.12 at a = r; finally
    continuity.
  - r₀ < r: (17) (D_t(r₀,r) ≤ D_t(r,r₀), because H is nonincreasing), then Remark 7.10(a) or the previous case.
  - Constants: 4√2·30 = 169.7 ≤ 170, 16/2π ≤ 3, 170/2π ≤ 28.
- **Corollary 7.15, the constant 10.3.** 320 + 34γ^{1/4} ≤ 135.2γ^{1/4} for γ ≥ 100 (135.19 at γ = 100, decreasing in γ), and
  log(π/2) + 2 log 135.2 = 10.2651 ≤ 10.3. The I₁ bound comes from both f and its rim average lying in [0, (320 + 34γ^{1/4})‖ρ₀‖₁e^{−H(0)}]
  on a set of area π/2.
- **Proposition 10.3, C_F = max{1.53C₂, 2.16C₂′}.**
  - Markov property at s − h, and the killed-density domination p_{s−h}, since T_{1/2} ≤ T₀.
  - Flux identity Φ′(h) = 2μ + |∂_yu(h,½+)|, and the BESQ⁰ comparison with time-changed Brownian motion: P_y(T_{1/2} > h) ≤ (y − ½)/√(πh).
  - The two regimes give 1.52706 ≤ 1.53 and 2.15958 ≤ 2.16.
  - The (F2a) part follows from Γ(k + μ + 1) ≥ Γ(μ + 1)(μ + 1)^k and Stirling.
  - C_F = max{0.3052, 0.4255} ≤ 0.43 with C₂′ = 0.197.
  - The only problem is the limiting remark after the proposition (**R6**).
- **Remark 10.6, scaling for a > 1.** Rechecked; consistent with Lemma 10.4 (a′ ≥ max{0.8535, a/2}, h_* ≥ γ min{0.1338, 1/(4a)}).

### Other proofs of §7 and §10.2: rechecked, correct
- (D1)–(D2) and the inaccessibility of both ends (s(0+) = −∞, s(∞) = ∞).
- Lemma 7.1; (16)–(17); Lemmas 7.2–7.3 (resistance inequality; one-ball bound max{4/m(B), 2θ/t}).
- Theorem F (8/r₁² = 16, 4/r₁ = 4√2); Theorem 7.5 (factor e^{K²/2}).
- Remark 7.4(a), (c), (d), (e). For (b): the u → ∞ limit e^{H(0)}/m((0,∞)) lies in (0,4) for γ > 8. I recomputed it as 0.303,
  2.208, 2.836 and 3.861 for γ = 9, 35, 10², 10⁴; the last two match the 2.8358 and 3.8611 of `rim_kernel_output.txt`.
- Lemma 7.7; Lemma 7.8 (δ₀γ^{3/2} decreasing to 16).
- Proposition 7.9: window start 0.606, coefficient 0.931 ≤ 0.94, 15.7, 2.75, 3.74, total 22.19 ≤ 22.2.
- Theorem G: max{640π, 76, 40 + 212.5γ^{1/4}}/2π. The inequality √((16 + 4√2α)(64 + 8√2α)) ≤ 40 + 8.5α holds for all α ≥ 0.
- Lemma 7.11 (1.249016 < 1.25; d ≥ 0.19; t₀ ≤ d²/6); Proposition 7.12 (21.8, 15.4, 5.2, 5.4; total 30e^{K²/2}).
- Corollary H:
  - 342.167 → 342.2 and 1562.748 → 1562.8;
  - μ′ = 1.7068·10¹⁰; error terms 0.492663 ≤ 0.4927; 0.33115;
  - layer area ≤ 8.89γ^{-1/2}; mass 0.098241 ≤ 0.0983;
  - strip 107.734 ≤ 107.8; 0.232/107.8 = 0.0021521 ≥ 2·10⁻³.
- Lemma 10.4 (0.42678 ≥ 0.4267, 3.3143 ≤ 3.32, 0.13388 ≥ 0.1338, 0.11420 ≥ 0.114, 8.77 ≤ 9).

STATUS.md flagged item 1 (corrected constants): 1562.8, "< 1.25", 0.04289/0.01918 and 0.307 are right. 18.976 is not (R4).

---

## 4. Constants

`code_audit1_v2/recompute_constants.py` (mpmath, 30 digits) writes `recompute_constants_out.txt`: 71 checks, 70 OK. The one BAD
line is R4: 18.97547 is printed as 18.976.

The stored independent check `code/radial_kernel_indep/constants_check_out.txt` reproduces identically. Its "BAD" lines refer
to the pre-audit values 0.305, 0.62, 0.91, 3.31 and 0.134. The paper uses the corrected values 0.307, 0.606, 0.94, 3.32 and
0.1338, as the README says.

---

## 5. Bibliography

Checked against Crossref, the journal pages (EMS Press / J-STAGE for Publ. RIMS) and the authors' PDFs.

| Key | Status | Data and locations checked |
|---|---|---|
| [BCK] | correct | Barlow, Coulhon, Kumagai, Comm. Pure Appl. Math. 58 (2005), no. 12, 1642–1677; DOI 10.1002/cpa.20091. §3.1 / Prop. 3.2: on-diagonal bound without (VD) |
| [BKRS] | correct | Math. Surveys Monogr. 207, AMS, 2015; DOI 10.1090/surv/207 |
| [CL] | correct | Duke Math. J. 81 (1995), no. 1, 135–157 |
| [FOT] | correct | 2nd ed., 2011 (de Gruyter Studies in Math. 19, omitted by the project's no-company-names convention); DOI 10.1515/9783110218091 |
| [GJY] | correct | Bernoulli 9 (2003), no. 2, 313–349 |
| [IM] | correct | Grundlehren 125, Berlin, 1965. §4.11 is "Eigen-differential expansions for Green functions and transition densities" (p. 149): continuous symmetric density w.r.t. the speed measure, Chapman–Kolmogorov, the α-Green function; positivity is Problem 5 there |
| [KNRY] | correct | JEMS 25 (2023), no. 7, 2641–2696; DOI 10.4171/jems/1247; arXiv:2004.06441 |
| [KR1] | correct | Comm. PDE 37 (2012), no. 2, 298–318 |
| [KR2] | correct | J. Math. Phys. 53 (2012), no. 11, 115609 |
| [Ku] | correct | Kumagai, Publ. RIMS 40 (2004), no. 3, 793–818; DOI 10.2977/prims/1145475493. Prop. 4.1: on-diagonal bound via p_{2t}(x,x) and resistance |
| [Mo] | correct | Comm. Pure Appl. Math. 17 (1964), 101–134 |
| [RY] | correct | 3rd ed., Grundlehren 293, Berlin, 1999 |

No replacement entries are needed. Optional pinpoints and DOIs are in O2, O3, O6, O7 and O9. The pinpoint citations of KNRY
are unchanged from version 1, which passed two paper audits. Remark 7.4(a)'s "[KNRY, Theorem 3.1] … uses only ΔH ≥ −γ"
carries over the version-1 sentence of the old §9.2 ("The estimate [KNRY, Theorem 3.1] uses only ΔH ≥ −γ"; commit fdbdb59f).

---

## 6. Novelty

- **OpenAlex.** Works citing KNRY (W4302571180), retrieved 2026-12-09: 17 works, in `code_audit1_v2/novelty/citing.json`. None treats
  Remark 6.3, the γ-dependence of the radial kernel, or the delay of Theorem 6.2. The nearest are:
  - Gong–Kiselev (1D, CMS 2024);
  - Andrade–Kiselev (fractional diffusion, SIMA 2026);
  - An–Kiselev–Yao (flux-limited chemotaxis, J. Math. Biol. 2026; see O5).
- **arXiv API.** Searched chemotaxis + reaction, chemotaxis + Fokker–Planck, broadcast spawning, squared Bessel, and others.
  Nothing new and relevant turned up.
- The §1.8 credit sentences are accurate:
  - Proposition C is standard (Moser).
  - Lemma 7.3 is the standard on-diagonal estimate (verified in [Ku] and [BCK], O2).
  - Lemma 7.8 is the [GJY] Gamma law plus Stirling and Chebyshev.
  - Lemma 7.6 is a ground-state bound.
- The novelty claims for Theorems A, D, F, G, 7.13 and Corollary H stand, apart from the verification wording (R3).

---

## 7. Scripts

All v2 commands of `code/README.txt` were run on copies, in `code_audit1_v2/rerun/` (`run_v2.sh`; total 549 s). The quick v1
scripts in `model/` and `solver_II/` were also run.

| Output | Result | Time |
|---|---|---|
| radial_kernel: rim_kernel_output, transit_green_out, besq_density_sup_out | identical | 1–2 s each |
| radial_kernel: lemmaF_out (γ = 100, 1000) | identical | 1 min 46 s |
| radial_kernel: lemmaF_out_1e4_b (γ = 10⁴, de Hoog) | identical | 6 min 19 s |
| radial_kernel_indep: constants_check, kernel_check, hitting_check, prop_a_check, e2e_check | identical | 0.4–25 s |
| model/out_model_check, solver_II/out_equilibrium_II, out_discrete_equilibrium_II | identical | about 1 s each |

Standard error was empty for every run; the two lemmaF stderr files contain only the shell's `time` report. The long v1
solver runs (Tables 1–2, refinement studies) were not rerun. Their code is unchanged since the FINAL version-1 commit fdbdb59f
(`git diff` is empty), and they were rerun in the v1 audits.

Every number the paper quotes from these files matches:
- Remark 7.4(d): 0.241, 0.40 → 0.8, gap 29.26 ("about 29.3").
- Remark 7.10(c): 0.595/0.604; 0.598/0.884 against 511.2/660.0; 0.549/0.451/0.452/0.471; 0.522/0.451/0.447/0.453.
- After Conjecture 10.2: 0.048–0.137, 0.047–0.140, 0.138/0.141.
- After Lemma 10.4: 1.32–1.55 and 4.0–4.5.
- After Proposition 10.3: 0.1962 (the four sup values are R5).

**γ = 10⁴ coverage.** `lemmaF_out_1e4_b.txt` holds only γT = 10² (0.1382) and γT = 10⁴ (0.1410). The paper states exactly these
two values ("for γ = 10⁴ it is 0.138 at γT = 10² and 0.141 at γT = 10⁴"), and the README says the row covers γT ≥ 100 only.
Nothing is claimed for smaller γT at γ = 10⁴; correct as written.

---

## 8. Front matter and build

- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; `pdfauthor={Curated by Paata Ivanisvili}`; pdfinfo
  Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- Acknowledgment (line 1058) is exactly "This work was done with Grok Bot and Cursor agents."
- A grep of `main.tex` and `code/` for company, lab and software names finds only the acknowledgment. The American
  Mathematical Society in [BKRS] is a society.
- Clean rebuild in `code_audit1_v2/build/` (three pdflatex passes): exit 0; no warnings, undefined references, or overfull or
  underfull boxes; 24 pp. Its text (pdftotext) is identical to the working-tree `main.pdf`.
- The copy with R1–R6 applied (`code_audit1_v2/build_fixed/`) is also clean, at 24 pp.

## 9. Files in `code_audit1_v2/`
- `recompute_constants.py`, `recompute_constants_out.txt`: independent recomputation of the constants.
- `apply_fixes_test.py`: applies R1–R6 to `build_fixed/main.tex`.
- `build/`, `build_fixed/`: scratch builds.
- `rerun/`: copies of `code/` subdirectories, `run_v2.sh`, and `*.rerun` outputs.
- `novelty/`: OpenAlex records.
- `sources/`: an unusable publisher stub; the sources were read online.

## Confirmation round (version 2, revision 1)

Object: source commit ca574f5f. `main.tex` has md5 2b14d8f966ed2d885bb6d92e447ba8b8, and the working tree is identical to the
commit. `main.pdf` (working tree, not committed) has md5 0d3546f92c4082dc09624b781b27787c and 24 pp.

**Verdict: PASS.** Every required fix is resolved. The other auditor's texts are correct, nothing else in `main.tex` changed, and
the build is clean.

### My required fixes
- **R1** (abstract, γ ≥ 100): resolved. The abstract now uses the other auditor's longer text, which contains my R1 text verbatim.
- **R2** (Remark 7.4(b)): resolved by the other auditor's replacement, which proves both claims (see below).
- **R3a, R3b, R4, R5, R6**: applied verbatim. Each new text occurs exactly once in `main.tex`; this was checked with the fix list
  in `apply_fixes_test.py`. The optional sentence after R3b was not added, which is acceptable.
- **`code/README.txt`**: the Section 10.2 line now reads 0.19014, 0.19799, 0.19846, 0.19946, matching R5.

### The other auditor's texts
- **Abstract.**
  - "Bounded uniformly in γ > 0 and t ≥ 1" follows from Theorem F, which gives e^{H(0)}q_u(r_1,r_1) ≤ 16 + 4√2 for u ≥ 1.
    Since H(r_1) = H(0), this quantity times r_1 is the Lebesgue density of R_u at r_1.
  - "For large γ this order γ^{1/4} is attained inside the flat top" is Corollary H (γ ≥ 4·10^{20}).
- **Remark 7.4(b), large u: correct.**
  - Chapman–Kolmogorov and symmetry give q_u(r_1,r_1) = ‖P^R_{u/2−1}f‖² for f = q_1(r_1,·), with f ∈ L²(m) and ∫f dm = 1.
  - By the spectral theorem, P^R_v converges strongly to the projection onto ker L as v → ∞.
  - By (D2), ker L = {E(f,f) = 0}, which is the constants in L²(m). These are nonzero iff m((0,∞)) < ∞, i.e. iff γ > 8, because
    m(r) = r^{1−γ/4} for r ≥ 1.
  - The projection of f onto the constants has squared norm (∫f dm)²/m((0,∞)) = 1/m((0,∞)). This gives the stated limit, and 0
    for γ ≤ 8.
  - The limit lies in (0,4) because H ≡ H(0) on [0,r_1] (equation (5.2)), so m((0,∞)) > m((0,r_1)) = e^{H(0)}/4.
- **Remark 7.4(b), small u: correct.**
  - Cauchy–Schwarz gives q_u(r_1,r_1) = ∫q_{u/2}(r_1,y)² m(dy) ≥ P_{r_1}(R_{u/2} ∈ J)²/m(J).
  - The bound m(J) ≤ 2r_1√u e^{H(0)} holds because H ≤ H(0).
  - R_{u/2} − r_1 = √2 W_{u/2} + O(u) until R leaves [r_1/2,∞), and that exit has probability o(1). Hence
    P_{r_1}(R_{u/2} ∈ J) → P(|N| < 1) = 0.6827.
  - Therefore e^{H(0)}q_u ≥ (P(|N|<1)²/2 + o(1))(r_1√u)^{-1} = (0.2330 + o(1))(r_1√u)^{-1}. The stated 0.23 ≥ 0.68²/2 = 0.2312 is
    valid.
  - The labelled asymptotic constant 1/√(4π) = 0.2821 is consistent with this bound.
- **The citation of (D2) to [Fu, Theorem 2.4]: correct.** I read the article (J-STAGE PDF).
  - A "minimal diffusion" there means (d.1)–(d.3): a Hunt process, continuous up to its lifetime, and irreducible. R is one,
    conservative and with lifetime ∞.
  - Its attached triplet is (s, m, 0). The generator is dD_s u/dm by (2.14), the paper's L = m^{-1}(mf')'.
  - Theorem 2.4(i) states that X⁰ is m-symmetric with Dirichlet form (E⁰, F⁰) of (2.7).
  - With k = 0 and no approachable end (|s(r_i)| = ∞, as defined above (2.4)), F⁰ = F^{(s)} ∩ L²(m). Since ds = dr/m, this is
    exactly the paper's E(f,f) = ∫f'²m dr with the maximal domain in (D2).
- **[Fu] entry.** The title, author, J. Math. Soc. Japan 66 (2014), no. 1, 289–316 all match the article's header (doi
  10.2969/jmsj/06610289).
  - The entry is cited, and it sits in label order after [FOT].
  - There are now 13 entries. [FOT] and [IM, §4.11] are still cited for (D1) and the general theory.

### Nothing else changed
`git diff e49f59f6 ca574f5f -- paper/chemotaxis-bound/main.tex` has 7 hunks:
- the abstract;
- §1.8 (R3a, R3b);
- the §7.1 sentence citing (D1) and (D2);
- Remark 7.4(b);
- the proof of Lemma 7.8 (R4);
- §10.2 (R5, R6);
- the new entry [Fu].

These are exactly the changes announced in `REVISIONS.md`. The title, the author line "Curated by Paata Ivanisvili" and the
acknowledgment "This work was done with Grok Bot and Cursor agents." are unchanged. No company name appears elsewhere.

### Build
- A clean copy was built in `/tmp/a1conf/build`, outside the repository, with three pdflatex passes. All passes exited 0, with
  no warnings, undefined references, or overfull or underfull boxes.
- The PDF has 24 pp. and PDF Author "Curated by Paata Ivanisvili". Its text (pdftotext) is identical to that of the working-tree
  `main.pdf`.
- The scratch folders `build/`, `build_fixed/` and `sources/` listed in §9 were removed from the tree in 07a83187.
