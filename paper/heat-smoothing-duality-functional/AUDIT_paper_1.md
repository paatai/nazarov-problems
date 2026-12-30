Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.**
- Paper: `EX/n213_paper_P_audit_version/` (heat-smoothing-duality-functional), version 0.9, main.tex md5 911870d52b2502d7726788d02f530c05.

Auditor 1. The report of auditor 2 was not read before this report was finished. Started 30 December 2026, 12:06 (Pacific time), finished 12:14.

# Audit of "heat-smoothing-duality-functional" (problem N213)

## 0. Summary
**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 1 (issue 1), cosmetic 1 (issue 2). All theorems, lemmas and proofs are correct as printed. I read the parts with fewer than two readers first (Lemma 2.4, Theorem 1.2, Sections 2.6 and 2.7, Theorem 1.4(d), Proposition 1.5, Remark 3.3, L_m→∞) and derived each of them completely; no gap. Then I derived the rest line by line. The only wrong sentence is in the abstract: for n≥2 equality in Theorem 1.1 does not hold for all centred real Gaussian functions, only for e^{−|x|²/4v}.

## 1. Verdict per statement
| statement | verdict | remark |
|---|---|---|
| Theorem 1.1 | VALID | the abstract describes the case of equality wrongly (issue 1) |
| **Theorem 1.2, Section 2.6** (few readers) | VALID | all constants recomputed; (2.9) also checked with the Gaussian case |
| **Corollary 1.3, Section 2.7** (few readers) | VALID | |
| Lemmas 2.1, 2.2, 2.3 | VALID | |
| **Lemma 2.4** (new arrangement) | VALID | no theorem on entropy powers is needed |
| Remark 2.5 | correct | (1) and (2) derived |
| Theorem 1.4(a), (b), (c) | VALID | |
| **Theorem 1.4(d), Section 3.6** (few readers) | VALID | |
| **Proposition 1.5, Section 3.2** (few readers) | VALID | both directions |
| Lemma 3.1, Proposition 3.2, Proposition 3.5 | VALID | |
| **Remark 3.3** (few readers) | correct | |
| Remark 3.4 | correct | |
| Proposition 3.6, **L_m→∞** (few readers) | VALID | |
| Table after the proof of Theorem 1.4(c) | correct | recomputed in rational arithmetic |
| Sections 1.1 to 1.3 (literature, what is open) | correct | |
| Abstract | VALID WITH FIX | issue 1 |

## 2. Issues, with old and new text
FATAL: none. MAJOR: none. Every old text occurs exactly once in the named file (checked by a script).

**Issue 1 (minor, abstract; false for n≥2 as written).** "With equality for centred real Gaussian functions" includes R(x)=c·exp(−x_1²/4v_1−x_2²/4v_2) with v_1≠v_2. For these the mean of S_τ is S_0+Σ_j log(1+σ/v_j), and by the strict concavity of the logarithm this is smaller than S_0+n log(1+(σ/n)Σ_j 1/v_j)=S_0+n log(1+4σ‖∇R‖²/n). Example n=2, v=(1,4), σ=1: 0.9163<0.9710. Theorem 1.1 itself is correct: it names only e^{−|x|²/4v}.
- main.tex, old: `with equality for centred real Gaussian functions.`
- main.tex, new: `with equality for $R(x)=c\,e^{-|x|^2/4v}$, $v>0$.`
- STATUS.md, old: `equality for centred real Gaussians.`
- STATUS.md, new: `equality for R(x) = c·exp(−|x|²/4v), v > 0.`

**Issue 2 (cosmetic, bibliography).** Three entries have no issue number, the others have one (data from the Crossref data base).
- Old: `J.\ Math.\ Phys.\ \textbf{22} (1981), 303--305.` New: `J.\ Math.\ Phys.\ \textbf{22} (1981), no.~2, 303--305.`
- Old: `Rep.\ Math.\ Phys.\ \textbf{24} (1986), 327--331.` New: `Rep.\ Math.\ Phys.\ \textbf{24} (1986), no.~3, 327--331.`
- Old: `Rep.\ Math.\ Phys.\ \textbf{16} (1979), 353--358.` New: `Rep.\ Math.\ Phys.\ \textbf{16} (1979), no.~3, 353--358.`

## 3. Quoted results, compared with the sources
- [GS] (paper/heat-smoothing-gauss-space, version 1.0, md5 554533c8…): Theorem 1.1(a), (b), (c) and Theorem 1.4 say what is quoted; Remark 3.3 uses 1.1(b) for real polynomials: correct. [HSG] (paper/heat-smoothing-one-logarithm, version 1.1): rate d/log(ed) for 2≤p≤4: correct.
- Cortooms, version 2 of 17 December 2026 (opened): Theorem 1 has the rate (p−1)/(256p²)·d/L(d)² with L(d)=1+⌊log_2 d⌋ for all p≥2, Theorem 5 the upper bound (2/p+o(1))d: quoted correctly. Mendel–Naor, arXiv:1207.4705v3, Remark 5.5; Heilman–Mossel–Oleszkiewicz, arXiv:1406.7855v3, Conjecture 1.1; Heilman–Ivanisvili, arXiv:2612.36345v1 (opened): correct.
- Lieb, Carlen, Hirschman, Beckner, Gross, Costa, Wehrl, Grabowski: only abstracts or bibliographic data. No proof of the paper uses these results (Costa's theorem only in Remark 2.5(2)).
- Searches for Theorems 1.1 and 1.2 (entropy of free wave packets, Wehrl entropy and squeezing, heat flow and Schrödinger flow): nothing found that contains them. The sentence "We did not find …" is right.

## 4. Optional improvements
- **4.1.** After Theorem 1.1 one could say that for n≥2 the inequality is strict for the other centred real Gaussians (see issue 1).
- **4.2.** Inequality (3.1) without the term with α is a form of the inequality of Stroock and Varopoulos; a word on this would help the reader.

## 5. Notes: what was derived again, step by step
**Section 2 (every step derived; first the parts with fewer readers).**
*Lemma 2.1:* e^{−2ξη−2σ|ξ|²}w_σ(η)=w_σ(η+2σξ); the four values: correct. *Lemma 2.2:* ∂_z and ∂_{z̄} act on w_σ as ¼Δ_η, ⟨∂²_{ζ_j}B⟩=−¼⟨∂²_{η_j}B⟩, so (2.3); Ψ_{s̄s̄}=s²/(|s|²+ε), Ψ_{sss̄s̄}=2ε²/(U+ε)³; signs in (2.2): correct. 0≤Φ_ε(U)−U log U≤2√(εU), continuity on Re z≥0 with η=√σ η', also at σ=0: correct. *Lemma 2.3:* |V|≤C_Re^{|η|²/4σ}, H≤2log C_R+n/2+2σK, so Λ≥−2log C_R−n/2; minimum principle with δ log|1+z|, δ→0, M→∞: correct.
*Lemma 2.4 (fewer readers):* (2.6) from ∂_z+∂_{z̄} and H_ε real; q=ΣL_j²−2aVΣζ_jV_j−a²(ζ·ζ)V²; V²V̄/(|V|²+ε)=θ_εV; the limit ε→0 by dominated convergence (V(s,·) is entire and not 0); ζ̄−ζ=−2iη, |ζ|²−Re ζ·ζ=2|η|²; bound 4K−16asK+4a²s(n+4sK), minimum at a=2K/(n+4sK): 4K/(1+4sK/n); |derivative|≤2K+2⟨|q|⟩≤4K; integration and Fatou, H_ε continuous at s=0: correct. The entropy power inequality is not needed.
*Theorem 1.1:* approximation, bounds for S_τ(R_j) independent of j; the Gaussian case ((n/2)log(2πe(v+σ)²/v)): correct.
*Theorem 1.2, Section 2.6 (fewer readers):* x−ζ̄=(x−a)+(iz̄/σ)η; |V|=(4π|z|)^{−n/2}e^{|η|²/4σ}c_z^{−1}|⟨g,R⟩|; c_z^{−2}=(2π|z|²/σ)^{n/2}; |V|²w_σ=(4πσ)^{−n}Q_z; dy dη=(2σ)^n da dk; (2.9): Λ=W+(n/2)log(8πσ/e); all constants recomputed; Gaussian case by the determinant |z+v|²/(4vσ) of the covariance matrix in phase space: correct.
*Corollary 1.3, Section 2.7 (fewer readers):* generating function, exponent ½−1/(1+z)=−(1−z)/(2(1+z)); ½∫|y|²|F_θ|²=ν+n/2+Re(e^{−2iθ}ω); 4‖∇R‖²=2ν+n−2Re ω; (1−ϱ)/2=σ/(1+σ), ∫log v_τ dP=2log(1+σ); the tangent at 1+σ: correct. Remark 2.5: (1) with v=n/(4‖∇R‖²) the tangent is an equality; (2) the y-marginal is |R|²*w_σ: correct.

**Section 3 (every step derived; first the parts with fewer readers).**
*Theorem 1.4(d), Section 3.6 (fewer readers):* 𝔼f e^{iψS}=(i sin ψ)^m, for even m the sign (−1)^{m/2}; P_σu=1−λ^m cos(φS); all terms sin^m≥0; the terms j=0,k give b_k2^{1−k}λ^{mk}; ‖u‖_2^{−α}≥2^{−α}; λ^{−2}=1+(e^{2σ}−1)sin²φ; (e²−1)π²/8=7.88≤8; 2≤k≤3√(mσ): correct, also for m≡2 mod 4 (v=−(−1)^{m/2}).
*Proposition 1.5, Section 3.2 (fewer readers):* (⇐) ½≥1−σk−(σk)^{α/2} with Hölder (1/p+α/2+1/2=1), 𝔼|R|N|R|≤𝔼R NR, then (3.1): c_p=2κ/(pC); (⇒) ‖G‖_{p'}≤1, 𝔼|U(x)−U(y)|²≤2t𝔼U NU≤t/(eσ), 2(t/eσ)^{α/2}≤¼, e^{−c_pδC}≤¼: correct.
*Remark 3.3 (fewer readers):* (1+α)p²/4=p(p−1)/2 and ∫|f|^{p−2}f Nf dγ=(p−1)∫|f|^{p−2}|∇f|²: correct, with [GS, Theorem 1.1(b)] (Section 3 below).
*L_m→∞ in Proposition 3.6 (fewer readers):* radius 9a_1 of g, b_{k−i}/b_k≤C(1+i)^{1+α} because k/(k−i)≤1+i, dominated convergence, g(a_1)≠0: correct.
*Lemma 3.1:* |g_ρ|≤½, |v_ρ|≤2^n, zero of order ≥d, Schwarz lemma: correct. *Proposition 3.2:* (a), (b) (only points with f≠0), (c): both cases of (3.1), (p−2)²/(2p)≥0 and p≥4/p: correct. *Theorem 1.4(a):* mean value property of log|φ|, subharmonic and a function of Re z only: correct. *Proposition 3.5:* unique pair (r,sr); expansion of log∫e^ξe^{2σL_1}e^ξdμ=2∫(ξ+σA)+2Var(ξ+σA)+O(3); negative definite because ½(1+α)<1; m=Var/(1−α): correct. *Proposition 3.6:* kernel, tanh t=ρ, coefficients of S^j, (𝔼u)^α=2^{−α(m−1)/2}: correct. κ_0,κ_2,κ_4,κ_6=1,½,−¼,19/8 for α=½; L_6²=2^{−5/2}·725/64=2.0025: recomputed, correct; L_m≤1 for m≤5.

## 6. Tests with my own programs
All programs are my own; evidence only.
- **Corollary 1.3 and Theorem 1.1** (n=1, F of degree ≤5, 3,000 random complex and real F, five values of ϱ): smallest reserves 8·10^{−7} and 5·10^{−5}, both positive. **(2.5):** Λ(z_0) minus the mean over a circle ≥2·10^{−4} in 40 random cases. **Lemma 2.4:** smallest reserve 0.07; for the Gaussian function equality to 10 digits.
- **Section 3 on the cube with 3 variables:** M_f for f≥0: all second differences positive; M_f'(0) and M_f''(0) agree with Proposition 3.5 (relative errors 10^{−6} and 5·10^{−3} of the difference quotients). **(3.1):** 200,000 random triples (p,a,b), 2≤p≤30: largest quotient 1.000000.
- **Characters:** m=6, p=4: log‖P_σ(f(P_σu)^α)‖+6σ=−0.178, 0.204, 0.325, 0.344 for σ=1, 2, 3, 4, limit log L_6=0.347>0. κ_j and L_m in rational arithmetic: the smallest m are 5, 5, 6, 6, 7, 7, 8, and L_8=22.1, 18.7, 11.1, 5.1, 3.1, 2.3, 1.2, as printed. **Section 3.6:** both estimates hold for m=2, 6, 10, 20, 50 (among them m≡2 mod 4).
- **Issue 1:** n=2, v=(1,4), σ=1: 0.9163 against 0.9710.

## 7. Credits, literature, formal points
- **Formal points:** author line and pdfauthor "Curated by Paata Ivanisvili"; acknowledgment sentence word for word; no e-mail address, no other name of a company or product; no "??"; no undefined label or citation; every entry of the bibliography is cited; the PDF (10 pages) belongs to the source.
- **Bibliographic data** compared with Crossref: correct up to the missing issue numbers (issue 2).
- **What is open** (Section 1.3): the conjecture for every p>2 and (1.5): agrees with the sheet and with the other papers on N213.
- **Not opened:** the articles of Wehrl, Hirschman, Beckner, Gross, Carlen, Lieb, Costa and Grabowski.

FINISHED
