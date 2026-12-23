Curated by Paata Ivanisvili

# Hostile audit A of `havin-log-integrability` (N128, Havin's question on log-integrability for Zygmund-lacunary spectra)

Audited file: `constructor_A.md`, md5 `93f84b24ab7dd072f8275785729f1b64` (unchanged during the audit). Started 15:29 PT, first version 15:33 PT, this version 15:53 PT, Monday 21 December 2026.
The blind reconstruction of this target was not opened.

## 1. Verdicts

| result | verdict | novelty |
|---|---|---|
| Lemma 1 (a)–(d), Lemma 2 (i)–(iii), Lemma 3 | **VALID** | tools (Lagrange interpolation, Erdős–Turán sets) |
| **Theorem 1**: a B₂-set Λ and 0 ≠ f ∈ C^∞(𝕋), spec f ⊂ Λ, ∫log(1+1/|f|)dμ = ∞ | **VALID** | NEW AS FAR AS WE CAN TELL (the analogue under a density condition only is classical, see 5) |
| Theorem 1, explicit primes: ∫φ(1/|f|)dμ = ∞ if φ(x) ≥ c log x/log log log x | **VALID** | NEW AS FAR AS WE CAN TELL |
| **Corollary 2** (rapidly decreasing cyclic vectors supported on B₂-sets) | **VALID** | NEW AS FAR AS WE CAN TELL (immediate from Theorem 1 and the classical criterion) |
| **Theorem 3** (for every integer s ≥ 2 a Λ(2s)-set and f with ∫log^{s−1}(1+1/|f|)dμ = ∞) | **VALID** | NEW AS FAR AS WE CAN TELL (density analogue classical, see 5) |

No gap was found. There is no mathematical fix. Four editorial fixes (citations, one missing hypothesis in the proposed sheet text, credit) are in Section 6; all are carried out in the sheet texts.
**Havin's question is settled:** its second half has a negative answer. Section 7 contains an optional strengthening of Theorem 3 to all real p > 2 (not part of the audited claims).

## 2. What exactly was asked (sources opened)

* Nazarov 1992, scan from Math-Net.Ru, pp. 117, 118, 121, 122, 123 read as page images. Page 118: "Можно ли в тех же условиях гарантировать, что ∫_𝕋 φ(1/|f|) < +∞, где φ — некоторая фиксированная функция φ : (0,+∞) → (0,+∞) и
  lim_{x→+∞} φ(x) = +∞? А нельзя ли взять φ(x) = log(1+x), как в случае аналитических функций?" The conditions are: Λ ⊂ ℤ, every nonzero integer has at most M representations as a difference of elements of Λ, f ∈ L²(𝕋), spec f ⊂ Λ. The quotation
  on the sheet is correct. Two-sided Λ is explicitly allowed (Λ ⊂ ℤ), and "как в случае аналитических функций" shows that the one-sided case was understood to be trivial.
* Nazarov 1995, TeX source read completely (a copy of the archived file; the web archive itself was offline during the audit). Corollary 3: under the conditions of Theorem 2 (R(Λ) < ∞ **and** DΛ a Λ(p)-set) with p > 4, a sequence in ℓ²(ℤ) that vanishes outside Λ is not cyclic for the shift; the reason given is that a = 0 or
  ∫|log|Σa_kz^k||dμ < ∞. The quotation in Corollary 2 is correct. The preprint contains no statement on failure of log-integrability.
* So Theorem 1 with M = 1 answers the second question as it was asked. The function f can even be taken in C^∞, and one f works for all φ in the statement.

## 3. The proof, step by step (everything re-derived)

**Lemma 1.** (a) and (b): correct, also for M = 1. (c): the two ratios are bounded by (a) factor by factor (|l−k| ≥ 2, so all denominators are positive). The bookkeeping was redone and also checked against exact products for all M < 40 and all k:
the product equals 2Γ(M+¾)²/((k+½)Γ(a+¾)Γ(b+¾)) with a+b = 2M−1; Γ(a+¾)Γ(b+¾) ≥ Γ(M+¼)² and Γ(M+¾)² ≤ (M+¼)Γ(M+¼)² are midpoint convexity of log Γ. The bound 2(M+¼)/(k+½) ≤ (4/3)(M+¼) ≤ 2M holds for M ≥ 1.
(d): correct. The point is that the ℓ_n(t) are real, so the rotation e^{iα} may be taken inside; the remainder formula is applied to one real function, for fixed (t,x). For t ∈ F both sides vanish.

**Lemma 2.** (i) 0 ∉ F by Lemma 1(a), so ℓ_n(t) = ℓ_n(0)Π(1−t/l) is legitimate, |a_j| ≤ e_j(1/|l|) ≤ S^j/j!, and only j ≥ q contributes. (ii), (iii): |t−n_k| ≤ Q/2+Q(|k|+½) uses D ≤ Q/2; Π_{k∈𝒦}(|k|+1) = (2^M M!)²; 4^M/C(2M,M) ≤ 2M+1. Correct.
Tested with exact arithmetic on 120 random polynomials, with Q = 2D included.

**Lemma 3.** All five cases were re-derived; the inequalities are strict with a large margin. The shift D+1 is needed (case (2,0), k+l = 0: without it the property fails in 132 of 144 random tests), the oddness of k is needed (case (2,1)). In case (2,2) one needs
2(p−1) < 4p, then k+l = k'+l' in ℤ, then 2kl ≡ 2k'l' with p odd, and |k| ≤ 2M−1 ≤ (p−1)/2. The union was tested with exact integer arithmetic for 510 random pairs (Λ',p) with 6 ≤ D < 40, p as small as possible included. The union over all i of
an increasing sequence of B₂-sets is a B₂-set, because a relation involves at most four elements.

**Section 5, order of choice.** Given f_{i−1} (hence D_{i−1}, q_{i−1}, M_{i−1}), only p_i is chosen. (A2) contains M_{i−1}, not M_i, so there is no circularity; its left side is O(p_i^{2−q_{i−1}}log^{q_{i−1}}p_i), and q_{i−1} ≥ 3 is used exactly here (q₀ = 3 in the first step; a zero of order 2 would not be enough for this estimate).
* *Later blocks do not spoil earlier arcs:* ‖g_j‖_A ≤ 2^{−j−1}e^{−M_{j−1}} and M_{j−1} ≥ M_i for j > i, so the tail is at most 2^{−i−1}e^{−M_i} uniformly on 𝕋.
* *f ≠ 0:* the blocks lie in |n| > 2p_i, so 0 ∉ F_i and f̂(0) = 5.
* *C^∞:* (A3) gives ‖g_i‖_A ≤ 84e p_i^{2−q_{i−1}/5} while |n| ≤ 2p_i² on F_i, and q_{i−1} = 2M_{i−1} → ∞. Correct. (With the explicit primes even |f̂(n)| ≤ C exp(−c|n|^{1/6}).)
* *Divergence:* μ(J_i) = 1/(4πep_i), p_{i+1} > 4D_i > 8p_i, the sets J_i∖J_{i+1} are disjoint, M_i ≥ p_i/5: every scale contributes at least 3/(80πe).
* *Explicit primes:* all inequalities checked by hand and in ball arithmetic ((A2) at i = 1: 0.1002 < 0.25 at p₁ = 10⁶; the remaining ones have huge margins). log log M_i = O(i) follows from log p_{i+1} ≤ log 2+3log p_i.

**Corollary 2.** Correct. h = fḡ ∈ L¹ has ĥ(−n) = 0 for n ≥ 0, so h ∈ H¹; log|f| ≥ log|h|−log⁺|g| where h ≠ 0; f ≠ 0 a.e. by Zygmund's theorem (R(Λ) = 1).

**Theorem 3.** r_k < Q/(4s) because 4s(p−1) < 4sp−1. B_s-property: no carries, since all digit sums are at most s(p−1) < b; Newton's identities need p > s; |k| < p/2 lifts the congruence to ℤ. (7.1) is correct. S_i ≤ (5+log M_i)/Q_i with Q_i ≥ 8p_i, so (A1'), (A2), (A3') can be satisfied.
The blocks lie in {2^{a_i} ≤ |n| < 2^{a_{i+1}}}, a₁ < a₂ < …. M_i^{s−1}μ(J_i) ≥ (20s)^{−(s−1)}/(πe).
*Marcinkiewicz's theorem.* The original paper was opened (Studia Math. 8 (1939), 78–91, Théorème 1): |λ_ν| ≤ M and Σ_{ν=2^α}^{2^{α+1}−1}|λ_ν−λ_{ν+1}| ≤ M for all α imply that f ↦ Σλ_νA_ν(x) is bounded on L^r, r > 1. The multiplier T_ε is real and even, equals ε_i on dyadic blocks, and the sum
contains one jump, at the end of the block, so M = 2, uniformly in ε. The theorem is stated for real series; apply it to Re h and Im h. The constant term is harmless. In Zygmund's book it is in Vol. II, Ch. XV, §4 (the table of contents gives §4 "Theorems on the partial sums of S[f], f ∈ L^r, 1 < r < ∞"; a 1969 paper in Trans. Amer. Math. Soc. quotes
p. 232); the citation in the report is right. The theorem number inside §4 was not checked in the book.
Khintchine, Minkowski in L^s, and the passage to L² by Fatou are correct.

**Numerics (own code, `code_audit_A/`).** Two steps of the construction with p₁ = 31, p₂ = 7507 (3774 frequencies, B₂ verified): on grids of 21 points max log|f₂| = −30.0 on J₁ (needed: −8) and −3937.7 on J₂ (needed: −1877). One step for Theorem 3 with s = 3, 4. The constructor's script was rerun: all checks pass.

## 4. Consistency with known positive theorems

* *Nazarov 1993* (log^{1/2−ε}; C(E,Λ) ≤ exp(B/μ(E)^{2+ε})): the set {|f| ≤ e^{−M_i}} contains an arc of measure ≍ 1/M_i, far below the allowed M_i^{−1/(2+ε)}. No conflict.
* *Mandelbrojt's theorem for arcs* (α = ½: C(J,Λ) ≤ exp(B/|J|)): on J_i we need exp(c/|J_i|), so the example is at the critical order at every scale, as it must be.
* *Nazarov 1995, Sartori 2023* (DΛ a Λ(p)-set, p > 4): DΛ has ≥ c p_i² elements in [−4p_i²,4p_i²], so by Rudin's bound it is not a Λ(p)-set for any p > 2. So there is no conflict with Corollary 3 of the 1995 preprint either.
* *One-sided spectra:* Λ is unbounded in both directions. For one-sided blocks max|ℓ_n(0)| grows like 4^M (computed: 7·10², 6·10⁶, 7·10¹⁴, 3·10³¹ for M = 7, 14, 28, 56, against < 0.7 in the two-sided case), and the construction breaks down there, as it should.
* *Theorems on small negative Fourier coefficients* (log|f| ∈ L¹ under a quasianalytic one-sided decay condition): f̂ decays only like exp(−c|n|^{1/6}), a non-quasianalytic rate. No conflict.
* *Sidon and Hadamard-lacunary sets:* |Λ∩[−2p_i²,2p_i²]| ≥ p_i/3, far more than C log p_i. No conflict.
* *A misprint in the literature that could be quoted against the theorem:* a 2013 thesis (arXiv:1310.7542, §2.3) says that exp(D/m(E)^{2+ε}) "implies the logarithmic integrability of such lacunary series for every power less than 2". This should read ½: the bound gives
  m{|f| < e^{−t}} ≤ Ct^{−1/(2+ε)}. Taken literally the sentence is false by Theorem 1.

## 5. Novelty and credit

*Searches (21 December 2026).* Web searches: non-integrable logarithm for lacunary/Zygmund/B₂/Λ(p) spectra; Havin's question; deep zero and sparse spectrum; sharpness of Mandelbrojt's theorem; cyclic vectors of the bilateral shift with sparse support; quantitative Zygmund and Mikheev theorems; Kislyakov's conjecture. arXiv listing: eight queries
("log-integrability", 27 titles, read; the others 0 or 1 hit). Bibliographic database: partly rate-limited (one query answered, 12 hits, none relevant beyond Nazarov–Nishry–Sodin, Sartori and lecture notes of 2026). Read: Nazarov 1992, 1995; Levin–Livshits 1941 (§1); Erdős–Turán 1941; Marcinkiewicz 1939 (§2).
Searched by keywords, relevant passages read: Havin's survey (2000/2001), arXiv:1301.0529, 1310.7542, 2101.06985, 2603.21950, 2604.24900. Not accessible: the book of Havin and Jöricke, Belov's paper (abstract only), Nazarov 1993 (Corollary 3.7 is used as quoted verbatim in the source summary P005). Not opened: Rudin 1960 (Theorem 3.5, as on the audited sheet N127) and
Halberstam–Roth (Theorem 8 of Ch. II is quoted in this form in SIAM J. Discrete Math. 32 (2018), p. 411).
**No paper with Theorem 1, Corollary 2 or Theorem 3 was found.**

*What is classical and must be credited.*
1. Deep zeros and sparse spectra: Mandelbrojt (1937 book); sharpness by Mandelbrojt and Wiener (1936); Levin and Livshits, Mat. Sb. 9(51) (1941), 693–711; real proof by Belov (1976).
   Levin and Livshits (§1, pp. 696–700, read in the scan) construct, for every regular density of order < 1, a function f ≢ 0 with that density of frequencies and the critical zero. For N(t) ~ Bt^{1/2} it satisfies ∫_{|x|<α}|f| ≤ e^{−A/α} for all small α, hence log|f| ∉ L¹. So it was known in substance that the
   density condition |Λ∩I| ≤ C|I|^{1/2}, which follows from R(Λ) < ∞, does not suffice. The same with N(t) ~ Bt^{2/p} gives the density analogue of Theorem 3 for every p > 2. Their spectra are regular and do not satisfy R(Λ) < ∞ (Erdős's argument for B₂-sequences, Halberstam–Roth, *Sequences*, Ch. II, Theorem 8,
   works for R(Λ) < ∞ and for two-sided sets). So Theorem 1 is not a consequence.
2. The blocks: Erdős and Turán (1941), sets {2pk+[k²]_p}; their paper also mentions B₂-sequences with lim sup A(n)/√n > 0 (confirmed). B_s-sets as Λ(2s)-sets: Rudin (1960).
3. The criterion for cyclic vectors of the bilateral shift is classical; the reformulation for sparse supports is in Nazarov 1995.
4. The positive half of the question: Nazarov 1992, 1993.

## 6. Fixes (editorial; none concerns a proof)

* **F1 (Section 7, citation).** Replace "by the Marcinkiewicz multiplier theorem [Zyg, Vol. II, Ch. XV, §4]" by "by the Marcinkiewicz multiplier theorem (J. Marcinkiewicz, *Sur les multiplicateurs des séries de Fourier*, Studia Math. 8 (1939), 78–91, Théorème 1; [Zyg, Vol. II, Ch. XV, §4]), applied to Re h and Im h; the sum of |λ_ν−λ_{ν+1}| over a dyadic block is at most 2".
* **F2 (Section 12, item (2) of the proposed text).** Replace "This cannot happen when $D\Lambda$ is a $\Lambda(p)$-set, $p>4$" by "This cannot happen when $R(\Lambda)<\infty$ and $D\Lambda$ is a $\Lambda(p)$-set for some $p>4$".
* **F3 (Sections 9 and 12, credit).** Replace the sentence "For regular spectra with about N^{1/2} points in [−N,N] for all N one expects from the sharpness constructions zeros of size exp(−c/|x|), hence log|f| ∉ L¹ (we know these constructions only from §§1.3.5 and 2.4 of Havin's survey and did not check the exact statements)." by "Levin and Livshits
  (Mat. Sb. 9(51) (1941), 693–711, §1) construct functions f ≢ 0 with about Bt^{1/2} frequencies in [0,t] for all large t and ∫_{|x|<α}|f| ≤ e^{−A/α} for small α, hence log|f| ∉ L¹; the sharpness of Mandelbrojt's theorem goes back to Mandelbrojt and Wiener (C. R. Acad. Sci. Paris 203 (1936), 34–36, 233–234)."
* **F4 (Section 8).** The sentence "For s < 1 the arcs J_i contribute only Σ_iM_i^sμ(J_i) ≍ ΣM_i^{s−1} < ∞ to ∫log^s(1/|f|)" needs an upper bound for log(1/|f|) on J_i∖J_{i+1}, which is not proved. Replace it by "The lower bounds on the arcs J_i give no information for s < 1, since ΣM_i^sμ(J_i) < ∞." (It is not used, and it is not in the sheet texts.)

*Other statements for sheets.* The sentence proposed for N133 is correct; a more precise form: "By N128 the power s = 1 is not possible, even for one function f and R(Λ) = 1." On the sheet N128 the item "What remains open" in Section "Previous results" must be changed; the replacement text is in the header of `n128_text.tex`.

## 7. Optional strengthening: Theorem 3 for every real p > 2 (auditor's remark, needs its own check before use)

**Claim.** For every real p > 2 there are a Λ(p)-set Λ ⊂ ℤ and f ∈ C^∞(𝕋), f ≢ 0, spec f ⊂ Λ, with ∫log^{(p−2)/2}(1+1/|f|)dμ = ∞. So (b)_p does not imply (c)_p for any p > 2 (N127).

*Blocks.* Let K(F) be the best constant in ‖h‖_p ≤ K‖h‖₂, spec h ⊂ F. For every M ≥ 1 there are an integer Q with c_pM^{(p−2)/2} ≤ Q ≤ C_pM^{(p−2)/2}, and integers 0 ≤ r_k < Q/2 (k odd, |k| ≤ 2M−1) with K({Qk+r_k}) ≤ C_p. Proof: let L be the least integer with (1−δ)^L ≤ ½, where n = 2ML, δ = n^{2/p−1}; since δL = (2M)^{2/p−1}L^{2/p},
L ≤ 1+(2M)^{(p−2)/2}, and since −log(1−δ) ≤ 2δ log 2 for δ ≤ ½, also L ≥ 2^{−p/2}(2M)^{(p−2)/2} when δ ≤ ½, that is, for all large M. Put Q = 2L, I_k = {Qk,…,Qk+L−1}, and let S ⊂ ⋃I_k contain every point independently with probability δ. By Bourgain's theorem in the form with independent selectors (Bourgain, Acta Math. 162 (1989), 227–245; Talagrand, Acta Math. 175 (1995), 273–300, (2.7); apply it to positive and negative frequencies and to cosines and sines separately)
𝔼K(S) ≤ C_p. If S∩I_k ≠ ∅, let n_k be a uniformly chosen point of S∩I_k, otherwise of I_k. By symmetry n_k is uniform on I_k and independent of the event S∩I_k ≠ ∅, which has probability ≥ ½. Thinning these events gives a random set 𝒦' of indices k, each with probability ½, independent, and independent of all n_k, with {n_k : k ∈ 𝒦'} ⊂ S. So
𝔼K({n_k : k ∈ 𝒦'}) ≤ C_p. The complement of 𝒦' has the same joint law with (n_k), hence 𝔼K({n_k}) ≤ 2C_p. ∎

*Construction.* Start with f₀ = (1−e^{ix})^{q₀}, q₀ > 4/(p−2) an integer, f̂₀(0) = 1, and run Section 5/7 with these blocks, M_i → ∞ fast: Lemma 2 gives ‖g_i‖_A = O(M_i^{2−q_{i−1}(p−2)/2}log^{q_{i−1}}M_i) for fixed f_{i−1}, and the exponent is negative because q_{i−1} ≥ q₀. The remaining steps (smoothness, |f| ≤ e^{−M_i} on |x| ≤ 1/(eQ_i),
M_i^{(p−2)/2}/Q_i ≥ c_p, the Λ(p)-property of the union by Marcinkiewicz, Khintchine and Minkowski in L^{p/2}) are the same as in Theorem 3.

*Text for item (6) of N127 if this is adopted:* "\emph{The $\varepsilon$ in \textup{(i)} is necessary.} For every $p>2$ there are a $\Lambda(p)$-set $\Lambda\subset\Z$ and a function $f\in C^\infty(\mathbb T)$, $f\not\equiv0$, $\mathrm{spec}\,f\subset\Lambda$, with $\int_{\mathbb T}\log^{\frac{p-2}2}(1+\frac1{|f|})\,d\mu=\infty$. So (b)$_p$ does not imply (c)$_p$."

## 8. Files

* `code_audit_A/n128_text.tex`: full section "Our progress" for N128 (theorem, two further results, complete compressed proof of the theorem, credit, what remains), replacement lines for the top of the sheet and for "Previous results", eight bibliography entries.
* `code_audit_A/n127_text.tex`: item (6) for N127, with its sentences for "Proof in brief" and "Credit", one bibliography entry.
* Both were compiled in copies of the sheets under /tmp: N128 6 pages, N127 5 pages; no overfull boxes, no undefined references. The status lines, the disclosure sentence and the "Audit record" lines are left to the coordinator.
* `code_audit_A/check_*.py`, `remark_*.py`, `check_outputs.txt`: independent checks (evidence only, not used in the proofs).
