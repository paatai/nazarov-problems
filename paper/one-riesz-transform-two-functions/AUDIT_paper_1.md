Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.**
- Paper: `EX/integration/n017v5/paper/one-riesz-transform-two-functions`, version 0.9, main.tex md5 fa7fb6c6922bafc44da4eaa51e29af1d.

Auditor 1. The report of auditor 2 and the blind reconstruction were not read. I looked into the hostile audit of the source text only after my own derivation and only for the statement on kernels that change their sign (issue 2). Started 30 December 2026, 11:24 (Pacific time), finished 11:38.

# Audit of "one-riesz-transform-two-functions" (problem N017)

## 0. Summary
**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 4 (issues 1 to 4), cosmetic 2 (issues 5, 6). Theorem 1.1 and Theorem 1.2 are proved. I derived every step of Sections 2 to 9 myself: the reduction to good cubes, the class 𝒞_m and its base case, the induction step, Proposition 6.2, the key estimate (Proposition 7.1), the chain (Lemma 8.1), the summation in 8.4 with the repaired class (U), and the embedding lemmas of Section 9. No step is missing, no constant has to be changed, and there is no hidden use of an A_2 condition or of a restriction on common point masses.

**Main issue.** Not in the mathematics. Section 1 quotes one companion theorem too strongly (for p≠2 the tests in [DC, Theorem 1.1] are quadratic), gives no reason for the statement that Lemma 8.1 fails for kernels that change their sign, and leaves out the earlier theorems of Sawyer–Shen–Uriarte-Tuero and Lacey–Wick with additional hypotheses, and the question in [IT, Remark 12.5(c)] that is answered here. Exact texts are in Section 2.

**Dependence on other papers.** Only (1.5) is taken from a companion paper that is not refereed ([IT, Section 12.4]). I read that proof; it is correct and covers exactly the case that is used. A direct proof of ten lines is in 4.1.

## 1. Verdict per statement
| statement | verdict | remark |
|---|---|---|
| **Theorem 1.1** (one Riesz transform, p=2, all measures, tests on (c_1+c_2x_1)1_Q) | VALID | from Theorem 1.2, Section 2.1 and (1.5); (1.5) is proved in [IT, Section 12.4], which I read |
| **Theorem 1.2** (kernels (x_1−y_1)K, K>0) | VALID | |
| (1.5) (𝒜 follows from the tests) | VALID | quoted; see 4.1 |
| Lemma 2.1; (2.4) (Carleson, quoted, classical) | VALID | |
| Section 2.1, (2.2), (2.6), (2.7) | VALID | |
| Proposition 3.1, and its use in Section 3.2 | VALID | |
| Theorem 4.2 (core), Section 4.5 | VALID | derivatives of K up to order n+5 are used, as (1.2) says |
| Lemmas 5.1, 5.2, 5.3, 9.1 (new proofs for 4^{−N}, b b^⊤dσ) | VALID | every line derived |
| Lemma 5.4, case m=D | VALID | |
| Lemma 6.1, Sections 6.3–6.5 (induction step) | VALID | |
| Proposition 6.2; case e_1≥1; case e_1=0 | VALID | |
| Proposition 7.1 (key estimate) | VALID | |
| **Lemma 8.1 (the chain)** | VALID | w(J)>0 should be said (issue 5) |
| Section 8.4, class (U) with nested cubes J (repair F1) | VALID | the sum over J is taken first; correct |
| Section 8.4, exponents and patterns | VALID | recomputed exactly for n≤25 |
| Section 1.2 (what was known) | three corrections | issues 1, 3, 4 |
| Section 1.5 (what the paper does not prove) | correct, one claim without a reason | issue 2 |
| Abstract | correct | issue 6 (cosmetic) |

## 2. Issues, with old and new text
FATAL: none. MAJOR: none. Every old text occurs exactly once in main.tex (checked by a script), unless another file is named.

**Issue 1 (minor, Section 1.2, line 120; a quoted theorem is stated too strongly).** For p≠2 [DC, Theorem 1.1] needs *quadratic* tests (finite families of cubes). "Tests on indicators" in the sense of (1.3), one cube at a time, are not claimed there for p≠2.
- Old: `If one of the two measures is doubling, then tests on indicators alone are sufficient, for all $1<p<\infty$ \cite[Theorem~1.1]{DC};`
- New: `If one of the two measures is doubling, then tests on indicators alone are sufficient \cite[Theorem~1.1]{DC} (for $p\ne2$ one needs quadratic tests, on finite families of cubes);`

**Issue 2 (minor, Section 1.5, line 154; a claim without a proof).** "Lemma 8.1 is false for some kernels K that change their sign" is true, but the reader gets no reason, and it is not said whether the theorem fails for such K. The following example is taken from the hostile audit (`code_audit_B3/check_lemma71_sign.py`); I recomputed it with exact numbers (Section 6).
- Old: `The present proof does not apply to them, because Lemma~\ref{lem:chain} is false for some kernels $K$ that change their sign.`
- New: `The present proof does not apply to them, because Lemma~\ref{lem:chain} is false for some kernels $K$ that change their sign. An example for $n=2$ is $K(x,y)=(x_2-y_2)|x-y|^{-4}$, with $|K|$ in the definition of $Z_P$. Let $\sigma=\delta_{(0,-1)}+m\delta_{(0,8)}$ and $w=\tau^{-2}\delta_{(\tau,0)}+W\delta_{(0,3/10)}$ with a small $\tau>0$, and let $m>0$ be such that $T1=0$ at $x=(\tau,0)$. Then $T$ and $\cA$ do not depend on $W$, because the kernel is $0$ if $x_1=y_1$. But $T_B(x)=T_S(x)=0<Z_P(x)$ for suitable cubes, and $\varsigma_R\to0$ for $W\to\infty$. We do not know whether Theorem~\ref{thm:one} is true for such kernels.`

**Issue 3 (minor, Section 1.2, line 120; credits).** Earlier theorems for Riesz transforms under additional hypotheses are not mentioned; one of them covers one Riesz transform and arbitrary measures. I read the hypotheses in the preprints.
- Old: `and for the vector $(R_1,\dots,R_n)$ of all Riesz transforms tests on indicators of cubes are sufficient \cite{LSVW}.`
- New: `and for the vector $(R_1,\dots,R_n)$ of all Riesz transforms tests on indicators of cubes are sufficient \cite{LSVW}. Earlier results need more hypotheses. Lacey and Wick treat the vector if both measures are uniformly of full dimension \cite[Theorem~1.4]{LW}. Sawyer, Shen and Uriarte-Tuero treat all standard kernels, also one Riesz transform, if in addition to the tests the $A_2$ conditions, energy conditions and the weak boundedness property hold \cite{SSU16}. For one Riesz transform and two doubling measures see \cite[Theorem~1.2(c)]{GK} and the literature there.`
- New entries of the bibliography (as in [GK]): `\bibitem[LW]{LW} M.~Lacey and B.~Wick, \emph{Two weight inequalities for Riesz transforms: uniformly full dimension weights}, preprint, arXiv:1312.6163.` and `\bibitem[SSU16]{SSU16} E.~Sawyer, C.-Y. Shen, and I.~Uriarte-Tuero, \emph{A two weight theorem for $\alpha$-fractional singular integrals with an energy side condition, quasicube testing and common point masses}, preprint (2016), arXiv:1505.07816v3.`

**Issue 4 (minor, Section 1.2, line 120, and the companion paper [IT]; consistency).** [IT, Remark 12.5(c)] says that for n≥2 it is not known whether exactly these tests are sufficient. Theorem 1.1 answers this question; the paper does not say so, and [IT] would be out of date. (For [DC] a patch is already prepared in `work/dcs/patch_b3.py`; for [IT] I found none.)
- Old: `Theorem~\ref{thm:main} says that affine functions of the one variable $x_1$ are enough.`
- New: `Theorem~\ref{thm:main} says that affine functions of the one variable $x_1$ are enough; this answers a question in \cite[Remark~12.5(c)]{IT}.`
- [IT], main.tex, old: `For $n\ge2$ we do not know whether the tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform.`
- [IT], main.tex, new: `The tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform; this is proved in the later paper \cite[Theorem~1.1]{OR}.` with `\bibitem[OR]{OR} Curated by Paata Ivanisvili, \emph{One Riesz transform, two arbitrary measures: tests on two functions}, unrefereed preprint, December 2026.`

**Issue 5 (cosmetic, Lemma 8.1).** ς_R contains 1/w(R), and in (8.3) one divides by w(R). For cubes J with w(J)=0 this can be 0. Such J contribute nothing.
- Old: `Let $Q(J)\subseteq B\subsetneq P$, $x\in J$, let $P$ be a peak for $(x,J,B)$ and $z_0:=Z_P(x)>0$.`
- New: `Let $w(J)>0$, $Q(J)\subseteq B\subsetneq P$, $x\in J$, let $P$ be a peak for $(x,J,B)$ and $z_0:=Z_P(x)>0$.`

**Issue 6 (cosmetic, abstract).** For arbitrary measures the operator is defined only by its truncations, and the theorem is a statement that is uniform in them.
- Old: `where $Q$ is a cube and $c_1,c_2$ are numbers. So for every cube two functions have to be tested.`
- New: `where $Q$ is a cube and $c_1,c_2$ are numbers; both statements are meant uniformly for smooth truncations. So for every cube two functions have to be tested.`

## 3. Quoted theorems, compared with the sources
**Companion papers (repository, head 728e8ff9b).** [IT] (md5 4f66cb81…): Section 12.4 is the proof of Theorem 1.4(ii); with P=x_1−y_1, m=1, r=2, α=(x_1,−1), β=(1,y_1) it tests only f_i=1_Sβ^⊤e_i with β^⊤e_i∈𝒳, needs K≥c_0|x−y|^{−n−1} and derivatives up to order n+2, and P(t,t)=0 at common point masses: I read the three steps, they give (1.5). 𝒜 in (1.4) is 𝒜_P there (2n+2m=2N). Theorem 1.4, Corollary 1.5 (degree ≤n+2), Proposition 12.4 (n≥2; the test that fails is the one of T* on x_1): quoted correctly. [GK] (md5 5b88cbd2…), Theorem 1.3(ii): correct. [DC] (md5 5b9741ac…): Theorem 1.1 uses *quadratic* tests for p≠2 (see issues); Proposition 1.3 and Section 3: correct.

**External sources that I opened (preprints).** *Lacey–Sawyer–Shen–Uriarte-Tuero*, arXiv:1201.4319v11, Theorem 1.2, and *Lacey*, arXiv:1301.4663v5: A_2 condition with Poisson tails and local tests, no common point masses. *Hytönen*, arXiv:1312.0843v3, Theorem 1.1: general measures, A_2 conditions on complementary sets. So the first sentence of Section 1.2 is correct (see 4.3). *Li–Shen–Volberg–Wick*, arXiv:2612.32079v1, Theorem 1.1: the vector of the Riesz transforms, all Radon measures, two local tests on indicators: quoted correctly. *Culiuc–Treil*, arXiv:1508.01716v2, Sections 2 and 3: the functions with (⟨W⟩+sM)^{−1} and the polynomial in s from the cofactor formula: this is the device of Lemmas 2.1 and 9.1, credit correct. *Rahm–Sawyer–Wick*, arXiv:1808.01223v2 (weighted Alpert wavelets, stronger tests): correct. *Nazarov–Treil–Volberg 2003* (random grids, good cubes): credit correct, article not opened again.
**The authors named in the task.** The paper does not quote Sawyer–Shen–Uriarte-Tuero, Lacey–Wick or Hytönen–Vuorinen. The first two belong into Section 1.2 (issue 3). Their exact hypotheses: arXiv:1505.07816v3 (all standard α-fractional operators; side conditions A_2, punctured A_2, energy conditions, weak boundedness property, tests on quasicubes); arXiv:1312.6163v4, Theorem 1.4 (both weights uniformly of full dimension, A_2 with Poisson averages, tests; no common point masses unless n−1<d≤n). Hytönen–Vuorinen, arXiv:1608.07199v2, treats a positive dyadic operator from L^p(ℓ²) to L^p, 2≤p<∞; it is not needed for p=2.
**What the proofs use.** Only Carleson's embedding theorem (scalar, classical) and [IT, Section 12.4]. No theorem of the authors above is used in a proof.

## 4. Optional improvements
**4.1. A complete proof of (1.5) in the paper.** The main theorem depends on [IT, Section 12.4], an unrefereed preprint. For this kernel the proof has ten lines. (1) Let S be a cube, A(x)²=∫_S(x_1−y_1)²dσ(y), and let q_1, q_2 be a real orthonormal basis of {q1_S : q∈𝒳} in L²(σ). If |x−c_S|≥Λ_0ℓ(S), Λ_0=Λ_0(n,C_0), then |K(x,y)−K(x,c_S)|≤¼K(x,c_S) for y∈S. The function (x_1−y_1)1_S(y) belongs to the space, so Σ_i(∫(x_1−y_1)q_i dσ)²=A(x)², and Σ_i|T_{a,b}q_i(x)|²≥(½−⅛)K(x,c_S)²A(x)² for small a and large b. Integration gives ∫_{|x−c_S|≥Λ_0ℓ(S)}|x−c_S|^{−2N}A(x)²dw≤C𝒯_0², and the dual statement. (2) For x≠y in a cube R let S be the largest dyadic subcube of R with y∈S and |x−c_S|≥Λ_0ℓ(S); then |x−c_S|≤3Λ_0ℓ(S). By (1) the sum over the 2^{jn} cubes S of side 2^{−j}ℓ(R) gives ∬_{R×R}(x_1−y_1)²dσdw≤C𝒯_0²ℓ(R)^{2N}; the pairs x=y contribute 0. (3) In (1.4) the far part is bounded by (1), the near part by (2).
**4.2. n=1.** For n=1 there is no multi-index with e_1=0. So the positivity of K is used only for n≥2; this could be said in Section 1.4.
**4.3. Section 1.2, first sentence.** More exact: `\cite{LSSUT,L} (no common point masses), \cite{Hy} (all measures)`.

## 5. Notes: what was derived again, step by step
**Section 2.** *2.1:* φ and all r^jφ^{(j)}/φ; |χχ−φ|≤Cψ in the ranges r≤a, r~a, 2a≤r≤b/2, r~b, r≥b; Hilbert–Schmidt norm on one annulus ≤Cϱ^{−N}(C𝒜²ϱ^{2N})^{1/2}; Σ_jψ(2^ja)<∞: correct. *2.2:* scaling s^{1/2} of ‖T‖, 𝒜, 𝒯; (2.2); finite norm (2N>n): correct. *2.3:* (2.3); *Lemma 2.1:* V(P) decreases by τΛ_P[c_P(τ)] in every generation, with Lemma 9.1: correct. *2.4:* N_1≥N+2: correct. *2.5:* a cube J∈𝒟'_κ that meets K_0 lies in Q_0 (distance L/8); probability of a bad cube (2.6); (2.7): recomputed, correct.
**Section 3.** (3.1), (3.2): correct. *Averaging:* bad parts ≤2δ_κ^{1/2}‖T‖; (I) near and far pairs; (II) Π_jf_good=Σ_{i<j}; (III) by symmetry; limit M→∞ uniform in the shifts: correct. *3.3:* ϱ/ℓ(J)≥2√n, factor 2^{−(1−γ)(j−i)}: correct.
**Section 4.** ΣW_S≤2^{ε_0d}W_P; basis of 𝒫; (4.2) by the order of the degrees; the two forms of V: correct. *4.5:* (K1): 2^{d}·2^{−2d}≤2^{−ε_0d}; (K2): the remainder needs derivatives of order N_0+1 in x and one in y, N_0+2=n+5: this is exactly (1.2); 2^{γ'd(N+N_0+1)}≤ the printed exponent; pairs that are not inside have d≤C_κ; (K3) by Bessel: correct.
**Section 5.** (5.1)–(5.3), Lemma 5.4 (2N−n=n+2, ΣM≤3m̂_P; telescoping of z_P), (5.4)–(5.6), conclusion (d): correct, if Lemmas 5.1–5.3 hold (Section 9).
**Section 6.** *Lemma 6.1:* (i) with 2^{γ'i}η_0=Cℓ(P)^{−N}2^{−N_1i}; (ii) 2^{2γ'(N+N_0+1)i'−2i'}≤2^{−i'}, d(J,P)≥(γ'/γ)i−C_κ, exponent ε_0γ'/(2γ)≥4N_0+4≥2N_1: correct. *6.3:* stopping, Reg(U), v'_λ∈𝒱_{m+1} and (K1) for v'_λ (cases e_1=0 and e_1≥1; |e|≥2 in the second case), new data in 𝒞_{m+1}: correct. *6.4:* partition of the cubes S⊊S_0 by 𝒮_U∖{U}, f^{(U)}_S=f_S−f_U: correct. *6.5:* parts, (6.10), (K1)–(K3) for V^♮, V_1 with θ_P and Carleson: correct.

**Section 7.** (7.1): correct, also for |e|=N_0+1. *7.1 (e_1≥1):* σ(P)W_P[x_1−t_P]≤Cℓ(P)^{2N}, 𝔼2^{d/2}/𝔼2^d≤(𝔼2^d)^{−1/2}≤(𝔼2^{−d/4})²: correct. *7.2:* η_P^{2ϑ}≤CΓ𝔼2^{−ϑd/2}; (6.2): correct. *7.3:* B(λ), 𝓑_2 disjoint, pairs (x,J), (7.4) with 2μ≥2>ε_0+ε_1, (7.5), K(x_Q,y)≤CK(x,y) (path length 2^{−d}, distance 2^{−γ'd}), (7.6): correct. *7.4:* (7.7) by paths outside of the ball (n=1: E on one side), split with s_{P,B}, second term with min(s,t)≤s^{1−ϑ}t^ϑ, (7.9), (7.10), Carleson for the children of cubes of 𝓡: correct.
**Section 8.** (8.1)–(8.6): correct; in (8.3) both orders of the pair give 4X_+X_−. *Peaks:* 2−2ε−ω≤−ε, Σ_P cost≤2Σ_peaks: correct. *Lemma 8.1 (own derivation):* start of (8.11); Step 1: product of E^+(P_l)≥z_l/2 and E^−(R)≥δ_1z_l, loss 2^{Ns}; (8.12): 1−1/8−1/64−(s+2)δ_1=0.797≥3/4; Step 2: (7/8−1/4)Σ^+≥½Σ^+, existence of i_*≥1, (8.14); Step 3: |x−y|≥c_κ2^{−(γ+ε)(i−I)}ℓ(R_i), (8.16), −7/16+1/8≤−1/8 in (8.17); (1a) both alternatives for σ(R_{I''}); (1b): ∫(z_1−y_1)²dσ≥X²/σ(P_l); Case 2: the maximal i satisfies the lower bound, (8.11) for l+1 (1/200+1/200<1/64): correct. The positivity of K is used exactly in (8.15), in the sign of the kernel in (8.1) and in log K.
*8.4:* classes (V), (U): correct. Class (N): d(J,R)=j+δ_0+𝓘+𝓔+I'; (i): exponents of δ_0, j ≤4ε_1, of 𝓔 ≤2μ−2+8ε+2ε_1, of 𝓘 ≤2N+2μ+2ε_1; (ii): 2^{nI_l} cubes P_l in P_l^{(I_l)}, so 2^{−(A_0−n)𝓘}; (iii); interpolation: recomputed below (Section 6); number of patterns; final sum ≤6C_2σ(S): correct.
**Section 9.** Lemma 9.1 (det has degree ≤2, the adjoint ≤1; 1≤det≤4); G_P, V, Z and the telescoping sums in Lemmas 5.1 and 5.2 (4^{−N}2^n<1 is not even needed); 𝓛_P≤m̂_P; Lemma 5.3 with Y_P=m̂^{−1/2}(1−Θ)m̂^{1/2}: every line derived, correct.

## 6. Tests with my own programs
Programs of my own; evidence only, no proof uses them.
- **Parameters:** (2.5) and the four exponents of Section 8.4 in exact rational arithmetic for n≤25, all μ, and C_1∈{1,10,1000}, with the losses of (8.10) and (8.18) written out: all conditions hold; largest printed exponents −0.835 (𝓔), −9 (𝓘), −1.97 (δ_0), −0.247 (j).
- **The example of [IT, Proposition 12.4]** (n=2, J=1,…,6): ‖T‖² divided by the constant of the tests on 1_Q alone is 1.00, 1.22, 1.73, 2.38, 3.04, 3.70 and grows; divided by the constant of the tests on span{1_Q, x_11_Q} it stays between 1.00 and 1.12 (the cubes were sampled, so the true quotients are at most these numbers). This agrees with Theorem 1.1 and with the statement that x_11_Q cannot be omitted.
- **Random search:** 500 random pairs of discrete measures in ℝ² near a line x_1=const, masses over six powers of 10: largest quotient ‖T‖/tests 1.04.
- **Lemma 5.1:** 400 random trees: largest quotient 0.975 (claimed ≤1). **Lemma 2.1:** largest quotient 1.60.
- **Issue 2:** with τ=1/10 one gets m=502.1…, T1(τ,0)=0 exactly, Z_P=0.098, ‖T‖²=0.963 for every W.

## 7. Credits, literature, formal points
- **Credits:** correct as far as they go; three additions (issues 1, 3, 4). The claims of novelty in Section 1.2 are restricted to the class of Section 4 and to Sections 7 and 8; this agrees with [IT] and [GK]. I know of no earlier characterization for one Riesz transform and two arbitrary measures by these tests; [IT, Corollary 1.5] needs polynomials of degree n+2.
- **What the paper does not prove (Section 1.5):** p≠2, local tests, other polynomial factors: complete and honest. Missing: whether positivity is needed for the theorem or only for the proof (issue 2).
- **Formal points:** author line and pdfauthor "Curated by Paata Ivanisvili"; acknowledgment sentence word for word; no e-mail address; no other name of a company or product; no "??"; no undefined label or citation; all word chains of main.tex are in the PDF (one is broken by a new page), 22 pages. Bibliographic data of [CT], [RSW], [Hy], [LSSU], [L], [NTV03] checked: correct.
- **STATUS.md:** its description of the differences from the source agrees with the text that I read (pairs (x,J), exponent 4^{−N}, n+5 derivatives).
- **Not checked:** the sheet of problem N017 in the same package (it does not contain the theorem yet), and the proofs of [IT], [GK], [DC] other than the places quoted here.

FINISHED
