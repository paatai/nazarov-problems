Curated by Paata Ivanisvili

# Paper audit 3 of `paper/turan-small-sets-2`: the three additions made after audits 1 and 2

22 December 2026, 06:56–07:06 PT. Version read: revision 1, `main.tex` md5 7a77cd3f180b4d3f11de04971a35b4b3. The auditor wrote none of the additions. Read: the whole paper, `STATUS.md`, `REVISIONS.md`, `diff_after_audits.diff`, and in the first paper [Iv1] the statements that are cited (Theorem A, Corollary 3.2, Remark 3.3, Propositions 10.2 and 10.3). Not opened: the two earlier audit reports with their programs, and the blind reconstruction. Taken as cited: the theorem of Halász (Theorem 2.1), Theorem 2.3, Lemma 2.5, Proposition 2.6; they were checked by both earlier audits.

## 1. Verdicts

| Addition | Verdict |
|---|---|
| A1: Proposition 4.4 (unions of m intervals, rate (m\|E\|)^{1/2}, factor (30n²)^m) | **CORRECT**; C = 468 is admissible |
| A1: Corollary 4.5 (Problem Q with B = Cω_φ^{1/2}) | **CORRECT** |
| A1: Remark 4.6 (linear rate at the centre) | **CORRECT** |
| A2: Corollary 1.6 with ψ, the example Λ ≤ \|E\|^{−a}n (a < 2), the condition in the abstract | **CORRECT** |
| A3: Remark 5.2 (exponents 1/4 and 1/6 in Theorem 1.5) | **CORRECT** |

No statement and no constant had to be changed. Two small changes of the text were made (Section 6). All three additions stay in the paper.

## 2. A1, own derivation

Write x = |E|, k ≤ m for the number of components of E, C_0 = log(2A).

**Reduction.** x = 0: E is finite and its complement in I is dense. mx > 1/16: C(mx)^{1/2} > C/4 ≥ C_0 if C ≥ 4C_0, and Lemma 2.5(i) needs only x ≤ 1/2.

**Maximal inequality, constant 2.** Let U be the union of all intervals K ⊂ I with |K| > 0 and μ(K) > λ|K|. Such a K can be enlarged a little to a relatively open interval with the same property, because μ(K)/λ > |K|. A compact F ⊂ U is covered by finitely many of them. In a minimal subcover no three intervals have a common point: of three such intervals, the one that starts first and the one that ends last cover the third. So |F| ≤ Σ|K_j| < λ^{−1}Σμ(K_j) ≤ 2μ(I)/λ. The constant 2 cannot be lowered: for a point mass the union has measure 2/λ.
With λ = 8m and k ≤ m marked points: at most 2m/(8m) = 1/4. With λ = 8x and total mass x: 1/4. As |I∖E| = 1−x ≥ 15/16 > 1/2 and the one-point components of I∖E are finitely many, a starting point t_0 in a component of positive length exists.

**Chain.** Between two consecutive components of E there is a component of I∖E, possibly a single point. So J_i is a closed interval that contains exactly i components of E up to end points, and J_k = I. The interval K_i contains t_0 and i+1 marked points, |K_i| ≤ |J_i| + x. By (4.6): i+1 ≤ 8m|J_i| + 8mx ≤ 8m|J_i| + ½. So 8m|J_i| ≥ i + ½ ≥ (i+1)/2, that is |J_i| ≥ (i+1)/(16m) ≥ 1/(16m) ≥ x ≥ |E^{(i)}|. For y ∈ E^{(i)} at distance d > 0 from J_i let a = d/|J_i| ≤ 1; the affine map that sends 0 to y and [a, a+1] to J_i gives |P(y)| ≤ 30n² exp(6n(d/|J_i|)^{1/2})‖P‖_{J_i}. If d = 0, then y ∈ J_i. On the component behind E^{(i)} we have |P| ≤ ‖P‖_{I∖E}, and ‖P‖_{J_0} ≤ ‖P‖_{I∖E} by continuity. All factors are at least 1, so the induction is correct and gives (30n²)^k ≤ (30n²)^m.

**Exponent.** Let i = max A_l. K_i contains all E^{(i')} with i' ∈ A_l, and |K_i| ≤ |J_i| + |E^{(i)}| ≤ 2|J_i| ≤ 2^{1−l}. By (4.6): #A_l ≤ 8m·2^{1−l} = 16m·2^{−l} and Σ|E^{(i')}| ≤ 8x·2^{1−l} = 16x·2^{−l}. With 1/|J_{i'}| < 2^{l+1}, Cauchy–Schwarz gives 2^{(l+1)/2}·16(mx)^{1/2}·2^{−l} = 16√2(mx)^{1/2}2^{−l/2}. The sum over l ≥ 0 is 16√2/(1−2^{−1/2}) = 32(√2+1) = 77.25… ≤ 78. So the exponent is at most 6·78·(mx)^{1/2}n, and C = max{468, 4C_0} = 468 (4C_0 = 25.8 for A = 316).

**Corollary 4.5.** ω_φ is non-decreasing and tends to 0, because yφ(1/y) = φ(t)/t with t = 1/y. Case m ≤ n/(log(n+2))²: m log(30n²) ≤ n log(30n²)/(log(n+2))² = o(n), and (m|E|)^{1/2} ≤ ω_φ(|E|)^{1/2}. Case m > n/(log(n+2))²: m|E| ≤ 1 gives |E| < (log(n+2))²/n, so |E| ≤ x_n and m|E| ≤ ω_φ(x_n); by (1.8) the exponent is log(Cn^{7/2}) + Cω_φ(x_n)^{1/3}n = o(n). Both numbers depend only on φ and n. For large |E| the function ω_φ may be infinite; only |E| < x_0 ≤ 1/2 is used.

**Remark 4.6.** |X| ≤ 1/64 and δ = 1/(128m): |X_δ| ≤ 1/64 + 2m/(128m) = 1/32 = ρ/32, δ ≤ ρ = 1, so (4.3) applies and n|X|/δ = 128·m|X|n. For |X| > 1/64: Lemma 2.5(i) on [−1,1] (|X|/2 ≤ 1/2), with C ≥ 64C_0.

## 3. A2, own derivation

τ = Λ|E|²/n ≤ ψ(|E|) + φ(n)/n. The function s ↦ s^{1/12} is increasing and subadditive on [0,∞), so τ^{1/12} ≤ ψ(|E|)^{1/12} + (φ(n)/n)^{1/12}, and max{a,b} ≤ a+b. This gives the displayed bound with the constant C of Theorem 1.5. ε_n ≥ 0, because C ≥ 1 (let |E| → 0 for a constant P), and ε_n/n → 0. B(x) = C(x^{1/6}+ψ(x)^{1/12}) is finite on (0,1] and tends to 0; x_0 = 1/2. Example: Λ ≤ |E|^{−a}n is the case ψ(x) = x^{2−a}, φ = 0. The conditions of [Iv1, Corollary 3.2] are special cases: (a) with ψ(x) = Kx², (b) because |E| ≤ 1; the rates quoted from there are right.

## 4. A3, own derivation

**Trivial ranges.** c = 2^{−24}: |E| > c gives v > 2^{−6}, τ > c gives v > 2^{−4}. In the remaining range v ≤ max{2^{−6}, 2^{−4}} = 1/16, so r = v² ≤ 1/256.

**Reduction to (5.4).** 6√(2r) = 6√2·v; n²·n^{1/2}|E|^{−1/2} < n^{5/2}·πn/√2, so the factor is again n^{7/2}.

**Random dilation.** Part (i) of the proof of Lemma 4.1 was derived again: for k ≥ 3 the probability is (4N/k)|F ∩ [3k/(4N), k/N]|; for given y the sum of 1/k runs over Ny ≤ k ≤ (4/3)Ny with Ny ≥ 9/4, at most Ny/3 + 1 ≤ (7/9)Ny terms, each at most 1/(Ny). So E#J_σ ≤ 2 + 4N|E|/r. **This needs neither N ≥ 16n nor (4.1)**, so it applies here with N ≥ 8n; the text now says so. Markov with the factor 4: #J_σ > 8 + 16N|E|/r has probability at most 1/4.

**Outermost points.** For k > N−8n+2: rσ(N−k)/N < 8nr/N = ℓ. V_σ^± ⊂ [s−r, s+r], since s + rσ − ℓ ≥ s − r/4. y ∈ V_σ^+ means that σ lies in an interval of length ℓ/r; the density of σ is 4. So E|E∩V_σ^+| ≤ 4ℓ|E|/r = αℓ/8, and each of the two events has probability at most 1/8. Together 1/8 + 1/8 + 1/4 = 1/2 < 1.

**Theorem 2.3 on V_σ^±.** α^{1/2} = (32|E|)^{1/2}/v ≤ √32·v < 6v. Λℓα/(n−1) = 256nΛ|E|/((n−1)N) ≤ 512Λ|E|/N, and Λ|E| = nτ/|E|; with N ≥ nτ/(|E|v³) this is at most 512v³, cube root 8v. So u ≤ 8v ≤ 1/2, and 7.2·8 = 57.6 ≤ 58. For τ = 0 the second number is 0 and N = 8n.

**Count.** N ≤ 8n + 1 + nτ/(|E|v³) ≤ 9n + nv³/|E| ≤ 10n/|E|. N|E|/r ≤ 9n|E|/v² + nτ/v⁵ ≤ 9nv² + nv ≤ 2nv, because 9v ≤ 9/16 < 1. So 2#J ≤ 16 + 64nv, and Proposition 2.6 (N ≥ 8n, J ⊂ {1,…,N−8n+2}) gives (5.4). For Corollary 1.6: τ^{1/6} ≤ ψ(|E|)^{1/6} + (φ(n)/n)^{1/6}.

## 5. Other sentences, numerics, literature

- *Sentences that refer to the additions* (abstract; Sections 1.1, 1.3, 1.4, 7.2 (2)): correct. For fixed m the order x^{1/2} in Proposition 4.4 is optimal, because the lower bound in Section 1.2 comes from one interval. The numbers quoted from [Iv1] agree with that paper.
- *Numerics* (evidence only; `code_audit3/`). `check_intervals.py`, exact rational arithmetic: 1791 random sets (up to 34 intervals: uniform, geometric, clustered, equal), 19436 chains with four rules for the next component; every inequality of Section 2 holds. The exceptional sets reach the bound 1/4; the largest value of the sum is 3.32(mx)^{1/2}. `check_better_exponents.py`: all inequalities of Section 4 for 264069 triples (n, |E|, τ), and the three expectations exactly for 120 sets, also for N = 8n. A direct test of the final inequalities would say nothing, since the constants are large.
- *Literature.* Searched again for A1 only (arXiv 4 queries, web 1): no bound of this type for unions of several intervals. The preprint of Zhang (cited) treats one gap at the end of an interval. "As far as we know, new" is adequate.

## 6. Changes made in `main.tex`

1. Section 1.3, sentence on novelty: Proposition 4.4 and Corollary 4.5 use "only (1.2), the theorem of Halász, (1.8) and an elementary covering argument". Before, (1.2) was missing; it enters through Lemma 2.5(i) for m|E| > 1/16.
2. Remark 5.2: "part (i) of the proof of Lemma 4.1, *which uses neither N ≥ 16n nor (4.1)*".

Result: `main.tex` md5 2f79c08f07ef2a0a4c5e8bd7b881a095, 14 pages, no warnings.
