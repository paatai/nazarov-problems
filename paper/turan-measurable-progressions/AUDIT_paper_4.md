Curated by Paata Ivanisvili

**Verdicts: paper 1 ACCEPT WITH FIXES; paper 2 ACCEPT WITH FIXES.**
- Paper 1: `EX/integration/n129v4/paper/turan-canonical-mean`, version 0.9, main.tex md5 7d781e365fcb6867ed5373b868061aa6.
- Paper 2: `EX/integration/n129v4/paper/turan-measurable-progressions`, version 2 (draft), main.tex md5 5e19e3b3ed585e9d496214c71245ac34.

Auditor 2. The report of auditor 1 was not read. Started 30 December 2026, 10:06 (Pacific time), finished 10:35.

# Audit of the two drafts of n129v4 (Turán's lemma on measurable sets)

## 0. Summary
**Paper 1 (turan-canonical-mean, version 0.9): ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 5 (issues 1 to 5), cosmetic 3 (issues 6 to 8). Every statement is correct as printed, with the printed constants, and every proof is complete. I derived all steps of Sections 2 to 9 myself, with special care for the parts that only one reader had checked: the number 0.11 in Proposition 3.6, Sections 5, 6, 7 in the new arrangement, Lemma 8.3, Lemma 8.4, Theorem 1.3, Theorem 1.4 and the constant 9. No theorem, lemma, proof or constant has to be changed. The five minor issues concern the abstract (it promises a little more than Theorem 1.4), two sentences on zeros in discs (Tijdeman, Novak), a wrong source for [S] in STATUS.md, and a missing predecessor of Theorem 1.1(a).

**Paper 2 (turan-measurable-progressions, version 2): ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 2 (P1, P2). Section 11 is correct, also Corollary 11.8 in its new form. The two issues are sentences in Section 1: missing conditions for the factor e^{o(n)}, and the constants of paper 1 are not mentioned where Nazarov's 316 is called the best known one.

What the verdict does not cover: Sections 2 to 8 and 10 of paper 2 (unchanged, final since version 1.3), and the sources listed as "not opened" in Section 8. The proof of Theorem 1.1(c) needs a computer for one inequality in two real variables (Lemma 7.4); two independent programs give the same bound 2.18745<2.18822.

## 1. Paper 1 (turan-canonical-mean): verdict per statement
| statement | verdict | remark |
|---|---|---|
| Theorem 1.1(a), (b) | VALID | from Theorem 1.2 and Lemma 2.4; for the history see issue 5 |
| **Theorem 1.1(c), constant 9** | VALID | derived by me; needs the computation in Lemma 7.4, repeated with my own program |
| Theorem 1.2 | VALID | |
| **Theorem 1.3 (mixtures)** | VALID | derived by me, with the two examples |
| **Theorem 1.4 (what is left)** | VALID | derived by me; the abstract describes it too loosely (issue 1) |
| Lemmas 2.1–2.5, (2.1)–(2.3) | VALID | |
| Lemmas 3.1–3.3, Proposition 3.4, Lemma 3.5 | VALID | |
| **Proposition 3.6, the number 0.11** | VALID | minimum of the bound: 0.1135 for y≥1, 0.1269 for y≤1 |
| Theorem 4.1, Lemma 4.2 (simplified), Proposition 4.3 | VALID | |
| **Section 5:** Lemmas 5.1–5.4, Proposition 5.5 | VALID | |
| **Section 6:** Lemmas 6.1, 6.3–6.6, Proposition 6.2, Remark 6.7 | VALID | issue 6 is cosmetic |
| **Section 7:** Lemmas 7.1–7.4 | VALID | |
| Lemmas 8.1, 8.2 | VALID | issue 7 is cosmetic |
| **Lemma 8.3 (runs)** | VALID | derived by me |
| **Lemma 8.4 (changes)** | VALID | derived by me; the case N=0 is missing (issue 8, cosmetic) |
| Remarks 9.1, 9.2 | correct | |
| Section 1.6 (literature) | two corrections | issues 2 and 3 |
| Quoted lemmas of [L3], [L4], [L5], [S] | say what is used | compared with the final versions in the repository; STATUS.md names a wrong folder for [S] (issue 4) |

Bold = the parts that only one reader had checked.

## 2. Paper 1: issues, with old and new text
FATAL: none. MAJOR: none. Every old text below occurs exactly once in main.tex (checked by a script), unless another file is named.

**Issue 1 (MINOR, abstract, last sentence; claims too much).** Theorem 1.4 does not say that only the inequality (1.1) for these sums is left. What is needed is (1.4), the inequality with the canonical mean at an end point; it is stronger, and (1.1) for these sums would not be enough for the proof.
- Old: `For the question whether $4$ is sufficient for all sets as $n\to\infty$, only sums whose frequencies have a spread between $\kappa n/|I|$ and $Kn/|I|$ are left, with an absolute constant $K$.`
- New: `For the question whether $4$ is sufficient for all sets as $n\to\infty$, it is enough to prove the inequality with the canonical measure for sums whose frequencies have a spread between $\kappa n/|I|$ and $Kn/|I|$, with an absolute constant $K$.`

**Issue 2 (MINOR, Section 1.6, "Zeros in discs"; wrong credit).** Tijdeman's radius does decrease with m. By Hayman's paper (opened: Theorem A there is [Ti, Theorem 2]) it is min{n^{−2},24^{−2}}/σ, n=m+1; Hayman has max{0.025, 0.15n^{−1/2}}/σ.
- Old: `For the radius $c/\sigma$, which does not grow with $m$, the statement is classical: see Tijdeman \cite{Ti} and Hayman \cite[Theorem~7]{Ha}, who has $c=0.025$.`
- New: `For smaller discs the statement is classical. Tijdeman \cite[Theorem~2]{Ti} has the radius $\min\{(m+1)^{-2},24^{-2}\}/\sigma$ (quoted from \cite{Ha}), and Hayman \cite[Theorem~7]{Ha} has the radius $0.025/\sigma$, which does not depend on $m$.`

**Issue 3 (MINOR, same place).** The equivalence with Novak's theorem needs complex exponents (his A and B are complex); Theorem 4.1 is proved for them.
- Old: `says that a sum of $m+1$ exponentials with frequencies in $[-\sigma,\sigma]$ has at most $m$ zeros`
- New: `says that a sum of $m+1$ exponentials $e^{\nu_jz}$ with complex numbers $|\nu_j|\le\sigma$ has at most $m$ zeros`
- Old: `for all $N$ and all diagonal matrices $A,B$ of norm at most $1$.`
- New: `for all $N$ and all complex diagonal matrices $A,B$ of norm at most $1$.`

**Issue 4 (MINOR, STATUS.md, table "Results that are quoted without proof", row (9.1); main.tex, proof of Theorem 1.4).** STATUS.md names the wrong paper for [S]. The folder `paper/turan-small-sets-2` proves only special cases and says in a note that the general answer is in another paper. The bibliography of main.tex is right: "Turán's lemma with a small exceptional set", version 1, is `paper/small-exceptional-sets`, and its Corollary 1.2 is exactly what is used (no term o(n)).
- STATUS.md, old: `[S] paper/turan-small-sets-2 (final 1, md5 557b22d492f917967854bd39876e1ffa)`
- STATUS.md, new: `[S], Corollary 1.2, paper/small-exceptional-sets (final 1, md5 e70763daad7cd56437f16b6c62642ae3)`
- main.tex, old: `By \cite{S} there is a function $\mathcal B$`
- main.tex, new: `By \cite[Corollary~1.2]{S} there is a function $\mathcal B$`

**Issue 5 (MINOR, Section 1.1; history).** The direct predecessor of Theorem 1.1(a) is not mentioned: for every η>0 the constant 4+η is sufficient if |E|≤δ(η)|I|. This is a report of the project; [L4, Section 1.3] quotes it.
- Old: `For measurable sets the best constant so far was $21$ \cite{L3}.`
- New: `For measurable sets the best constant so far was $21$ \cite{L3}, and $4+\eta$, for every $\eta>0$, if $|E|/|I|$ is smaller than a number that depends on $\eta$ (an earlier report of this project, see \cite[Section~1.3]{L4}).`

**Issue 6 (cosmetic, proof of Lemma 6.6, Case 2).** If 2b is the left end point of an interval of E, then E∩[0,2b] has an isolated point, and Lemma 2.5 is not stated for such a set.
- Old: `Let $A=E\cap[0,2b]$ and $\beta=w_E(E\setminus A)$.`
- New: `Let $A$ be the set $E\cap[0,2b]$ without its isolated point, if there is one, and $\beta=w_E(E\setminus A)$.`

**Issue 7 (cosmetic, proof of Lemma 8.2).** [L4, Lemma 6.2] and Lemma 8.1 need that the midpoints lie in conv Λ.
- Old: `We divide $\Lambda$ into lists $\Lambda_1,\dots,\Lambda_q$ in intervals of length $\kappa_1n$,`
- New: `We divide $\Lambda$ into lists $\Lambda_1,\dots,\Lambda_q$ in intervals of length at most $\kappa_1n$ that are contained in $\conv\Lambda$,`

**Issue 8 (cosmetic, proof of Lemma 8.4).** The case Λ∖Λ'=∅ is missing.
- Old: `Let $\mu_1,\dots,\mu_N$ be the elements of $\Lambda\setminus\Lambda'$, $1\le N\le\eta n$, and`
- New: `We take $\eta\le\eps$. If $\Lambda\setminus\Lambda'$ is empty, then $\HL\subset H_{\Lambda'}$, and there is nothing to prove. Otherwise let $\mu_1,\dots,\mu_N$ be its elements, $1\le N\le\eta n$, and`

## 3. Paper 2 (turan-measurable-progressions, version 2): verdict per statement
| statement | verdict | remark |
|---|---|---|
| Theorem 11.1 (all three cases, each coefficient, sum of all) | VALID | K=2 also for a whole number of periods, see 5.1 |
| Lemma 11.2, Lemma 11.3 | VALID | |
| Lemma 11.4 | VALID | log 2−2G/π=0.110025, r(0.7)=0.02750 |
| Proposition 11.5 | VALID | equality for (1+e^{iDt})^{n−1} and sublevel sets, confirmed numerically |
| Remark 11.6 | correct | threshold D\|I\|=2.79371 |
| Theorem 11.7 | VALID | [L3, Lemma 4.3] says what is used |
| **Corollary 11.8 (one reader so far)** | VALID | derived by me, both claims, also m=0 |
| Changes in the abstract, 1.1, 1.3 ("One period"), 9 | correct | |
| Change in 1.2 (last paragraph) | VALID WITH FIX | issue P1 |
| Section 1.3 ("General frequencies"), not changed | out of date | issue P2 |

Sections 1 to 10 were compared with version 1.3 (md5 3bc8e244…) by diff: apart from the places named above only the new references [AV], [L3], [L4], [Pr] and Section 11 are new.

## 4. Paper 2: issues, with old and new text
FATAL: none. MAJOR: none. Every old text occurs exactly once in main.tex.

**Issue P1 (MINOR, Section 1.2, last sentence of the new paragraph; conditions missing).** Theorem 11.7 alone does not give a factor e^{o(n)}: its factor contains S and 1/|E|. The clean statement is Corollary 11.8.
- Old: `Moreover, a small number of arbitrary additional frequencies does not matter, up to a factor $e^{o(n)}$ (Theorem~\ref{thm:adding}).`
- New: `Moreover, if the spread is at most $s_0n/|I|$ and $|E|\ge\delta_0|I|$ with fixed $s_0$ and $\delta_0$, then $o(n)$ arbitrary additional frequencies do not matter, up to a factor $e^{o(n)}$ (Theorem~\ref{thm:adding} and Corollary~\ref{cor:almost}).`

**Issue P2 (MINOR, consistency with paper 1; Section 1.3, "General frequencies", and Section 1.1).** The two papers appear together, and paper 1 proves the constant 9 for all sets and 4 for small sets. Section 9 says the second fact, Section 1 neither.
- Old: `For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know.`
- New: `For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know. In the companion paper \cite{L4} we prove \eqref{eq:nazarov} with $A=9$ for all sets, and with $A=4$ if $|E|\le\delta_0|I|$ with an absolute constant $\delta_0>0$.`
- Old: `For shorter intervals and frequencies with gaps we do not know the best constant.`
- New: `For shorter intervals and frequencies with gaps we do not know whether $A=4$ is possible for all sets.`

## 5. Optional improvements
**5.1 (paper 2, Theorem 11.1).** K=2 holds with the same proof if D|I| is any multiple of 2π. Old: `Suppose that $D|I|=2\pi$ and $K=2$,` New: `Suppose that $D|I|\in2\pi\N$ and $K=2$,` and in the proof, old: `If $D|I|=2\pi$, then $\ell=|I|$, $N=1$, and` new: `If $D|I|\in2\pi\N$, then $N\ell=|I|$, and`
**5.2 (paper 1, after Theorem 1.3).** "New are … the changes": for (d) the paper [L4, Corollary 1.6] already admits o(n) additional and o(n/log n) missing elements. Better: "changes of a small proportion of the elements".
**5.3 (paper 1, Lemma 7.4).** The program finds the largest cell value at s=2.11, not at s=2.1 (the exact function has its maximum at 2.1).
**5.4 (both).** Friedland's paper is accepted by J. Fourier Anal. Appl. according to his web page. In paper 2 the reference [L4] has no version number.

## 6. Notes: what was derived again, step by step
### Paper 1
**Section 1.** Remarks after Theorem 1.1: 2e from (x−a)^{n−1}, correct; A_n ≥ 4·2^{−1/(n−1)}, correct; the example (e^{2πix}−1)^{n−1}: quotient (n−1)(γ−log 4), γ=1.50605 (recomputed), correct. "By the maximum principle also for other zeros": the function log|b−w|−∫log|x−w|dw_E is subharmonic outside [0,1], usc at [0,1] and 0 at ∞: correct.

**Section 2.** Lemma 2.1: (a)–(d) derived again (sum of the roots ey+const; largest mass (4/π)arcsin√(σ/2)≤√σ; χ and its branch): correct. Lemma 2.2: correct. *Lemma 2.3(a):* ∫ϑ=πN_0/c, bathtub with |{1<G<1+s/e}|=s gives arcosh(1+2N/(cδ)); reflection c<0 uses that −E has the reflected measure (G_{−E}(z)=−G_E(−z)); Poisson means √2(τδ/2N)^{1/2} and 2√2(N/τδ)^{1/2}: correct. *(b):* |q−iτ|²≥|q|²+τ² because Im q≤0; on E∖A |q−iτ|≥τ: correct. *(c):* β log 2τ+3β: correct. (2.1)–(2.3): correct. Lemma 2.4, Lemma 2.5 (subharmonic in U, ε_0∉U, ∂U≠{ε_0}): correct, also for m=0.

**Section 3.** Lemma 3.2 and (3.1)–(3.3): correct. Lemma 3.3: s_0≥0, βs_0+2β: correct. (3.4), (3.5): correct. Proposition 3.4: N≥(m+S)/7, 2N/S≤2/3+1.001/π=0.98530<0.9854: correct. Lemma 3.5: sign of iS/2, inner factor in the lower half-plane, F(x−iY)=iS+∂_xU+i∂_YU, |∇P_Y|=P_Y/Y: correct.
*Proposition 3.6 (own derivation).* f=(i/S)conj F(conj z), Re f≥½, |f−1|≤ϰ/y; Schwarz–Pick: distance ≤log 3+log(4ϰ/y), so 1−|ω|≥y/(12ϰ); half circles: O((ϰ/R)log(R/ϰ)). Far part: min(πs/2, Cϰ(1+log⁺(s/ϰ)))≤C(ϰs)^{1/2}, ∫ds/(2√s(a+s))=π/(2√a). (3.12): at ζ=1 the limsup of (|arg(1−ζ)|−c)^+ is π/2−c, the boundary value, so the majorization holds; H(0)=(1/π)(π/2−c)²; ∫_{|s|<a}P_{a²}=1−(2/π)arctan a. Rearrangement: cs+M/π(π/2−c)²=(π/2)(s−s²/2M). *The number 0.11:* log(2/δ)−B(δ)=log(1+e^{−2y})+(sinh y−y)/cosh y; for y≤1 the first term is ≥0.1269; the second one increases (1−cosh y+y sinh y≥0) and is 0.11354 at y=1. So 0.11 is correct. "First a, then K": correct.

**Section 4 (read twice, every step derived).** *Lemma 4.2:* D^{m+1}∏(1−ν_jJ)=∏(D−ν_j); X, Y; (2k)!≤4^k(k!)²; for ϰR≤1/500 the tail k>m is ≤121(ϰR)²≤m√(ϰR): correct. *Proposition 4.3, Step 1:* v(z_2)≤m log(√K/(√K−1))+8m√(ϰK): correct. *Step 2:* K^{7/8}≤K/4 needs K≥4^8 (large K); Φ+mE_0=∫(h(y)/y−h(1))dy=εmE_0; I_0=e^m m!/m^{m+1}; tails x<K^{−1/8} and x>K^{1/8}/4 (the exponent is ≤1+log x−(1−ε)x+…, because x_+ cancels), uniform in m≥1: correct. *Step 3:* one zero of ζz−ψ in the annulus, winding numbers −1, −m, −(m+1), 0; oscillation of log|A| ≤εm: correct. *Step 4:* h, Ψ' and the bracket 3ηm|t|; (3π²/4)η<8η; J_0≥c(m+1)^{−1/2}; order η → K' → K → κ_*; the annulus K≤|z|<2K is covered: correct. *End:* I_ν(0)=1; Ω' is a complete Reinhardt domain, 1/I_ν converges in the logarithmically convex hull; the weights (1−mη,η,…,η) give Ω((2K)^ηϱ_*): correct (η may depend on m, ϱ_* does not).

**Section 5 (new arrangement; every step derived).** *Lemma 5.1:* radius 2κ_*m'/S≥4: correct. (5.1), (5.2): correct. *Lemma 5.2:* w=0, area theorem, Σk x^{k−1}=(1−x)^{−2}: correct. *Lemma 5.3:* dimension 2, also with common zeros (divide by ∏(z−t_k)); f injective; (1/16)(64/63)²=0.0645; for the strip 0.03597+0.11762=0.1536<0.16: correct. *Lemma 5.4:* Dirichlet weights, Σr=N, dr/dλ=(iu/(N+1))r_Λ(λ)r_{Λ+λ}(λ); limit i(λ−λ̄)/(N+1); integration gives |1−1/r−iu(λ−λ̄)/(N+1)|≤0.16u²; h(N−1)/(2(N+1))<0.325 and for r_{Λ+λ}(λ) N/((N+1)(N+2)); arctan 0.325+arcsin 0.16=0.4749<0.48: correct. *Proposition 5.5(a):* b≤0.6: −0.096+0.5108>0; b>0.6: moves of t_k, log(b/(1−b))−0.16>0.24, R(0,…,0)≥0 for x≤b by Lemma 5.4 and for x>b by log(1/b)≥1−b: correct. *(b):* correct.
*Section 6.1:* D_k≥(k−m)/m, Σlog(m/j)≤m, 3(1+2r_0)/(2π)<0.5; C_2≥10C_3 with L≥4: correct. Case (A) with Proposition 3.4: correct.

**Section 6.2 (new arrangement; every step derived).** *Lemma 6.3:* 2r_0≤ϱ_1; the part E∖J with β'≤θ: θL≤C_2: correct. *Lemma 6.4:* width 4r_0+2r≤4r, N=m+rS≥r(m+S), M/τ≤Cδ^{3/4}/r²; ϰ^{1/2}+θ log(1/ϰ)≤CL^{−1/2}; Lemma 2.3(c) on E∖J_0; θ log(N_2/N)≤θ√L/2≤CL^{−1/2}: correct. *Lemma 6.5:* cost 0.16 per moved zero, (5.5) on [0,b] for the list bΛ, log 2+0.16<1: correct. *Lemma 6.6, Case 1:* the maximizer has exactly m zeros in [0,1], all in E; k_1 zeros gain log(4/δ)−√L≥1 each: correct. *Case 2:* J_0⊂(−∞,b]; (6.3); base point ½ in the variable x/(2b); D≤m log(4/δ)+(1−β)m log b+Cmθ log(1/θ); (η−β)log(1/b)≥(η/2)log 2: correct (cosmetic: E∩[0,2b] can have an isolated point, see issue list). *Proposition 6.2:* W, induction with E fixed (and its reflection); (1) L+C−L^{1/4}/4; (2) Lemma 6.6; (3) ξ≥mN'(b) also for b=1, rS/m≤ϱ_1v, the quotient ≤1−c uniformly in v≥κ'; no loss depends on m: correct. End of the proof and Remark 6.7 (also if the order of p is smaller than n−1): correct.

**Section 7 (constant 9; every step derived).** V_m<∞, (7.2) by concavity. *Lemma 7.1:* L²-bound, Ψ(x,s) usc, limsup≤0 for s→e_0; x_0=s_0 excluded because Ψ_0>m; h'(0)=−m; (7.5) on the three ranges; (7.6): correct. (7.7): correct. *Lemma 7.2:* K_1=∂_YP_Y, K_2=∂_xP_Y with the right signs; level sets; all numbers recomputed (Section 7 below): correct. *(7.10):* counting function of the far zeros; g(3/4)=3.97547; (arsinh 20.3−arsinh 0.1)/π=1.14736: correct. *Lemma 7.3:* H, Fatou, the limit πY'H(F_1(−iY')+iS)=μm∫log⁺|t+iS|/y dt/t²; the tangent-line identity for the convex X: correct, also for μ=0. *(7.13):* δ≤1: correct. *Lemma 7.4:* Jensen on the halves (means 1/12, 7/12 of τ²); both bounds increase in μ, B, s; for s≥8 the scaling d=sd': correct; own program: 2.18745 at s=2.11, d=0, and 2.1119 at s=8. *End:* ∂Θ/∂v≤0.4502/2.297<1/5, (m−1/5)(v−log 9)≤−0.009+C_ε: contradiction. So the constant 9 is proved.

**Section 8 (every step derived; the quoted statements of [L4] were compared with version 1.1, md5 a108fd3e…).** (8.1), (8.2) with ∫dσ/√(e^σ−1)=π: correct. *Lemma 8.1:* [L4, (4.2)] and [L4, Proposition 3.2] say what is used (S=s_0n, k≥2, ϱ≤1, x∉{t_s}); (ν−k)l_E≤n'l_E; monotonicity of k log(Z/k): correct. *Lemma 8.2:* [L4, Lemma 6.2] needs at most 2n elements in every step: ≤1.5n+θn+q: correct; order θ, C_4, κ_1: correct (cosmetic: the intervals must be cut to conv Λ, see issue list). *Lemma 8.3 (runs, own derivation):* d≤n'−k, γN_0≤ks_0n; (8.5): subharmonic outside the arc, continuous because the image of w_E has a continuous potential; sin(cu)/sin(cv)≤u/v; ε=γϱ_x satisfies the assumption of [L4, Proposition 8.2] with the factor 1/8; |β−w_j|≤1.25γ; Σ_l1/((l−1)!(k−l)!)=2^{k−1}/(k−1)!; distance of α from the ray ≥(1/√2)|α−τ'| or 1; γ/|α−τ_j|≤max(π, π/|x−t|); ∫|x−t|^{−1/4}dw_E≤2(2/δ_0)^{1/4}; k(C log n+C log(8/ϱ))≤Cκ_0n+o(n): correct. *Lemma 8.4 (own derivation):* g∈H_{Λ∩Λ'}; (N/(nϱ)+s_0/2)^N; |K(u)|≤u^{N−1}/(N−1)!; n^N/N!≤e^{ηn log(e/η)}; β>0 and bounded below, |X|≥β²δ_0; (1.1) for p_2 with order <N; (4): correct. N=0 is trivial (Λ⊂Λ'); it should be said (issue list).
*Theorem 1.3 (own derivation):* chain of blocks, |B_{j+1}|≤|B_j|−1 also with multiplicities; n_1≤1.5n; Lemma 8.4 with n_1 (spread of B<K|B|≤s_0n_1); order s_0, η, κ_0, κ_1(q), n_0; |B'|=1 trivial: correct. The two examples after the theorem: correct (in the second one at most K|B|/ω_n+1 elements of the sparse half are in B).

**Section 9.** *Theorem 1.4 (own derivation):* (9.1) needs B(x)≤½log 2; choice of I_1; E_2 with b=0; the chain with base point 0; S≤κm' by Theorem 1.2, m'<m_0 by Lemma 3.3; (n−1)(l+2η), δ≥|E|/|I|: correct. The hypothesis is used only for |E_2|=δ∈(δ_0,1−c_0) and the end point 0. Remark 9.1: ∫log(1−cos²ϑ/k²)=2log((1+√(1−k^{−2}))/2); sum 1.50605: correct. Remark 9.2: correct as the converse of Theorem 1.3.

### Paper 2 (version 2)
**Section 11 (every step derived).** *Lemma 11.2:* z ↦ A(w)+w/(w−z) is analytic for z≠w, also at ∞; majorant log 2+log⁺|A|+log⁺1/|w−z| with continuous integral; reverse Fatou at the circle: correct, w_1 may be anywhere. *Lemma 11.3:* w/(w−ζ)=½(1−(ζ+w)/(ζ−w)), B(0)=0: correct. *Lemma 11.4:* r increases; a(π/4)=log 2+2G/π; log 2−2G/π=0.110025; r(0.7)=0.02750<0.028: correct. *Proposition 11.5:* q_n/p=−iDΣ w̄/(w̄−1/w_j); density ≤N; bathtub: correct. *Theorem 11.1:* Nℓ≤2|I| for D|I|≥π; log(4/3.6)=0.10536<0.11; 1.384675<1.386294; zero coefficients by monotonicity and κ/2≥1; induction with binom(n−2,j−2)+binom(n−2,j−1): correct. Equality for (1+e^{iDt})^{n−1}: correct. *Remark 11.6:* threshold 2.79371: correct. *Theorem 11.7:* [L3, Lemma 4.3] says what is used (ν≤n, S=spread); k!≤j^k; the iteration; j log(e(S/(2j)+1/ϱ)) increases (derivative ≥log(1/ϱ)): correct, also with repetitions. *Corollary 11.8 (own derivation):* G_1 for F with |F|≥(1−η)δ; first claim ηn+εn/2+log(m+1)≤εn; second claim −0.10536+0.01005<−0.09, −0.085n+o(n)<−n/20; m=0: 0.10536(n−1)≥n/20 for n≥2: correct.
**Changes in the abstract and in Sections 1.1, 1.2, 1.3, 9** (compared with version 1.3, md5 3bc8e244…, by diff): D|I|=2π|I|/d≥2.8 is |I|≥0.4457d: correct. Section 9 agrees with Theorem 1.1(a) of paper 1. Two sentences need a correction, see the issues.

## 7. Numerical tests with my own programs
All programs are my own (numpy, high precision for Section 5); they are evidence only, except that Lemma 7.4 needs a computation.
- **Lemma 2.3, (2.1)–(2.3):** 1,500 random configurations (1 to 5 intervals, 1 to 6 poles, also very close to E): no violation; γ=1.50605.
- **Section 5 (50 digits, sums with prescribed zeros, m≤6, gaps ≤0.65):** (5.5) holds, equality only at x=b; largest |∂²log I|=0.036 (<0.16); |A_Λ| decreases.
- **Proposition 3.6 and Theorem 1.2** (862 sums, E = sublevel sets of |p| or random unions, up to 90 intervals): largest cost of a step minus log(4/|E|): −0.82 for S/m≥150 (claimed ≤−0.1); largest (D_E−m log(4/|E|))/m: −0.022 (claimed ≤0).
- **Section 7 (Y=5):** Y∫_{|t|>Y}ℓK_1=1.02185 (<1.0222), rest 0.00024 (<0.0004); 0.1963 (<0.543), 0.15504 (<0.156); 0.5552 (<0.674), 0.13934 (<0.140); (1.023²+0.814²)^{1/2}=1.30734; g(3/4)=3.97547; integral/π=1.14736. Lemma 7.4 on cells of side 0.01: 2.187454 at s=2.11, d=0 (<log 9−0.009=2.188225; the exact function has the maximum 2.1736 at s=2.1, d=0); s=8: 2.1119 (<2.12). The reserve 0.0007 is much larger than all rounding errors.
- **Paper 2, Section 11:** 2,500 sums (n≤5, each coefficient and the sum of all): no violation, largest quotient 0.992. Proposition 11.5 on fine grids (1,198 cases): smallest reserve −0.0002, that is 0 up to the error of the grid (cases of equality). A whole number of periods with K=2: also no violation (see 5.1).

## 8. Sources, credits, formal points
**Quoted statements, compared with the sources.** [L5] (md5 2105cf42…): Lemmas 2.1, 3.1, 3.2 say what is used (for different frequencies; the limit argument in Section 3.1 covers repetitions). [L3] (md5 f40a88bf…): Corollary 2.2(b) with l=π/0.65 is exactly the strip Ω_2. [L4] (md5 a108fd3e…): (4.2), Proposition 3.2, Lemmas 4.3, 6.2, 8.1, Proposition 8.2: correct. [S] = `paper/small-exceptional-sets` (md5 e70763da…), Corollary 1.2: correct (issue 4). [L1]/[L2 of paper 2]: A=4 for intervals: correct.
**Literature that I opened.** Novak, arXiv:2203.10746, Theorem 1.2 (the integral does not vanish on the closed polydisc |z|≤ε, |a_i|,|b_j|≤1, complex): the credit is right (issue 3). Hayman 1973, Theorem 7 and his account of Tijdeman: issue 2. Friedland, arXiv:2606.24823, Theorem 1.2 (geometric mean, constant not specified, complex exponents, two farthest points): correct, also the quotation in paper 2. Akhtari–Vaaler, arXiv:1810.12413, Theorem 1.1: correct. Pritsker 2017, Corollary 1 (his proof uses that the integral of log|P'/P| is subharmonic in every zero): correct. Nazarov–Sodin–Volberg, arXiv:math/0108212: "moving zeroes" argument for Remez: correct. Bibliographic data of Boole, Langer, Voorhoeve, Tijdeman, Pritsker, Akhtari–Vaaler: correct.
**Not opened:** Nazarov 1993, Turán 1953, Remez 1936, Boole 1857, Goluzin, Levin, Langer, Voorhoeve, Tijdeman (the last one only through Hayman).
**Search for earlier results** (short): no constant better than 316 for measurable sets and general real frequencies outside of this project, no earlier use of w_E. The sentence "We do not know whether w_E was used before" is right.
**Consistency of the two papers.** Same constants (2.8/|I|, 4, δ_0), same scheme, the cross references are correct (Theorem 1.1(a) of paper 1 in Section 9 of paper 2; Theorem 11.1 in Remark 9.2 of paper 1). Only P2 is missing.
**Formal points.** Author line and pdfauthor "Curated by Paata Ivanisvili", acknowledgment sentence word for word, no e-mail address, no other name of a company or product, no "??" in both PDFs; the word chains of both main.tex files occur in the PDFs (one chain of paper 2 is broken by a new page), so the PDFs belong to the sources. `code/constant9.py` rerun: output identical.

FINISHED
