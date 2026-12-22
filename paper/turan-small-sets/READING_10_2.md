Curated by Paata Ivanisvili

# Reading of the printed Section 10.2 (pp. 25–26) of version 2.1

**Result: correct, no mathematical error.** The independent reader required four small corrections. They are applied in version 2.1, revision 1, and the reader has confirmed the corrected text.

Text read: `main.tex` md5 6264d8a1e28c3d9368585b14a2570e45, `main.pdf` md5 33bd7378c4ddf807a91a900f10bd0b7e (version 2.1, 30 pages, 22 December 2026). Text now: `main.tex` md5 0d0c11ace74842da191b2562fb5d3b04, `main.pdf` md5 be419d2ae48021ebe49781c8c33c2a95 (version 2.1, revision 1).

**Who read what.**
- The deduction itself was checked before the text was printed: `targets/halasz-gap-inequality/audit_hostile_A.md`, Section 8 (VALID).
- *Reading A* (01:25–01:42 PT) is by the person who wrote the text of version 2.1. **It is not an independent reading.**
- *Reading B* (finished 01:42 PT; confirmation 01:51 PT) is by an independent reader, who had only the paper, the two pages of Halász and the paper of Lorch and Russell, and who did not know reading A or the audit. **This is the second reading that was asked for.**

## Reading A: line by line

| Place | Claim | Verdict and reason |
|---|---|---|
| (10.1) | Theorem 1 of Halász: \|f(0)\| ≤ 30k²e^{6k√a} max_{[a,a+1]}\|f\|, Re λ_j ≥ 0, 0 < a ≤ 1 | Agrees with the source, p. 259 (there n for k). His proof (pp. 261–269) was not seen. |
| (10.2) | the same for g ∈ 𝓔_k, any interval J, d = dist(t,J) ≤ \|J\| | Correct. J = [α,β], t < α: f(x) = g(t+\|J\|x) has k real frequencies, a = d/\|J\| ∈ (0,1], and [a,a+1] is mapped onto J. t > β: reflect. t ∈ J: trivial, as 30k² ≥ 1. |
| Sentence on [LR] | an inequality of this form with a smaller constant in the exponent, for real frequencies | Correct: Corollary 2.1 with k₀ = 2, n₀ = 1, d = 1: 3.77(n/√a)^{1/2}e^{3.29n√a}, 0 < a ≤ 1. |
| 10.2 (i), proof | J = [0,1−δ], d ≤ δ ≤ 1−δ | Correct; this is where δ ≤ 1/2 is used. J∖E ⊂ I∖E, and J∩E has at most the point 1−δ. For t ∉ E nothing is to be proved. |
| 10.2 (ii), proof | J is the longer of [0,a], [a+δ,1]; \|J\| ≥ (1−δ)/2 ≥ δ | Correct; (1−δ)/2 ≥ δ means δ ≤ 1/3. Then d ≤ δ and d/\|J\| ≤ 2δ/(1−δ) ≤ 1. |
| "In particular" | Problem Q for intervals E, B(x) = 6√(2x/(1−x)), ε_n = log(30n²) | Correct, with x₀ = 1/3: E lies in its closure [a,a+\|E\|]; use (ii). |
| 10.3, reduction | t_* ∈ E, \|[t_*,1]\| ≥ 1/2 | Correct; t ↦ 1−t preserves 𝓔_n and the number of intervals. |
| 10.3, count | k ≤ m | Correct: components of E∩[t_*,1] and of its complement alternate, and the first one contains t_*. |
| 10.3, first case | d_i ≤ η\|G_i\| | Correct. Here \|G_i\| > 0: otherwise d_i = 0 and G_i = {t_*}, but t_* ∈ E. The text does not mention this. |
| 10.3, recursion | d₁ ≤ x, d_{i+1} ≤ (1+1/η)d_i+x, d_i ≤ x(2+1/η)^{i−1} ≤ x(3/η)^{i−1} | Correct: between G_i and G_{i+1} there is exactly one component of E; (2+1/η)^{i−1} ≥ 1 absorbs the last x. |
| 10.3, k = 0 | 1/2 ≤ x is impossible | Correct: 4x = (η/3)^m ≤ 1/12. |
| 10.3, last chain | 1/2 ≤ d_k(1+1/η)+x ≤ x(3/η)^m+x ≤ 1/4+x < 1/2 | Correct: 1+1/η ≤ 3/η, k ≤ m, 3/η ≥ 1, and x(3/η)^m = 1/4 for x > 0. |
| 10.3, "Thus" | B(x) = 6√3(4x)^{1/(2m)} | Correct: 6√η; x₀ = 12^{−m}/4. |
| Case x = 0 | not excluded in the statement | The statement is trivial (E is finite), but the proof divides by η. Problem Q has \|E\| > 0. |
| Remark 10.4 | the number of components is unbounded for a family of counterexamples | Correct, by the definition at the beginning of Section 12 (n_ν → ∞, \|E_ν\| → 0). It even tends to infinity. |

**Verdict of reading A: correct.** Two omissions, which I had noted as optional, are required corrections in reading B: x > 0, and |G_i| > 0 in the first case.

**The proposition does not depend on an unread proof.** For real frequencies, (10.1) with the same constants 30k² and 6 follows from Corollary 2.1 of Lorch and Russell. *Derivation.* k = 1: |f| is constant. Let k ≥ 2 and s = 0.0232. If a ≥ s/k², then 3.77(k/√a)^{1/2} ≤ 9.7k ≤ 30k². If a < s/k², apply the corollary to the interval [s/k², 1+a] ⊂ [a, 1+a], whose length is at least 1−s/4; it gives |f(0)| ≤ 16k max|f| ≤ 30k² max|f|. Their proof was read in full by the auditor, by the author of the text and by the reader of reading B, who found another derivation (with k₀ = 1 and the constants 20k and 3.4); it quotes an extremal polynomial from Lachance, Saff and Varga (1979), which was not looked up.

## Reading B: the report of the independent reader (unchanged, except for the level of the headings)

End of reading: Tue Dec 22 01:42:12 AM PST 2026 (Pacific time)

### Referee report on Section 10.2, "Exceptional sets made of few intervals" (version 2.1, 22 December 2026)

**(a) Verdict: CORRECT WITH SMALL CORRECTIONS.** I found no mathematical error in (10.1), (10.2), Propositions 10.2 and 10.3 and Remark 10.4. To correct: the case x = 0 and an unchecked hypothesis in Proposition 10.3, and two badly worded sentences outside the section (abstract; item (4) of Section 12).

#### (b) Items checked

∣·∣ is a modulus or a length; [Hal], [LR] are cited as in the paper.

| Place | Claim | Verdict | Reason or own derivation |
|---|---|---|---|
| **1.** (10.1) | is Theorem 1 of [Hal] | correct quotation | p. 259: b_j, λ_j complex, "subject only to Re λ_j ≥ 0", n terms, ∣f(0)∣ ≤ 30n²e^{6n√a} max_{a≤x≤a+1}∣f∣, 0 < a ≤ 1. Same constants, range of a and interval; only n is renamed k. |
| **2.** (10.2) | follows from (10.1) by affine maps and reflection | correct | J=[α,β], ℓ=∣J∣, a=d/ℓ∈(0,1]. For t<α put f(x)=g(t+ℓx), for t>β put f(x)=g(t−ℓx); in both cases 0↦t and [a,a+1]↦J. The exponents ±iℓλ_j have real part 0, so (10.1) applies on both sides and the class E_k is invariant. t∈J (d=0) is outside (10.1) but trivial, since 30k² ≥ 1. |
| **3.** Sentence on [LR] | "an inequality of this form with a smaller constant in the exponent" | correct, but incomplete | Theorem 2: ∣y(0)∣ ≤ 2(kn+1)^{1/2} 2^{ank/d} μ_k^{3n} max_{[a,a+d]}∣y∣ with a free integer k ≥ 1; the choice of k gives Cor. 2.1: ∣y(0)∣ ≤ κ₀⁻¹(γ₀n√(d/a))^{1/2} 2^{γ₀n√(a/d)} max_{[a,a+d]}∣y∣ for n ≥ n₀, 0<a<3λ_{k₀}d/k₀². The exponent constant γ₀ log 2 is 3.40 for k₀=1 (range a<6d) and tends to 3.20 as k₀→∞, against 6. But the factor in front grows like (d/a)^{1/4} as a→0, unlike 30k²; the text does not say so. |
| **3.** Hypotheses in [LR] | "for real frequencies" | correct, and this restriction is needed | (14) reads e^{iα_j t} with min Re α_j=0: a misprint (for e^{α_j t}, or for max Im α_j=0). For n=1, α₁=iβ, a>0, β→∞ their (15) fails; for real α_j it is a mere normalization. I read their proofs: Theorems 1, 2 and Cor. 2.1 are right for real α_j. (Remark (b) fails as printed for k=n=1, m=1/2, but Theorem 2 needs only Theorem 1 with m=⌊na/d⌋.) |
| **4.** Prop. 10.2(i) | E at an end of I, δ ≤ 1/2 | correct | J=[0,1−δ]; d ≤ δ ≤ 1−δ=∣J∣ is exactly δ ≤ 1/2. J∩E ⊂ {1−δ} and ∣J∣>0, so J∖E is dense in J for open, closed, half-open, even arbitrary E. t∉E is trivial (factor ≥ 1). Reflection: P(1−t)∈E_n. |
| **4.** Prop. 10.2(ii) | E ⊂ [a,a+δ], δ ≤ 1/3 | correct | The two sides have total length 1−δ, so ∣J∣ ≥ (1−δ)/2, and this is ≥ δ exactly for δ ≤ 1/3. Hence d ≤ δ ≤ ∣J∣ and d/∣J∣ ≤ 2δ/(1−δ). If a=0 or a+δ=1, the degenerate side is not the chosen one, as ∣J∣ ≥ 1/3. |
| **4.** "In particular …" | Problem Q holds for intervals E | correct | Take δ=∣E∣, [a,a+δ]=closure of E, x₀=1/3. B ≥ 0, B(0+)=0, ε_n=log(30n²) ≥ 0 is o(n), all n ≥ 1. The text does not give x₀. |
| **5.** Prop. 10.3, reduction | t_*∈E, ∣[t_*,1]∣ ≥ 1/2, k ≤ m | correct | t_*∉E is trivial (this includes E=∅). Reflection keeps E_n and the number of components. As t_*∈E, each G_i follows a component of E, and these are different for different i. |
| **5.** First alternative | (10.2) with J = closure of G_i | correct, but a hypothesis is not checked | d_i ≤ η∣G_i∣ ≤ ∣G_i∣/4 gives d ≤ ∣J∣. But (10.2) needs ∣J∣>0, and G_i can be one point, e.g. E=[0,.1)∪(.1,.2]. Then d_i>0 because t_*∈E, so the alternative does not occur; the proof must say this. |
| **5.** Recursion, induction | d_i ≤ x(3/η)^{i−1} | correct | [t_*,inf G_1) and (sup G_i,inf G_{i+1}) each lie in one component of E. Step: (1+1/η)x(2+1/η)^{i−1}+x ≤ x(2+1/η)^i. Also 2+1/η ≤ 3/η iff η ≤ 1. |
| **5.** k=0, final chain | contradiction | correct for x>0 | 4x=(η/3)^m ≤ 12^{−m}, so x ≤ 1/48; this excludes k=0. d_k(1+1/η) ≤ x(3/η)^k ≤ x(3/η)^m=1/4, by k ≤ m and 3/η ≥ 1. |
| **5.** Case x=0 | allowed as printed | statement true, proof fails | η=0 and the proof divides by η. (E is finite, so the claim is trivial.) Add x>0. |
| **5.** "Thus Problem Q holds" | B(x)=6√3(4x)^{1/(2m)} | correct for each fixed m | 6√η=6√3(4x)^{1/(2m)} with x=∣E∣; x₀=12^{−m}/4. Both B and x₀ depend on m. |
| **6.** Remark 10.4 | unbounded number of components | correct | If E_ν had ≤ m components for infinitely many ν, then e^{c(n_ν−1)} < 30n_ν²e^{B(∣E_ν∣)n_ν} for these ν, impossible as ∣E_ν∣→0, n_ν→∞. So the number of components even tends to ∞. |
| **6.** Remark 10.4 | no periodic sums with period ≤ 1, given (1.2) | correct | Period τ ≤ 1 puts the active frequencies in (2π/τ)Z, 2π/τ ≥ 2π, and √n e^{2A(n−1)∣E_ν∣}=e^{o(n_ν)}. The proof of Prop. 10.1 is right, given (1.2) for q=2. |
| **6.** Remark 10.4 | density in windows | correct | It repeats the end of Remark 3.3, whose deduction from Theorem A is right. "Window" means a compact interval K⊂I containing a maximum point. |
| **6.** Section 12, item (4) | "for all large ν: … the number of components of E_ν is unbounded" | right in substance, wrong wording | Read for one ν at a time, as the list demands, this says "infinite", which is not proved. Proved: for fixed m, more than m components for all large ν. |
| **7.** Abstract | "we deduce it from a theorem of Halász" | misleading | The sentence before is "The question is equivalent to an L² inequality", so "it" reads as the L² inequality. Section 10.2 proves only (1.1), the inequality for suprema. |
| **7.** Sections 1.3, 1.4 (last list), 1.5 | intervals; bounded number of intervals; unbounded number of components | consistent | They claim no more than Propositions 10.2 and 10.3. |
| **7.** Section 1.6 | [LR] "improved the constant"; Prop. 10.2 is "a reformulation" | consistent | The first holds for real frequencies, with the extra factor of item 3. The second: (i) with δ=a/(1+a) gives back (10.1) for real frequencies, but not for Re λ_j ≥ 0. |
| **7.** Section 1.7, last two sentences | the deduction was checked | consistent, but leaves a question open | Nowhere does the paper say whether the proof in [Hal] was checked, although Prop. 10.1 is called conditional for exactly that reason. |
| **8.** Language, notation | | see (c), (d) | k is the number of terms in (10.1), (10.2) and the number of gaps in the proof of Prop. 10.3; a is the distance in (10.1) and an endpoint in Prop. 10.2(ii); "4x ≤ (η/3)^m" is an equality; "family of counterexamples" is defined only in Section 12. |

**Extra question in item 3: YES**, but not by direct substitution. Take n₀=k₀=1: λ₁=2, γ₀=2√6, κ₀=1/2, range a<6d. Put c=γ₀ log 2=3.3957… and r=(2ck)^{−2} ≤ 0.0217. After multiplication by some e^{iμt}, Corollary 2.1 for k terms reads
(∗) ∣f(0)∣ ≤ 2(γ₀k)^{1/2}(d/a)^{1/4} e^{ck√(a/d)} max_{[a,a+d]}∣f∣.
- r ≤ a ≤ 1: use d=1. The factor is at most 2(γ₀k)^{1/2}r^{−1/4}=2(2cγ₀)^{1/2}k < 11.6k, so ∣f(0)∣ ≤ 11.6k e^{3.4k√a} max_{[a,a+1]}∣f∣.
- 0 < a < r: use a'=r(1+a)/(1+r), d'=(1+a)/(1+r). Then a'/d'=r, a'+d'=1+a and a'>a, so [a',a'+d']⊂[a,a+1], and (∗) gives ∣f(0)∣ ≤ 2(2cγ₀)^{1/2}e^{1/2}k max_{[a',a'+d']}∣f∣ ≤ 19.1k max_{[a,a+1]}∣f∣.

Both bounds are ≤ 30k²e^{6k√a} max_{[a,a+1]}∣f∣ for all k ≥ 1. With d=1 alone the comparison fails for a < 3.8·10⁻⁴k⁻⁶, because of a^{−1/4}. So for real frequencies 20k and 3.4 can replace 30k² and 6 in all of Section 10.2, and, granting [LR], the section does not depend on the unavailable pages of [Hal].

#### (c) Required corrections

1. Proposition 10.3, statement (x=0).
   - old: `Let $m\ge1$, let $E\subset I$ be a union of at most $m$ intervals`
   - new: `Let $m\ge1$ and $x>0$, let $E\subset I$ be a union of at most $m$ intervals`
2. Proposition 10.3, proof (one-point components).
   - old: `If $d_i\le\eta|G_i|$ for some $i$, then~\eqref{eq:Zt}`
   - new: `If $d_i\le\eta|G_i|$ for some $i$, then $|G_i|>0$ (a one-point component has $d_i>0$, because $t_*\in E$), and~\eqref{eq:Zt}`
3. Abstract.
   - old: `we deduce it from a theorem of Hal\'asz`
   - new: `we deduce a positive answer from a theorem of Hal\'asz`
4. Section 12, item (4).
   - old: `the number of components of $E_\nu$ is unbounded (`
   - new: `for fixed $m$, $E_\nu$ has more than $m$ components (`

#### (d) Optional improvements

1. [LR] sentence. Old: `with a smaller constant in the exponent.` New: `with the smaller constant $2\sqrt6\log2<3.4$ in the exponent, but with the factor $2(2\sqrt6\,k)^{1/2}(|J|/d)^{1/4}$ in place of $30\,k^2$; applied to a subinterval of $J$ when $d$ is small, it implies~\eqref{eq:Zt}.`
2. Use n for the number of terms in (10.1), (10.2) (and in 1). Old: `\sum_{j=1}^kb_je^{\lambda_jx}`, `30\,k^2e^{6k\sqrt a}`, `for every $g\in\cE_k$`, `30\,k^2e^{6k\sqrt{d/|J|}}`. New: `\sum_{j=1}^nb_je^{\lambda_jx}`, `30\,n^2e^{6n\sqrt a}`, `for every $g\in\cE_n$`, `30\,n^2e^{6n\sqrt{d/|J|}}`.
3. (10.2), case d=0. Old: `is at most $|J|$,` New: `is at most $|J|$ (for $t\in J$ the inequality is trivial),`
4. Give x₀. Old: `with $E$ an interval, with $B(x)=` New: `with $E$ an interval, with $x_0=\frac13$, $B(x)=`. Old: `Thus Problem~Q holds, with $B(x)=6\sqrt3` New: `Thus, for every fixed $m$, Problem~Q holds, with $x_0=\frac14\,12^{-m}$, $B(x)=6\sqrt3`
5. Old: `Note that $4x\le(\eta/3)^m<1$.` New: `Note that $4x=(\eta/3)^m<1$.`
6. Remark 10.4 can be sharper. Old: `must have an unbounded number of components;` New: `(defined in Section~\ref{sec:gap}) must have an unbounded number of components, in fact at least $c'\log(1/|E_\nu|)$ of them for all large $\nu$, where $c'>0$ depends only on~$c$;` Proof: with N components, x=∣E_ν∣ and η=3(4x)^{1/N} ≤ min{1/4, c²/144}, Prop. 10.3 bounds the ratio by 30n²e^{cn/2}, impossible for large ν; so N > log(1/(4x))/log(3/min{1/4, c²/144}).
7. Section 1.6. Old: `improved the constant in the exponent,` New: `improved the constant in the exponent for real frequencies, with a factor that depends on~$\delta$,`. Old: `is a reformulation of \cite[Theorem~1]{Hal}` New: `is a reformulation of \cite[Theorem~1]{Hal} for real frequencies`
8. Beginning of Section 10, if it is true that the proof in [Hal] was not checked. Old: `follow from an inequality of Hal\'asz.` New: `follow from a published inequality of Hal\'asz, whose proof we did not check; for real frequencies it also follows from \cite[Corollary~2.1]{LR}.`
9. No change needed, but the proof of Prop. 10.3 uses only η ≤ 1. With the total length of the components of E (≤ x) one gets d_i+∣G_i∣ < (1+1/η)^i x and 1/2 < (1+1/η)^m x, so η=2(2x)^{1/m} ≤ 1 suffices.

#### (e) Not checked

- The proof of Theorem 1 of [Hal] (only pp. 259–260 were available); by the extra question it is not needed for real frequencies.
- Lemma 1 of [LR], quoted there from Lachance, Saff and Varga; a numerical test for degrees 1 to 6 agrees with it.
- Zhang's theorem, (1.2) and [Na00], the statements on novelty and on the literature in Sections 1.3 and 1.6, and who made the check mentioned in Section 1.7.
- Theorem A, Lemma 1.1 and Lemma 2.2 (used by Remark 3.3 and by the definition in Section 12) were taken as stated.
- Numerical test of the constants above and of the gap argument (140 000 random configurations, one-point gaps and components included): no discrepancy.

## Confirmation by the same reader

Text read: version 2.1, revision 1, in the form `main.tex` md5 7e88d3771b66c55fe6b9747a2a87fdc8.

End of reading: Tue Dec 22 01:51:15 AM PST 2026 (Pacific time)

**Verdict: CONFIRMED WITH REMARKS.** Every changed sentence is correct. No correction is still required; one clarification is recommended in (2).

- **(1) First paragraph of Section 10: correct.** For real frequencies the inequality does follow from [LR, Corollary 2.1], see (2), so Propositions 10.2 and 10.3 do not depend on the inaccessible proof. Remark: the paragraph does not say whether the proof in [LR] was checked. I read it in the first round; it is right for real frequencies, granting Lemma 1 there, which is quoted from Lachance, Saff and Varga.
- **(2) Sentences after (10.2): correct for 0 < d ≤ |J|.** Corollary 2.1 with k₀=n₀=1 gives exactly 2√6 log 2 = 3.3957 and the factor 2(2√6 n)^{1/2}(|J|/d)^{1/4}, for all d < 6|J|. It implies (10.2): let r=(7n)^{-2}. If d ≥ r|J|, the factor is at most 11.8n ≤ 30n². If d < r|J|, the subinterval J' of J with the same far end and dist(t,J')=r|J'| gives |g(t)| ≤ 19.1n sup_J|g|. So the remark on the subinterval is right. For d=0 the factor is undefined and [LR] assumes a positive distance; nothing is lost, because (10.2) is trivial for t∈J, but the sentence should give the range of d (see below).
- **(3) Values of x₀: both correct.** 10.2: |E| ≤ 1/3 is exactly the condition of part (ii) with δ=|E|. 10.3: η ≤ 1/4 holds exactly for x ≤ 12^{-m}/4.
- **(4) One-point components: correct and complete.** |G_i|=0 would force d_i ≤ 0, but d_i>0; so (10.2) is used only for intervals of positive length.
- **(5) Remark 10.4: correct.** By Proposition 10.3, for each m only finitely many E_ν have at most m components, since |E_ν|→0 and n_ν→∞. Optional: "(defined in Section 12)" stands next to "Problem Q" but refers to "family of counterexamples".
- **(6) Item (4) in Section 12: correct.** After "for all large ν" it says exactly what is proved, in the same form as items (2), (3) and (5), and it agrees with Remark 10.4 and Section 1.5.
- **(7) Letter n: consistent.** (10.1), (10.2), the class E_n, the sentence on [LR] and both proofs use n for the number of terms. In Section 10.2, k now means only the number of gaps G_1,…,G_k. The only other E_k in the paper is in Lemma 2.11, which has its own k.
- **Other changes** (abstract, Section 1.6 twice, x>0, 4x=(η/3)^m, "for t∈J the inequality is trivial", date): correct. The list of differences is complete, and the printed pages agree with the source.

**Required corrections:** none. Nothing in the text depends on the two suggestions that were not adopted.

**Recommended in (2)** (range of d, and the parameters that give the two constants, which are not displayed in [LR]):
- old: `For real frequencies, the inequality of Lorch and Russell \cite[Corollary~2.1]{LR} has the smaller constant`
- new: `For real frequencies and $0<d\le|J|$, the inequality of Lorch and Russell (\cite[Corollary~2.1]{LR} with $k_0=n_0=1$) has the smaller constant`

## What was done

| Item of reading B | Done |
|---|---|
| (c) 1–4 (required) | applied |
| (d) 1–5, 7, 8 (optional) | applied, 1 and 8 in shorter words |
| (d) 6 | in part: the number of components tends to infinity. The lower bound of order log(1/|E|) is a new statement and is not in the paper. |
| (d) 9 | not applied |
| Confirmation, recommendation in (2) | applied literally |
| Confirmation, remark in (5) | "(defined in Section 12)" is replaced by "as defined in Section 12" |

The last two changes were made after the confirmation; they are the only difference between the confirmed text and the present one. Exact old and new text: `REVISIONS.md`, section "Version 2.1, revision 1".
