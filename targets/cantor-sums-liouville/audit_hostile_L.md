Curated by Paata Ivanisvili

# N189/N190, target cantor-sums-liouville, constructor L (final): hostile audit

Audited file: EX/targets/cantor-sums-liouville/constructor_L_final.md, md5 e950aa8e603741ede1db23e5867e56df.
Started: Tuesday, 29 December 2026, 09:26 PM PT. Files n189L_blind* are not opened.

## 0. Verdict per claim (FINAL)

Audited: constructor_L_final.md, md5 e950aa8e603741ede1db23e5867e56df. All proofs are correct, except the last inference in Proposition 4 ("nowhere dense in Q", issue 3). One sentence in a commentary is false as well (issue 5). **The main claim (1) is not new**, and (4) is a consequence of known theorems.

| Claim | Proof | Novelty | Issues |
|---|---|---|---|
| (1) Theorem 1, Remark 1.1 | **VALID** | Theorem 1: **KNOWN** (B. Solomyak 1997, Remark 2, same range). Remark 1.1: not found, elementary | 1, 6, 8 |
| (2) Lemma 2, Theorem 3 | **VALID**; the four counts 2145, 71873, 832499, 12249 repeated exactly with two own programs | Lemma 2 and the method: **KNOWN** (Lalley 1997). The four pairs: not found | 2 |
| (3) Lemma 5, Proposition 4 | **VALID WITH FIXES**: "nowhere dense in Q" is false for general compact Q; the rest is right | not found, elementary | 3, 7 |
| (4) Proposition 6, Lemma 6.1 | **VALID**; d_a+d_b > 1 and Theorem E are superfluous | **consequence of known theorems** (Salem; Senge–Straus; Nguyen); for PV pairs already on the sheet N190 | 4, 5 |

The text does not decide any case of N190(a) or N189, and it does not claim to.

## 1. Table "step – what was checked – result"

| Step | What I checked | Result |
|---|---|---|
| Section 1, (1.1)–(1.3) | blocks of q and p digits, a^q = b^p = r, K ⊂ ∪(x+r^nK), K ⊂ [0,2], dimension identity | OK |
| Theorem 1 | a, b < 1/2; the two block words with the same value 1−r; #T ≤ 2^{p+q}−1; the end points of the range | OK (coprimality is not needed) |
| bound of the excess in Section 2 | −log(1−x) ≤ x/(1−x), numerically for m = 2,…,8 | OK |
| Remark 1.1 | coefficient comparison at the exponents pj, qi, pqk; case p = 1 | OK; number of polynomials = (2^{p+q}−1)^n for 7 triples (p,q,n) |
| "well-known open problem" after Remark 1.1 | literature | no reference given; see issue 6 |
| Lemma 2 | submultiplicativity, (N_nr^n)^k → 0; θ^{npq}P_n ⊂ ℤ[θ] | OK |
| Theorem 3 | minimal polynomials irreducible, θ Pisot (by hand); a, b < 1/2, d_a+d_b > 1, (2^{p+q}−1)r > 1, N_n < θ^{npq} with rational bounds for θ | OK, all four counts exact (Section 4) |
| Lemma 5 | embeddings σ with σ(θ) ≠ θ; cases α or β rational; the converse | OK |
| Proposition 4 | bound of p+q from η; bound of p, q from the smallest PV number; closed curves; limits | OK, except "nowhere dense in Q" (issue 3) |
| (S) Salem's theorem | range 0 < ξ < 1/2, affine change of variable, 1/a transcendental or algebraic non-PV included | OK |
| (E) Theorem E | quoted correctly from the current sheet N190 (branch state e23ed82f7) | OK, but not needed (issue 4) |
| Lemma 6.1 | absolutely convergent Fourier series of φ_0, uniformity in the shift s and in real T ≥ T_0, open intervals | OK |
| Proposition 6 | T_k real, shift by T_ky_0, both PV ⇒ algebraic ⇒ decay | OK |
| Meaning paragraphs | "every known proof … type H" | false as written for commensurable logarithms (issue 5) |
| References | Siegel 1944, Zerner 1996, Eroğlu 2007 | first two OK; the sheet N190 does not quote Eroğlu (issue 7) |

## 2. Issues (fatal / to be fixed / cosmetic), with the text of every fix

No fatal issue in a proof. Issues 1, 2 and 4 change what may be claimed as new.

**1. (to be fixed – credit; decisive for novelty) Theorem 1 is known.** B. Solomyak, *On the measure of arithmetic sums of Cantor sets*, Indag. Math. (N.S.) 8 (1997), 133–141, Remark 2 after Theorem 1: for λ = γ^{p/q} the set K_γ+K_λ is a union of 2^{p+q}−1 translated copies of γ^p(K_γ+K_λ), so it is a null set for γ ∈ [2^{−(p+q)/p}, (2^{p+q}−1)^{−1/p}). With r = γ^p this is the condition of Theorem 1, end points included. He adds that all known exceptions lie on curves λ = γ^θ, θ rational, and that results on expansions with deleted digits suggest exceptions on these curves beyond the arcs. The coincidence is called folklore by Y. Peres and P. Shmerkin (Ergodic Theory Dynam. Systems 29 (2009), after (4)). Replace the heading and the first bullet by:
"**Theorem 1 (B. Solomyak 1997, Remark 2; the coincidence is folklore).** … We include the short proof."
Replace in Meaning (i) "(The sheet had only a=b.)" by "This is known since Solomyak (1997); the sheet mentions only a = b." The word "universal resonance" should not be presented as a discovery.

**2. (to be fixed – credit) Lemma 2 and the method of Theorem 3 are known.** Add before Lemma 2: "Lemma 2 is the argument of S. P. Lalley (Trans. Amer. Math. Soc. 349 (1997), 4355–4365, Propositions 1 and 2) for expansions with deleted digits in a Pisot base; see also S.-M. Ngai, Y. Wang (J. London Math. Soc. 63 (2001), 655–672: finite type) and, for sums of self-similar sets with commensurable logarithms, K. Jiang (Indag. Math. 27 (2016), 684–701). A null set C_a−λC_b with Pisot base and d_a+d_b > 1, but λ ≠ 1, is in M. Pourbarat, arXiv:1306.5880v10, Propositions 5 and 6 (a = φ^{−3}, b = φ^{−2}, λ = 2/φ). That exceptions beyond the arcs of Theorem 1 should exist at λ = 1 was suggested by Solomyak (1997). New as far as we know are only the four explicit pairs."

**3. (to be fixed – false half-sentence) Proposition 4: "NN is nowhere dense in Q".** False for general compact Q: let Q = {(t,t²): 0.36 ≤ t ≤ 0.377}. Then d_a+d_b ≥ 1.017 on Q and 1/8 ≤ t² < 1/7, so NN = Q. Replace by: "NN is nowhere dense in ℝ² (hence nowhere dense in Q if Q is the closure of its interior)", and the last sentence of the proof by "A finite union of closed curves in (0,1)² has empty interior in ℝ²." The conclusions drawn from it (no dense set of these null pairs in an open set, no irrational limit) remain true. (The hypothesis min(a,b) ≥ c is automatic for compact Q ⊂ (0,1/2)².)
The same half-sentence is in blind_statements_L.md.

**4. (to be fixed – superfluous hypothesis, wrong emphasis, credit) Proposition 6.** The proof is correct, but Theorem E (a long, unrefereed proof) and d_a+d_b > 1 are not needed: for two PV numbers with log b/log a ∉ ℚ the decay of μ̂_aμ̂_b is a known theorem, quoted on the sheet N189 itself (H. G. Senge, E. G. Straus, as reported by Nazarov, Peres and Shmerkin; K. D. Nguyen 2026). For PV pairs the conclusion is already Remark (4) in Section B of the sheet N190. Replace Proposition 6 and its proof by:
"**Proposition 6′.** Let 0 < a, b < 1/2, let λ ≠ 0 be real and c > 0. Suppose that (i) 1/a or 1/b is not a PV number, or (ii) log b/log a ∉ ℚ and λ is algebraic (for example λ = 1). Then there is T_0 such that for all real T with |T| ≥ T_0 the set T(C_a+λC_b)+ℤ meets every interval of length c. *Proof.* Let ν be the law of x+λy, x and y independent with the laws μ_a, μ_b. Then |ν̂(ξ)| = |μ̂_a(ξ)||μ̂_b(λξ)|. In case (i) one factor tends to 0 by Salem's theorem (S), and the other is at most 1. If 1/a and 1/b are PV numbers and (ii) holds, then ν̂(ξ) → 0 by K. D. Nguyen, arXiv:2604.18875, Theorem 1.6, with f_1(u) = (1−a)u, f_2(u) = (1−b)|λ|u; for λ = 1 this is due to Senge and Straus (Period. Math. Hungar. 3 (1973), 93–100; see the introduction of Nazarov–Peres–Shmerkin). Since supp ν = C_a+λC_b, Lemma 6.1 gives the claim. ∎ No condition on d_a+d_b is needed. The statement is a direct consequence of known theorems (a set that carries a measure whose Fourier transform tends to 0 is not of type H)."
Note that Theorem 1.2 of Nguyen is not enough, because the dilations 1−a and 1−b are different. Nguyen's paper is an unrefereed preprint, too; for λ = 1 one can keep Theorem E as a second reference.

**5. (to be fixed – false sentence) Section 5, Meaning: "Every known proof that a sum of two central Cantor sets with dimension sum >1 is a null set … shows that T_k(C_a+λC_b)+Z misses a fixed interval".** Theorems 1 and 3 of the same text are such proofs and show nothing of this kind; if 1/a or 1/b is not PV (almost all pairs of Theorem 1), there are no such gaps at all (Proposition 6′ in issue 4). Insert "with log b/log a ∉ ℚ" after "dimension sum >1", also in item (ii) of "Meaning for the printed questions".

**6. (small) After Remark 1.1: "Whether such sets always have positive measure is a well-known open problem".** Give a reference or write: "For the natural measures the answer is no: K. Simon and L. Vágó (Proc. Amer. Math. Soc. 147 (2019), 1971–1986) have singular homogeneous self-similar measures of similarity dimension >1 without exact overlaps. We know no such set of measure zero." I found no source for the statement about sets.

**7. (small) Wrong reference, end of Section 4:** the sheet N190 does not quote Eroğlu. Write "as quoted in Nazarov–Peres–Shmerkin, Section 5, and in Peres–Shmerkin, after (4)". There the result is H^{d_a+d_b}(C_a+C_b) = 0 for all a, b with d_a+d_b ≤ 1. I could not check the number "Theorem 2.13".

**8. (cosmetic) Assessment in Section 6.** Proposition 6 is weak evidence: all but countably many null pairs of Theorem 1 have no gaps modulo 1 either. So absence of gaps does not speak for positive measure. Say this.

## 3. Own derivation of the deciding points

**3.1 Theorem 1 = Solomyak's Remark 2.** Let λ = γ^{p/q}, r = γ^p = λ^q. Split the digits of K_γ into blocks of p, those of K_λ into blocks of q: K_γ+K_λ = ∪(τ+r(K_γ+K_λ)) over 2^p·2^q sums τ of block values. All ones in the first block and zeros in the second: 1−γ^p = 1−r; the other way round: 1−λ^q = 1−r. So at most 2^{p+q}−1 different τ, dim ≤ log(2^{p+q}−1)/log(1/r) < 1 iff r < 1/(2^{p+q}−1); d_γ+d_λ = log 2^{p+q}/log(1/r) ≥ 1 iff r ≥ 2^{−(p+q)}. This is both texts, with (γ,λ) = (t^q,t^p). (Example of the text: λ = γ², γ ∈ [8^{−1/2},7^{−1/2}).)

**3.2 Lemma 5.** α^q = β^p, xq+yp = 1, θ = α^yβ^x gives θ^p = α, θ^q = β. If σ(θ) ≠ θ, then σ moves α or β. If σ(α) ≠ α, |σ(θ)|^p = |σ(α)| < 1. If σ(α) = α and σ(β) ≠ β, then |σ(β)|^p = |σ(α)|^q = α^q > 1, against |σ(β)| < 1. Complete, also if α or β is an integer.

**3.3 Proposition 4.** For Theorem 1 pairs η ≤ d_a+d_b−1 < 1/((2^m−1)log(2^m−1)), m = p+q, so m is bounded. For PV pairs θ_0^{max(p,q)} ≤ 1/c. So NN lies on finitely many curves, closed in (0,1)²; limits in the compact set Q ⊂ (0,1/2)² stay on them. Without η the curves accumulate only at d_a+d_b = 1. OK apart from issue 3.

**3.4 Lemma 6.1 and transcendental ratios.** ∫φ_0(Tx−s)dν = κ+Σ_{m≠0}φ̂_0(m)e(−ms)ν̂(mT); the sum is at most Σ|φ̂_0(m)||ν̂(mT)|, independent of s, and → 0 by dominated convergence as T → ∞ through the reals. φ_0 is continuous with support in [−c/2,c/2], so φ_0(Tx−s) > 0 puts Tx in the open interval modulo 1. Transcendental a or b fall under (S); algebraic non-PV numbers (Salem numbers, non-integers) too. OK. Example against issue 5: a = 0.365, b = a² (1/a = 200/73): null by Theorem 1, and for the five tested values T = 50, 200, 800, 3000, 12000 the largest gap of T(C_a+C_b) modulo 1 is below 0.0002.

## 4. Own exact counts (n189L_audit_code; written without code_L)

Method 1 (own_counts.py): all 2^{n(p+q)} words as a sumset U+V of the two one-sided sets in ℤ[X]/(P), 64-bit integer coordinates with a proved overflow bound, equality by sorting. θ is enclosed by rational bisection, so N_n < θ^{npq}, 2^{p+q} > θ^{pq}, 2^{p+q}−1 > θ^{pq} and θ^p, θ^q > 2 are proved without floating point. Method 2 (more_checks.py): recursion with sorted arrays; further n.

| (p,q), P | N_n for n = 1, 2, … | first n with N_n < θ^{npq} | N_nr^n there | dim_H(C_a+C_b) ≤ |
|---|---|---|---|---|
| (1,2), x²−3x+1 | 7, 49, 327, **2145**, 13911, 89633, 575271 | 4 | 0.97191 | 0.9844 |
| (1,2), x³−2x²−x−1 | 7, 49, 311, 1921, 11767, **71873**, 438599 | 6 | 0.96514 | 0.9927 |
| (3,4), x³−x²−1 | 111, 9801, **832499** | 3 | 0.87929 | 0.9907 |
| (2,5), x²−x−1 | 123, **12249**, 1168163 | 2 | 0.80974 | 0.9678 |

All numbers of the text are confirmed, and so are the side remarks: N_n = 31^n, n ≤ 4, for t = 3^{−1/2}, (2,3); N_nr^n → 1.20711 for θ = 1+√2, (1,2); excess 0.0686 at the end of the arc (1,2).

## 5. Does it answer the question of the sheets; what stays open

No, and the text says so. N190(a) and N189 concern log b/log a ∉ ℚ; nothing is decided there. What the text contributes: (a) the condition log b/log a ∉ ℚ cannot be weakened to a ≠ b: true, but known since 1997; (b) four explicit null pairs at λ = 1 beyond Solomyak's arcs, which confirm his expectation; (c) an elementary remark on where these null pairs can accumulate (Proposition 4); (d) no gaps of fixed size modulo 1 at large scales if log b/log a ∉ ℚ: a consequence of known theorems. After Theorem E the open case is still: a, b ∈ E, at least one transcendental.
*Recommendation for the sheet N190.* It quotes Solomyak (1997) only for the almost-everywhere theorem and only at second hand. Add to "Previous results":
"\item \textbf{Exceptions with commensurable logarithms (refereed).} B.~Solomyak \cite[Remark~2 after Theorem~1]{Sol97}: let $p,q\ge1$ be coprime, $b=a^{p/q}$ and $2^{-(p+q)}\le a^p<(2^{p+q}-1)^{-1}$. Then $d_a+d_b\ge1$, but $\mathrm{Leb}(C_a+C_b)=0$, because two of the $2^{p+q}$ pieces of size $a^p$ coincide. So in (a) the condition $\log b/\log a\notin\mathbb Q$ cannot be weakened to $a\ne b$. He expected further exceptions on these curves. Examples (exact count of distinct pieces, method of Lalley \cite{Lal}): $(a,b)=(\varphi^{-2},\varphi^{-4})$ and $(\varphi^{-2},\varphi^{-5})$ with $\varphi=\frac{1+\sqrt5}2$."
(Entry for the bibliography: S. P. Lalley, β-expansions with deleted digits for Pisot numbers β, Trans. Amer. Math. Soc. 349 (1997), no. 11, 4355–4365.) Theorem 3 can be added as a small remark of this project. Theorem 1 and Proposition 6 should not be listed as own results.

## 6. Novelty and credit

*Read:* Peres–Shmerkin (arXiv 0705.2628v2), Nazarov–Peres–Shmerkin (arXiv 0905.3850v1), Pourbarat (arXiv 1306.5880v10), the abstracts and relevant statements of Lalley 1997, Keane–Smorodinsky–Solomyak 1995, Ngai–Wang 2001, Jiang 2016, Simon–Vágó 2019, Nguyen 2026. *Solomyak 1997:* the publisher's PDF was not accessible to me; I read Remark 2 in the indexed full text of the journal page (with recognition errors in the formulas). The range is reconstructed from it; it agrees with the proof in 3.1, and Pourbarat (closing remarks of arXiv 1306.5880v10) describes the same curves for λ = 1 with a reference to "Remark and Figure 2" of Solomyak's paper. Please compare once with the printed page before it is quoted verbatim.
*Known:* Theorem 1 (Solomyak 1997); the coincidence (folklore); Lemma 2 (Lalley 1997); the decay behind Proposition 6 (Salem; Senge–Straus; Nguyen); that a set of type H carries no probability measure whose Fourier transform tends to 0 is classical.
*Not found in print:* the four pairs of Theorem 3 at λ = 1; Remark 1.1; Proposition 4. All three are elementary. I found no other paper on null sums C_a+C_b at λ = 1 with d_a+d_b > 1; the unpublished manuscript of M. Keane and M. Smorodinsky, On the morphology of sums of Cantor sets (1990; so cited by Peres and Solomyak, Trans. Amer. Math. Soc. 350 (1998)), which according to Solomyak treats the case b = a², was not accessible. So the first two pairs of Theorem 3 (b = a²) could be in it.

## Log
- 09:26 PM PT start, text copied.
- 09:30 PM PT text, both sheets (branch state e23ed82f7) and code read. Own exact counts (own_counts.py: all words as a sumset, sorting, rational bounds for theta): 2145, 71873, 832499, 12249 confirmed, N_n < theta^{npq} proved with rational numbers.
- 09:31 PM PT LITERATURE, decisive: B. Solomyak, Indag. Math. 8 (1997) 133-141, Remark 2 after Theorem 1, contains Theorem 1 of the text with the same range gamma in [2^{-(p+q)/p}, (2^{p+q}-1)^{-1/p}); Peres-Shmerkin 2009 call the coincidence folklore (after (4)). Senge-Straus (quoted in NPS p.1-2): Fourier transform of mu_a*mu_b tends to 0 unless 1/a,1/b Pisot and log b/log a rational: makes Proposition 6 independent of Theorem E and of d_a+d_b>1.
- 09:34 PM PT second own algorithm (more_checks.py) reproduces the counts and gives N_n for larger n; Remark 1.1 checked by counting polynomials for 7 triples; Lalley 1997 (Prop. 1, 2) = Lemma 2; Pourbarat arXiv 1306.5880 (versions 2013-2016): PV pairs with commensurable logarithms, a null example with golden base at lambda=2/gamma, and a reference to Solomyak's Remark 2; Nguyen arXiv 2604.18875, Theorem 1.6 (not 1.2: the dilations 1-a and 1-b are different): proof of the decay needed in Prop. 6 for two Pisot numbers. Eroglu is not on the N190 sheet (wrong reference in Section 4).
- 09:35 PM PT issues 1-8 with texts and Section 3 written
- 09:36 PM PT Section 0 FINAL; publisher's page of Solomyak 1997 gives the abstract only (noted in Section 6)
- 09:37 PM PT two more searches (Keane-Smorodinsky manuscript 1990: unpublished; no further paper on supercritical null sums at lambda=1 found)
- 09:38 PM PT finished
