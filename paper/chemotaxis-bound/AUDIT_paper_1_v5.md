# Paper audit 1, version 5: `paper/chemotaxis-bound/`

**Problem.** N178.

**Title.** On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions.

**Files audited.**

| File | md5 | Notes |
|---|---|---|
| `main.tex` | `034d2e9f82962748a9a0424e89959dcd` | commit `9fdb8d34` |
| `main.pdf` (working tree) | `3bf022e1dca5e1701987205338c30ced` | 43 pages |

**Other material read.**

- `STATUS.md`, section 'Version 5'.
- `targets/ROLES.md`.
- From `targets/chemotaxis-bound/`:
  - `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E.md`, `blind_reconstruction_E.md`;
  - the fifth-pass part of `AUDIT.md`;
  - for the drawup lemma, `constructor_A.md` Lemma 4, `audit_hostile.md` §3.3 and `blind_reconstruction.md` (its comments on Lemma 4).
- The scripts and outputs in `code/exponent*/`.

**Independence.** I did not read the other paper audit (`AUDIT_paper_2_v5.md`). I ran no git write command, and I wrote only this file and `code_audit1_v5/`.

## Verdict: PASS WITH FIXES

Theorem L, Corollary M and the new material in §§9.4–9.7 are correct. Every proof is complete, given the earlier results that are cited, and every hypothesis that is cited is satisfied where it is used. I found no fatal, serious or moderate error.

There are six required fixes, all minor, written as ten exact Old/New pairs:

- R1: a rounding slip in the proof of Lemma 9.9. The conclusion is unaffected.
- R2: a false asymptotic claim about the bound (26) in Remark 9.12(a), and an overstatement of the same kind in §1.7.
- R3: an incomplete description of what the (‡) extension of Proposition 9.13 changes.
- R4: the legend of (∗) also covers the (‡) range of Proposition 9.13.
- R5: an inaccurate dependence statement in Remark 9.14(a).
- R6: a false scope claim for the times 1 < T < 2 in Remark 9.14(d), with its two echoes in §12.

**Checks on the replacements** (`code_audit1_v5/check_fixes.py`, output in `check_fixes_out.txt`):

- Each Old string occurs exactly once in `main.tex`, and still exactly once when the replacements are applied in order.
- The patched copy (md5 `a6cbfd4c250710e46affd6f342f39820`) builds with four pdflatex passes in a fresh /tmp directory.
- That build has:
  - 0 errors and 0 warnings;
  - no undefined references;
  - no '??' in the text of the PDF;
  - no overfull or underfull boxes;
  - 43 pages;
  - the acknowledgment sentence exactly once.

## Required fixes

### R1. Lemma 9.9, proof: 4.19 is under-rounded

The value is e^{1/2}/(1−e^{−1/2}) = 4.19021… > 4.19. With 4.2 the conclusion is unchanged: 4.2/32 + 1/64 = 0.146875 ≤ 0.15. The blind reconstruction has the same slip, and no check caught it.

**R1a.** Old:
```latex
\le4.19\,e^{-\gamma/8}$
```
New:
```latex
\le4.2\,e^{-\gamma/8}$
```

**R1b.** Old:
```latex
the claim follows from $4.19/32+1/64\le0.15$
```
New:
```latex
the claim follows from $4.2/32+1/64\le0.15$
```

### R2. The behaviour of the bound (26) of Lemma 9.11 as α → 0

**Remark 9.12(a)** says that "As α→0 the bound grows like 2.954√π(4b/a)log(1/α)". This is false for (26):

- The term 2.954 ϑ(α) P_a(τ_b<V) J_a(V) ‖h‖ grows like α^{−1/2}, because P_a(τ_b<V) > 0.
- Only the term with arcsinh grows like 2.954√π(4b/a)log(1/α)‖h‖.

**§1.7** (mechanism paragraph) says that the time integral "is O(1+log⁺(1/α)) (Lemma 9.11)". Lemma 9.11 gives C(1 + log⁺(V/α) + ϑ(α)ε(γ,V)), and this is O(1+log⁺(1/α)) only when α is not exponentially small in γ.

- For α ≥ γ^{−3} and γ ≥ 100 the extra term is at most (1+√π γ^{3/2})·0.45γ²e^{−γ/8} ≤ 30.
- The value used in the proof, α₀ = 1/(8r₀²) ≥ 1/(128γ), lies in this range.

**R2a.** Old:
```latex
As $\alpha\to0$ the bound grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)$.
```
New:
```latex
As $\alpha\to0$, the term of~\eqref{eq:circle} with $\operatorname{arcsinh}$ grows like $2.954\sqrt\pi\,(4b/a)\log(1/\alpha)\,\|h\|$; the term with $\vartheta(\alpha)\P_a(\tau_b<V)$ grows like $\alpha^{-1/2}$, but its factor $\P_a(\tau_b<V)$ is exponentially small in $\gamma$ by Lemma~\ref{lem:upcross}.
```

**R2b.** Old:
```latex
is $O(1+\log^+(1/\alpha))$ (Lemma~\ref{lem:circle})
```
New:
```latex
is $O(1+\log^+(1/\alpha))$ for $\alpha\ge\gamma^{-3}$ (Lemma~\ref{lem:circle})
```

### R3. The (‡) paragraph after Proposition 9.13 omits part (i)

The write-up's proof of E5 uses |x| < 2(2γ)^{1/2} in three places, not two:

1. Part (i): K_γ(17.3 + 10.1γ^{1/2}), from 3.55r₀ ≤ 10.1γ^{1/2}.
2. Part (iii): V/(b²α₀) < 24γ.
3. Part (iii): ϑ(α₀) ≤ 1 + 14.2γ^{1/2}.

The paper's part (i) already uses r₀ ≤ 4γ^{1/2}, which gives 3.55r₀ ≤ 14.2γ^{1/2}. Only the description is wrong.

**R3.** Old:
```latex
The extension to $|x|\le4\gamma^{1/2}$ changes only the bounds $V/(b^2\alpha_0)<24\gamma$ and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$ of its proof into $V/(b^2\alpha_0)\le48\gamma$ and $\vartheta(\alpha_0)\le1+20.1\gamma^{1/2}$,
```
New:
```latex
The extension to $|x|\le4\gamma^{1/2}$ changes only the three bounds of its proof that use $|x|<2(2\gamma)^{1/2}$, namely $3.55r_0\le10.1\gamma^{1/2}$ in part~(i), $V/(b^2\alpha_0)<24\gamma$ and $\vartheta(\alpha_0)\le1+14.2\gamma^{1/2}$, into $3.55r_0\le14.2\gamma^{1/2}$, $V/(b^2\alpha_0)\le48\gamma$ and $\vartheta(\alpha_0)\le1+20.1\gamma^{1/2}$,
```

### R4. The legend of (∗) and the range of Proposition 9.13

The legend says that Proposition 9.13, Theorem L and Corollary M "were checked by two passes". For Proposition 9.13 as stated, with 2a ≤ |x| ≤ 4γ^{1/2}, this is true only for |x| < 2(2γ)^{1/2}:

- The write-up and its audit had only that range.
- The blind reconstruction's proof of Theorem L contains the corresponding step only for γ^{1/4} < |x| < 2(2γ)^{1/2}. The smaller starts follow from Theorem 9.3.
- The extension is the writer's (‡). The paragraph "Results added in version 5" says so, but the legend contradicts it.

**R4.** Old:
```latex
These are Proposition~\ref{prop:twoclock}, Theorem~\ref{thm:L} and Corollary~\ref{cor:M}.
```
New:
```latex
These are Proposition~\ref{prop:twoclock} for $|x|<2(2\gamma)^{1/2}$ (its extension to $|x|\le4\gamma^{1/2}$ is marked~\newinpaper{} after its proof), Theorem~\ref{thm:L} and Corollary~\ref{cor:M}.
```

### R5. Remark 9.14(a): where Lemma 8.16 is used, and where γ^{1/2} comes from

Two claims are inaccurate.

1. "uses Lemma 8.16 only in part (iii)". The far starts of the proof of Theorem L go through Steps 2–6 of the proof of Theorem 9.4, and Steps 5(b)–(d) there cite Lemma 8.16:
   - at levels ≥ 1, where it is Corollary 8.7(b);
   - at levels in [a₁,1), where the (‡) paragraph after Step 5 substitutes the cruder bound M̄.
2. "the factor γ^{1/2} of Theorem L comes from this bound alone". Several other cases give O(γ^{1/2}) without any density bound:
   - the large targets give 16γ^{1/2};
   - part (ii) of the proof of Proposition 9.13 gives 2πk_γ(12.2+2.52a), of order γ^{1/2};
   - the shell targets with r₀ < 2a give k_γ(12.2+3.56γ^{1/4}).

   Only the factor γ^{1/2} in front of log γ comes from A(γ), in part (iii).

The new wording also changes "reached there" to "reached in part (iii)", because the earlier sentence now names two places.

**R5.** Old:
```latex
The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya} only in part~(iii) of the proof of Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$; the factor $\gamma^{1/2}$ of Theorem~\ref{thm:L} comes from this bound alone. For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b). The levels $a\in[a_1,1)$, which serve the targets with $r_1/2\le|y|<1$, are reached there from starts
```
New:
```latex
The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya} in part~(iii) of the proof of Proposition~\ref{prop:twoclock}, at the levels of the level--shell pairs, and, for the far starts, in Steps~5(b)--(d) of the proof of Theorem~\ref{thm:Lold}; it uses it only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, and the factor $\gamma^{1/2}$ in front of $\log\gamma$ in Theorem~\ref{thm:L} comes from this bound in part~(iii) alone. For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b). The levels $a\in[a_1,1)$, which serve the targets with $r_1/2\le|y|<1$, are reached in part~(iii) from starts
```

### R6. Other times: for 3/2 < T < 2 the stated obstruction does not exist

Remark 9.14(d) says: "For 1<T<2 the argument does not extend directly: at the time T, the hits with τ_a∈[T−1,½) are covered neither by Lemma 8.16 … nor by part (ii)". For T > 3/2 the interval [T−1,½) is empty. Every hit with τ_a < ½ then has T−τ_a−1 > T−3/2 > 0, so part (ii) applies. The claim is therefore false for 3/2 < T < 2. It is true for 1 < T < 3/2. The constructor and the audit made the same slip ("at time T<2").

I checked that the argument does extend for 3/2 < T ≤ 2, with:

- part (i) using (Kgamma) at the time T−½ ≥ 1;
- part (ii) using Lemma 9.2 at the time v−1 > T−3/2, which gives 12.2 + 1.78a(T−3/2)^{−1/2};
- part (iii) using V = T−½ ≤ 3/2;
- the large targets and the near starts handled by Theorem 9.3 with s = T−1;
- the near-origin targets and far starts handled as in Remark 9.7.

The resulting bound is ‖P_t‖ ≤ C(1+(T−3/2)^{−1/2})γ^{1/2}log γ for t ≥ T. The required fix only removes the false claim and adds no result. Optional O1 below gives the stronger alternative. The two sentences in §12.1 and §12.5 that repeat the claim are adjusted to match.

**R6a.** Old:
```latex
(d) \emph{Other times.} For $1<T<2$ the argument does not extend directly: at the time $T$, the hits with $\tau_a\in[T-1,\frac12)$ are covered neither by Lemma~\ref{lem:densitya}, which bounds the density of $\tau_a$ on $[\frac12,\infty)$ only, nor by part~(ii) of the proof of Proposition~\ref{prop:twoclock}, which needs $T-\tau_a-1$ bounded away from $0$. For $t\ge T\in(1,2)$ the best bound we know is
```
New:
```latex
(d) \emph{Other times.} For $1<T<\frac32$ the argument does not extend directly: at the time $T$, the hits with $\tau_a\in[T-1,\frac12)$ are covered neither by Lemma~\ref{lem:densitya}, which bounds the density of $\tau_a$ on $[\frac12,\infty)$ only, nor by part~(ii) of the proof of Proposition~\ref{prop:twoclock}, which needs $T-\tau_a-1$ bounded away from $0$. For $\frac32<T<2$ there are no such hits, since $\tau_a<\frac12$ gives $T-\tau_a-1>T-\frac32$, and we expect the argument to give a bound $C(T)\gamma^{1/2}\log\gamma$; no check has seen this, and we do not claim it. For $t\ge T\in(1,2)$ the best bound proved here is
```

**R6b** (§12.1). Old:
```latex
for $t\ge T\in(1,2)$ the best upper bound we know is
```
New:
```latex
for $t\ge T\in(1,2)$ the best upper bound proved here is
```

**R6c** (§12.5, after Problem 12.7). Old:
```latex
For $1<T<2$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).
```
New:
```latex
For $1<T<\frac32$ the obstruction is the one described in Remark~\ref{rem:Lnew}(d).
```

## Decision on the mark (∗)

**Keep the separate mark (∗). Do not use †.**

- **Why not †.** The paper defines † as "checked by one pass only, namely by the audit". The statements now marked (∗) were checked by both checks of the fifth pass:
  - Theorem L: proved by the write-up, found valid by the audit, and proved by the blind reconstruction;
  - Corollary M: the same;
  - Proposition 9.13 for |x| < 2(2γ)^{1/2}: checked by the audit, and contained in the blind reconstruction's proof of Theorem L.

  Marking them † would misreport this.
- **What (∗) records.** The single-check element is one input: Lemma 8.16 in the weak form A(γ) ≤ Cγ^{1/2}, in the case a < 1 < r₀. The proof of Theorem L uses it at the levels a ∈ [a₁,1).
  - The audits of the third and fifth passes checked it.
  - No blind reconstruction proved it; the blind reconstruction of the fifth pass was allowed to use it as a black box.
  - A cruder bound would not suffice there: M̄ ~ γ² would give γ² log γ in part (iii).

  This is exactly what the legend says, and it is accurate.
- **Lemma 8.16.** It correctly keeps † (it is one-check as a whole).
- **Corollary 9.15.** It keeps †, and the sentence after it notes that it uses Theorem L, which carries (∗). This is correct.

**What the paper must say.** Keep the present legend sentence:

> Statements marked (∗) were checked by two passes, but their proofs, in the write-up and in the blind reconstruction alike, use Lemma 8.16 in the form A(γ)≤Cγ^{1/2} at levels a∈[a₁,1) with starts r₀>1, where a cruder bound does not suffice; there that form was checked by the audits of the third and fifth passes and by no blind reconstruction (Remark 9.14(a)).

Then end the paragraph with the R4 wording, which restricts (∗) for Proposition 9.13 to |x| < 2(2γ)^{1/2} and points to the (‡) extension. Remark 9.14(a) must be corrected as in R5.

The following are accurate as written:

- the dependence paragraph after Corollary M in §1.7;
- the sentence after the proof of Lemma 8.16;
- the paragraph "Results added in version 5".

Optional O7 below makes "two passes" unambiguous.

## What I verified

### (1) Mathematics of §§9.4–9.7

**Lemma 9.8 (drawup).** Its proof was written for the paper, and I checked it completely.

- Generator f'' − β_* f' and scale function e^{β_*y}.
- The exit probability from (ℓ−δ, ℓ−δ+h) started at ℓ is (e^{β_*δ}−1)/(e^{β_*h}−1). This needs 0 < δ < h, and uses optional stopping on a bounded martingale.
- The argmin reduction: Y_s = min over [0,t] of Y ≤ 0.
- The integer k: k < K = ⌈m/δ⌉ because kδ ≤ −Y_s < m; ζ_k ≤ s; and Y stays above −(k+1)δ on [ζ_k, t] before reaching −(k+1)δ+h.
- The union bound, and the limit K(e^{β_*δ}−1) → β_*m as δ → 0.
- The case min Y ≤ −m implies min √2W ≤ −(m−β_*u), and the reflection principle gives e^{−(m−β_*u)²/(4u)}.
- The supremum over the compact set {0 ≤ s ≤ t ≤ u} is attained.

This is the argument of the first write-up's Lemma 4, with a different covering step. Both first-pass checks found that lemma correct. The lemma needs no marker (optional O3).

**Lemma 9.9 (upcrossings).**

- σ is well defined, σ < τ_{2c} and R_σ = c, including the case σ = 0.
- b ≤ −β_* on (c, 2c], using c ≥ 1 and (b1).
- The pathwise inclusion in the drawup event.
- m = β_*V + (γV/2)^{1/2} ≥ β_*V.
- β_*c = γ/8 − ½ > ½, which holds because γ > 8.
- β_*m ≤ γ²(1+V)/32, using γ^{3/2} ≤ γ²/√8 and √V ≤ (1+V)/2.
- e^{−γ/8} ≤ γ²(1+V)e^{−γ/8}/64.
- The only error is the rounding 4.19 (R1).

**Level–shell pairs.**

- Disjointness and union [r₁/2, γ^{1/4}).
- k_* exists, and the last (P2) level exceeds a₁.
- a₁ ≤ a ≤ γ^{1/4}.
- (25): for (P1), H(0) − H(a₁) ≤ ½ and a₁/ρ ≤ 2 + 2√2γ^{−1/2} ≤ 2.29; for (P2), |H'| ≤ γ/4 on an interval of length ≤ 2/γ, and a/ρ ≤ 1.0248.

**Lemma 9.10.**

- Corollary 8.13, first bound, with 0 < ρ ≤ a, so the factor is e^{(H(ρ)−H(a))/2} ≤ e^{1/4}.
- Theorem F at a and at ρ.
- 2.3e^{1/4} = 2.9533 ≤ 2.954.

**Lemma 9.11 (including F1).**

- Split at {τ_b ≥ v}. On this event R ≤ b on [0,v], so 𝒜_v ≥ v/b².
- The three integrals, including the arcsinh substitution v = b²α sinh²θ.
- On {τ_b < v}: Tonelli, then the strong Markov property at τ_b (with the 𝓕_{τ_b}-measurable parameter V−τ_b) and at τ_a.
- h(R_w) = 0 for w < τ_a under P_b.
- φ is monotone and φ(V) ≤ 2.954 J_a(V)‖h‖.
- The argument is made at the level of h throughout, so no pointwise first-passage identity is needed (F1).
- The "in particular" part: J_a(2) ≤ 48, b/a² ≤ 4, b/a ≤ 2√2, arcsinh z ≤ 0.89 + ½log⁺z², and Lemma 9.9 with c = max{a,1}, r = a.

**Remark 9.12(a).**

- The planar density at radius ρ and angle 0 is Φ_h/(2π‖h‖) (F2).
- The density of the wrapped normal law at 0 is ϑ(κ)/(2π).

**Proposition 9.13, on the whole range 2a ≤ |x| ≤ 4γ^{1/2}.**

- (eq:final) and (eq:twoclock): the strong Markov property with the 𝓕_{τ_a}-measurable parameter, extended by a monotone class argument.
- The three events cover {τ_a < 2}.
- Part (i):
  - (Kgamma) at the time 3/2.
  - E ϑ(𝒜_{1/2})² ≤ 2 + 4π(r₀+4.46)², by Lemma 9.2; then √(2+4π(r₀+4.46)²) ≤ 17.3 + 3.55r₀.
  - G^c ⊂ {τ_{2r₀} < ½}, and Lemma 9.9 applies with c = r = r₀ > 1.
  - γ^{7/4}e^{−γ/16} is bounded.
- Part (ii): Lemma 9.2 at v−1 ∈ (½,1], and 1.78√2 ≤ 2.52.
- Part (iii):
  - Ω₂ ∈ 𝓕_{τ_a}, and 𝒜_{τ_a} ≥ α₀ on Ω₂.
  - The density bound for τ_a is used on [½,2).
  - 1 ≤ z² = 12r₀²/b² ≤ 48γ, since b ≤ max{r₀,2} and r₀ > 1.4.
  - arcsinh z ≤ log 3z, J_a(3/2) ≤ 37.86, and the constants 78.38 and 11.31.
  - ϑ(α₀) ≤ 1 + √(8π)·4γ^{1/2} = 1 + 20.05γ^{1/2}.
  - γ^{5/2}e^{−γ/8} is bounded.

**Theorem L.**

- The reduction to t = 2 (Step 0), and the finite partition of the targets.
- The far starts (see item 2 below).
- The targets near the origin: Proposition C is applied at the time 1, to the density p₁(z,·), as in Step 2 of the proof of Theorem 9.4.
- The large targets: D₁(ρ,r) ≤ 11.8 in all four cases.
  - The constants are 0.8 + 1.79 + 9.16, then 2.07, then 4.13, then 2^{−γ/4}·2πk_γ ≤ 6·10^{−5}.
  - Corollary 8.7(b) applies since r ≥ 3.16.
  - Finally (11.8/2π)(12.2 + 7.12γ^{1/2}) ≤ 15.7γ^{1/2}.
- The shell targets: Theorem 9.3 for r₀ < 2a, and Proposition 9.13 for r₀ ≥ 2a.
- Every case is covered for every z ≠ 0.

**Corollary M.**

- 2 ≤ 10^{−4}(4·10⁸)^{1/2}, so Corollary B(a) applies at t = 2 and gives 2.25·10^{−4}γ^{1/2}.
- The two-sided limit of log N(γ,2)/log γ.

**Lemma 8.16, case a < 1 < r₀**, re-read: the decomposition τ_a = τ₁ + σ, independence, the two events, 4C_F ≤ 2.62 and ε(γ) ≤ 51.4.

### (2) The (‡) extension

- Correct, as listed above. The description in the paper is incomplete (R3).
- Steps 2–6 of the proof of Theorem 9.4 need only r₀ > 4γ^{1/2}. They use r₀ > 40, γ < r₀²/16, r ≥ r₀/4 > γ^{1/2} > a₁ in 5(b), a₁ < r₀/4 in 5(c),(d), and Step 4. Step 2 holds for every z.
- The (‡) paragraph after Step 5 gives at most Cr₀³e^{−r₀²/42}.

### (3) The mark (∗)

See the decision above.

### (4) Consistency of the version change

**Numbering and references.**

- Theorem 9.4 (`thm:Lold`) is the old Theorem L, unmarked as in version 4, with an unchanged proof.
- The old Corollary M is removed. The only remaining mentions of "the bracket" are in the version-4 history paragraph, explicitly "superseded by Corollary M".
- There are no undefined references.
- Remarks 9.6(a)–(c), 9.7, §11(c), §12.1, §12.5 and Remark 12.8 are re-pointed correctly.

**Problem 12.7.**

- It is well posed. "Is the factor log γ needed", that is, is N(γ,2) ≥ cγ^{1/2}log γ, is open in the paper.
- The orders of N(γ,1) and N(γ,T) are consistent with Conjecture 12.1, which at T = 2 predicts ≍ γ^{1/2}log γ (optional O11).
- The sentence after Problem 12.7 about 1 < T < 2 is fixed by R6c.

**Remark 12.8.** Its last sentence correctly points to Lemma 9.11.

**The delay coefficient.**

- Corollary 9.15: t₁₃' = c^{−1}log(πK_*²/(2σ)) with K_* = Cγ^{1/2}log γ gives log γ + 2 log log γ + log σ^{−1} + C.
- It is conditional on Remark 5.2 with the start time 2, granted in its statement.
- The lower bound c^{−1}(log γ + log σ^{−1} − 17) for γ ≥ 4·10⁸ holds, with 2.25·10^{−4} giving −16.35.
- "Exactly 1, up to 2c^{−1}log log γ, on this route with an L^∞ constant valid for all data" is correct.
- The parenthetical on B_{r₁} is the F7 restriction.
- Remark 5.2, Remark 7.16 and §12.4 are consistent with this.

### (5) The ratio "≤ 0.04"

The paper says correctly that the 0.04 is relative to the right side of (26) "with P_a(τ_b<V) replaced by the upper bound of the write-up for it".

I recomputed the ratios from the audit's output (`code/exponent_indep/e4_green_out.txt`; script `code_audit1_v5/ratio_circle.py`, output `ratio_circle_out.txt`). The printed bound is reproduced to a relative accuracy of 3.5·10^{−5}.

| Bound used in the denominator | Maximum ratio | γ = 100 | γ = 1600 |
|---|---|---|---|
| The write-up's bound | 0.0352 | 0.0297 | 0.0352 |
| The paper's (26) with Lemma 9.9's ε(γ,V) | 0.0352 | 0.0309 | 0.0352 |
| The paper's (26) with P_a(τ_b<V) = 0 | 0.0352 | 0.0314 | 0.0352 |

The maximum is attained at γ = 1600, level a₁, target 0.70675, α = 10^{−2}. So "≤ 0.04" holds for (26) itself, whatever the value of P_a(τ_b<V) (optional O4).

Other numerical statements, all checked against the files in `code/`:

- 0.574, 1.083 and 2.198, which give 0.057, 0.054 and 0.055.
- The location |x| ≈ 39.3.
- Halving the time step changes the γ = 1600 values by < 10^{−4} relative (2.1563 against 2.1562, and 2.1977 against 2.1977).
- Agreement with Remark 9.6(c) to within 0.4%.
- The blind reconstruction's values −0.1733 to −0.1588, ratio ≤ 7.6·10^{−6}, and 0.2165 ≤ 0.22.
- The constants 776 and 4259 ≈ 4.3·10³.

### (6) Build and formalities

**Build.** Four pdflatex passes of `main.tex` in a fresh /tmp directory give:

- 0 errors and 0 warnings;
- no undefined references;
- no '??';
- no overfull or underfull boxes;
- 43 pages, 814998 bytes.

The text of this build is identical to that of the working-tree `main.pdf` (pdftotext diff empty). The md5 differs, presumably because of build metadata.

**Formalities.**

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}` are present.
- pdfinfo shows empty Creator and Producer.
- The acknowledgment sentence 'This work was done with Grok Bot and Cursor agents.' occurs exactly once, in the source and in the PDF.
- There are no e-mails, affiliations or `\url`/`\href`/http strings, and no other company or product names. The only hits of the name search were substrings of ordinary words.
- "NIST" appears only in the DLMF title.
- There are no DOIs. The arXiv identifiers (not URLs) are unchanged from version 4.

## Optional suggestions

- **O1.** Instead of the hedge in R6a, state the extension with (‡). I checked it as described under R6. Possible wording: "\newinpaper{} For 3/2<T≤2 there are no such hits, and the proof gives ‖P_t‖_{1→∞} ≤ C(1+(T−3/2)^{−1/2})γ^{1/2}log γ for t≥T". Then list the four changes given under R6. If this is adopted, change R6b to restrict "the best upper bound we know" to T ∈ (1,3/2], and change "for 1<T<2" in Problem 12.7 to "for 1<T≤3/2".
- **O2.** Lemma 9.9 as stated, with e^{−γ/8} and 0.15, was proved only by the blind reconstruction; the audit checked the weaker e^{−3γ/32}. The sentence after the proof could add "so the stated form was checked by the blind reconstruction only; only the weaker form is used below".
- **O3.** After "The first lemma is the drawup bound of the write-up of the first pass", add "Both checks of the first pass found its proof correct; we write it out in full."
- **O4.** Remark 9.12(c):
  - For the levels 1.5 and 3 the audit's targets lie in the write-up's shells [a−2/γ, a), which are not (P2) shells. Say "targets in [a−2/γ,a) (in J for a₁)".
  - Optionally add that the ratio stays ≤ 0.036 even with P_a(τ_b<V) replaced by 0.
- **O5.** §11(c) and §12.5: the computation of Remark 9.6(c) covers only γ = 100 and 400. Say "(the second also for γ = 1600)".
- **O6.** In "Results added in version 5", "It found Lemmas 9.9 and 9.10, the shells, Proposition 9.13 … valid" refers to the write-up's forms (rate e^{−3γ/32}, countable shells, |x| < 2(2γ)^{1/2}). Add "in the forms of the write-up".
- **O7.** In the legend, "checked by two passes" means by both checks of the fifth pass. The same sentence mentions "the audits of the third and fifth passes", so write "were checked by both checks of the fifth pass".
- **O8.** Remark 9.14(b): the blind reconstruction also treated the starts with |x| ≥ 2(2γ)^{1/2} by the far-field bound of the fourth write-up.
- **O9.** Notation clashes: J_a(V) against the shell J, and ε(γ,V) against ε(γ). Consider renaming J_a(V).
- **O10.** §1.7, "which is optimal on that route": add "with a K_* valid for all data", as after Corollary 9.15.
- **O11.** Problem 12.7: note that Conjecture 12.1 predicts a positive answer to the first question.
- **O12.** The proof of Lemma 9.11 uses the strong Markov property with the parameter V−τ_b. Add a pointer to the justification in the proof of Proposition 9.13 ([RY, Ch. III §3] and a monotone class argument).
- **O13.** Remark 9.14(a), last sentence: add "(the paragraph marked (‡) after Step 5)".

## Scripts (`code_audit1_v5/`, each file < 1 MB)

- `ratio_circle.py` and `ratio_circle_out.txt`: recompute the Lemma 9.11 ratios from `code/exponent_indep/e4_green_out.txt`. Run with `python3 ratio_circle.py ../code/exponent_indep/e4_green_out.txt`.
- `check_fixes.py` and `check_fixes_out.txt`:
  - check the md5 of `main.tex`;
  - check that each Old string is unique, also when the replacements are applied in order;
  - build the original and the patched copy with four pdflatex passes in fresh /tmp directories;
  - check errors, warnings, undefined references, overfull and underfull boxes, '??', the page count and the acknowledgment sentence.

  Run with `python3 check_fixes.py ../main.tex`.

## Confirmation of revision 1

**Verdict: PASS.**

**Files checked.**

| File | md5 | Notes |
|---|---|---|
| Revised `main.tex` | `1d55f291fdb99cb70bc380b6dd5a0094` | commit `08437283` |
| Working-tree `main.pdf` | `d7cd60c55d85926e103819275b279c96` | 43 pages, 816047 bytes |

Both match `STATUS.md`, section 'Version 5, revision 1'. The script is `code_audit1_v5/confirm_rev1.py`, with output in `confirm_rev1_out.txt`. It uses git only to read the audited source (`git show 9fdb8d34:…`).

### (a) My fixes are in place

I applied the following to the audited source (`034d2e9f…`, commit `9fdb8d34`), in order:

- my R1a, R1b, R2a, R2b, R3, R4, R5 and R6b, verbatim;
- R6a and R6c in the merged form quoted in the confirmation request;
- the other audit's §1.10 change.

Each Old string occurs exactly once, also when the replacements are applied in order. The result coincides **byte for byte** with the revised `main.tex`.

### (b) The merged wording and the other change are correct

**Remark 9.14(d) and §12.5, for 1 < T ≤ 3/2.**

- For 1 < T < 3/2 the interval [T−1, ½) is nonempty. Hits in it have T−τ_a−1 ≤ 0, so part (ii) of the proof of Proposition 9.13 does not apply, and Lemma 8.16 covers only [½, ∞).
- For T = 3/2 the interval is empty. But hits with τ_a close to ½ have T−τ_a−1 = ½−τ_a close to 0. The bound 12.2 + 1.78a(T−τ_a−1)^{−1/2} of part (ii) is then not uniform.
- So "does not extend directly" holds for all 1 < T ≤ 3/2, and the parenthetical "(for T = 3/2, those with τ_a close to ½)" is accurate. The other auditor's observation is right: my R6a had left T = 3/2 unaddressed.
- For 3/2 < T < 2 the text is my R6a unchanged: the claim is hedged and nothing is claimed.
- §12.5 ("For 1 < T ≤ 3/2 the obstruction is …") and §12.1 (R6b, "best upper bound proved here") are consistent with Remark 9.14(d).

**§1.10, "It found Lemma 9.10, Proposition 9.13, Corollary M and the write-up's forms of Lemma 9.9 (with the rate e^{−3γ/32}) and of the shells valid".**

- This is correct. The fifth-pass audit checked the write-up's E2 (rate e^{−3γ/32}), its E3, its countable shells, its E5 and E1.
- It takes up my optional O6 for Lemma 9.9 and the shells.
- Proposition 9.13 is still named without "the write-up's form". The restriction of its two-pass range to |x| < 2(2γ)^{1/2} is stated in the same paragraph and in the legend (R4), so this is not an error.

### (c) Nothing else changed

`git diff -U0 9fdb8d34 08437283 -- paper/chemotaxis-bound/main.tex` has ten one-line hunks. They are exactly the eleven replacements; R1a and R1b share line 1350:

| Line | Replacement |
|---|---|
| 328 | R2b |
| 347 | other audit's §1.10 change |
| 349 | R4 |
| 1350 | R1a, R1b |
| 1411 | R2a |
| 1456 | R3 |
| 1484 | R5 |
| 1490 | R6a |
| 1649 | R6b |
| 1695 | R6c |

The byte-for-byte reproduction in (a) excludes any other change.

### (d) Fresh build

Four pdflatex passes of the revised `main.tex` in a fresh /tmp directory give:

- 43 pages, 816047 bytes;
- 0 errors and 0 warnings;
- no undefined references;
- no overfull or underfull boxes;
- no '??' in the text;
- the acknowledgment sentence exactly once.

The pdftotext output of this build is identical to that of the working-tree `main.pdf`.
