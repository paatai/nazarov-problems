Curated by Paata Ivanisvili

# N130, paper audit 1: `paper/one-sided-uncertainty-square-root`

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 2 minor, 5 cosmetic. All theorems, lemmas and proofs are correct as printed; no constant changes. The two minor points are one inaccurate sentence in a remark and one missing credit.

Text read: `main.tex` md5 e551d4ba2022dc0fb9f46b33a9dea891 (version 0.9, 13 pages, commit 69e1e028d) and its PDF. Start: 30 December 2026, 01:14 PT. End: Wednesday, 30 December 2026, 01:27 PT. The report of the other auditor was not opened. I took no part in the proofs or checks of N130.

## 1. Table of statements

| Statement | Verdict |
|---|---|
| Theorem 1.1 (uniqueness, √(ab)) | VALID |
| Theorem 1.2 (log²M) | VALID |
| Corollary 1.3 (a), (b) | VALID (fix 3: f ∈ L²) |
| Theorem 1.4 (clean corners), for all A₀, B₀ ≥ 0, with the decomposition f = g+h | VALID |
| Theorem 1.5 (removal, √(ab)) | VALID |
| (Q1) ⇒ (Q2) ⇒ (Q3), and what (1.10) would give | VALID |
| (S1), (S2), Lemmas 2.1, 2.2, 2.3 | VALID |
| Theorem 2.4 (corona, continuum of functions) | VALID, given the quoted theorem for sequences |
| Proposition 3.1 (small portion) | VALID |
| Proposition 3.2 (dense interval) | VALID |
| Lemma 3.3 (frequencies bounded from below) | VALID (fix 5: name the hypothesis) |
| Lemma 4.1 (transfer), Proposition 4.2 (one corner), Lemma 4.3 (cut points) | VALID |
| (5.1), Proposition 5.1 | VALID |
| Remarks 6.2, 6.3, 6.4 | VALID |
| Remark 6.1 (limit of the method) | VALID WITH FIX 1 |

## 2. Necessary changes

Every old text occurs exactly once. With all seven changes the paper builds without warnings (13 pages), and no number changes.

**1. (minor)** Section 6, Remark 6.1, line 649. The sentence counts only two of the losses of a step. In the proofs as they stand, the vertical line in Step 6 of Proposition 3.1 and the transfer lemma cost a constant fraction of M for every κ. So with smaller pieces the total loss is not "again" exp(−C√(ab)), it is worse. The conclusion ("smaller pieces do not help") is right.

Old:
```latex
But there are $2\sqrt{ab/\kappa}$ steps, so the total loss is again $\exp(-C\sqrt{ab})$.
```
New:
```latex
But there are $2\sqrt{ab/\kappa}$ steps, so already these two losses give the factor $\exp(-C\sqrt{ab})$ again. The other losses, on the vertical line in Step~6 of that proof and in Lemma~\ref{l:transfer}, are a constant fraction of $M$ for every $\kappa$.
```

**2. (minor (credit))** Section 1.4, "One corner", line 153. Section 2.5 of [N93] is cited here only for the theorem, not for the method; the first paper cites it for both.

Old:
```latex
Nazarov's one-sided combinations of translates for a continuum of periods, which are glued by the corona theorem.
```
New:
```latex
Nazarov's one-sided combinations of translates \cite[Section~2.5]{N93}, here for a continuum of periods, which are glued by the corona theorem.
```

**3. (cosmetic)** Corollary 1.3, line 100. The hypothesis f ∈ L²(ℝ) is missing.

Old:
```latex
Let $\Phi$ and $\Psi$ majorize $|f|$ and $|\hat f|$ in distribution on $\Rm$, and let $p,q>0$. Then
```
New:
```latex
Let $f\in L^2(\R)$, let $\Phi$ and $\Psi$ majorize $|f|$ and $|\hat f|$ in distribution on $\Rm$, and let $p,q>0$. Then
```

**4. (cosmetic)** Section 3.1, sentence after Proposition 3.1, line 325. E is sparse at 0 (standing hypothesis of Section 3). This is a condition on size and position of the pieces near 0.

Old:
```latex
There is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.
```
New:
```latex
Except for \eqref{eq:sparse} there is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.
```

**5. (cosmetic)** Lemma 3.3, line 418. The proof uses that E is sparse at 0. The lemma is quoted in Section 4.6, so the hypothesis should stand in it.

Old:
```latex
Let $a>0$ and $s\ge0$, let $|E|\le a$, $\nm{u\one_{\Rm\sm E}}\le\eps$ and
```
New:
```latex
Let $a>0$ and $s\ge0$, let $E$ be sparse at $0$, $|E|\le a$, $\nm{u\one_{\Rm\sm E}}\le\eps$ and
```

**6. (cosmetic)** Section 4.3, line 465. What is exchanged is not clear as printed: e depends on f, T and S.

Old:
```latex
By (S2) this number does not change if we exchange $(f,T)$ and $(f^\sharp,S)$.
```
New:
```latex
By (S2) this number does not change if we replace $(f,T,S)$ by $(f^\sharp,S,T)$.
```

**7. (cosmetic)** keywords, line 48. The theorem of Amrein and Berthier is not mentioned in the text.

Old:
```latex
decay in distribution, Amrein--Berthier theorem, Morgan's theorem
```
New:
```latex
decay in distribution, Morgan's theorem
```

## 3. The points named in STATUS.md

1. *Theorem 1.5, Lemma 3.3 (one reader before).* Derived again: V = e^(2πisx)u is in H², |k| ≤ e^(12πas) in the half-strip of height 6a, 1/2 − 1/(6π) = 0.447 > 7/16. The first norm at (T,0) does follow from the second norm at (T,S), because v = P_(>S)f is small on (−∞,T) outside of E. 12·17π = 640.9 < 641, 7/16 − 641/3200 = 0.237 > 0.23. No condition on Σ near 0 is used. Correct.
2. *Proposition 3.1, Steps 5 and 6.* On ℝ₊ the function u is not small, but |φO_L| ≤ ε there; this is the reason for φ. Theorem 2.4 is used on the real line only in the form that is proved. The factor 1/φ is used only for Re z ≤ 0, where it is at most ε^(−1/2). The point 0 is allowed in Lemma 2.3. Correct.
3. *Proposition 4.2 (A).* Two earlier corners are enough because P_(<S′) = P_(<S′)P_(<S). T′ = −∞ and S′ = −∞ are covered. Correct.
4. *Induction.* δ at (i,j) is at most δ_(k−1) ≤ 1; the order of the constants is C₃, then C₁, then C₂. Correct.
5. *Lemma 4.3.* The proof works for every measurable E, |E| = 0 included, and for A₀ = 0.
6. *Proposition 5.1.* 0 ≤ m_k ≤ 1, m_k → e^(−2π); |T_k||S_k| ≤ 324 log⁴M_k against N_k ≥ M_k^(1/2). Correct.
7. *Corollary 1.3 (b), Remark 6.3 (one reader before).* Correct.
8. *Section 1.3.* The comparisons are correct, see Section 5.

## 4. Log

**Sections 1 and 2 (lines 56-309).** Derived again: (1.3)/(1.4) and "inf attained"; Cor. 1.3 (a), (b) from Thm 1.1; Q1 => Q2 => Q3; the "consequently" part of Thm 1.4 (g = P_{>S}(f 1_{x>T}), h = P_{<S}f + P_{>S}(f 1_{x<T})); (2.1)-(2.3) with the constant 1/sqrt2; (S1), (S2); Lemma 2.1 (entropy <= log 2); Lemma 2.2 (1/32, 15/32 > 7/16, Hoelder); Lemma 2.3 (orientation, eta -> 0, the point 0); outer functions; Thm 2.4 from the corona theorem for sequences. All correct.
**Section 3 (lines 311-435).** Prop. 3.1: scaling r = 1/(64b); sigma <= 1/32; mean of log|q_L| is 0; r_L; "x not in e_L => x-kL not in E"; the sum over k (max 3/2 at tau = 2); Jensen for dL; Step 5: identity int u phi Psi = int int (u-A_L) phi O_L v_L, |phi O_L| <= eps on e_L and on R_+, delta^{-3} <= 8 eps^{-3gamma}, 3gamma+1/31 = 0.1523 < 0.16; Step 6: h small on R\E, 0.84*31/32 = 0.8138, eps^{-1/2}*eps^{0.81}. Prop. 3.2: |v^| = B|W(xi-i eta)|, 1/2-1/(2pi) > 1/3, 7/48-0.063 = 0.0828 > 1/14. Lemma 3.3: V^ = u^(.-s), 1/2-1/(6pi) = 0.447 > 7/16, |k| <= e^{12 pi a s}. All correct.
**Section 4 (lines 437-569).** Lemma 4.1: kappa = 2eps, B = 2 gives 4 eps^{7/16}; (b) by (S2). Prop. 4.2: (4.1), (4.2) with u = f 1_{(T',inf)}, v = P_{>S'}u; b_0 = max(|Sigma_0|, c_5/(1+|E_0|)) gives |E_0| <= c_5/b_0 in both cases; eps <= delta <= new eps in the transfer; 1/4*7/16 = 7/64, 1/14*7/16 = 1/32; w <= 16a gives 200bw <= 3200ab; T' or S' = -inf. Lemma 4.3: good <=> running minimum of phi; |I| <= 16|E cap I|; sup I is good because T is good; pairs of steps; a_* > 0 arbitrary, |E| = 0 allowed. Proof of Thm 1.4: delta_1 = eps, delta <= delta_{k-1} <= 1, (4.4), choice of C_1 (the "+2" gives 2*32^{n+m} <= exp(..)). Proof of Thm 1.5: 12*17*pi = 640.9, 7/16-641/3200 = 0.2372, 4*2^{7/16} = 5.4 <= 8, f_1 = f 1_{x>T} + P_-(f 1_{x<T}). All correct.
**Section 5 (lines 570-645).** (5.1) (cases f^*(a) > 0 and = 0); Prop. 5.1: m_k, int P^2 = 1/(2 pi y), arctan t >= t/2 on [0,1], theta_k, |G|^2 <= 4 p^{2theta}(1+rho^2); Thm 1.2: scaling M -> M+log||f||, C_1 sqrt(c_0) = 1/4, |T_k|,|S_k| <= 18 log^2 M_k; Thm 1.1: C_* = 3c^{-1/2} gives 9/2 > 2; Cor. 1.3 (a), (b). All correct.
**Section 6 (lines 646-665).** Remark 6.2: Gaussian M/pi; 2/C with C -> 4pi^2 gives 1/(2pi^2). Remark 6.3: ||f|| = 1, erfc(t) <= e^{-t^2} gives M = pi ab/4 for a = b; e^{-pi} = 0.0432; ||P_{<S}(f 1_{x<T})|| >= 0.956. Remark 6.4: h = conj(H^). All correct; 6.1 is a comment (true for the two losses it names).
**Citations.** [OSU] Theorems 1.1, 1.2, 1.4, Cor. 1.3, Prop. 3.1, 4.1, Section 4, Remark 7.2: as cited (opened). [SOU] Corollary 4 (i), (iv), Theorem 2: as cited (opened). [SHARP, Theorem C], [OSM]: as cited (opened). [TW, (1.1)]: opened, arXiv:1208.3410: hypothesis 1 >= sum |f_k|^2 >= delta^2, delta <= 1/2, sequences, bound C delta^{-2} log(1/delta): as used. [N93]: author's file not reachable today (archive does not answer); quotation, Cor. 2.3 (1/130, e^{-66ab}), Sections 2.3, 2.5 were confirmed from this file by auditor 2 of the first paper (29 December).

**Own programs (a few minutes, not kept in the repository).** Lemma 4.3 in exact arithmetic for 4000 random sets: all conditions hold, n/(1+2a/a_*) ≤ 0.72. Step 4 of Proposition 3.1: the maximum of the sum is 3/2, at τ = 2. Lemmas 2.1 and 2.2 for 400 random rational functions and sparse sets: left side/right side ≤ 0.67, 0.35, 0.29. Lemma 2.3 for 60 random cases: error of the identity ≤ 2·10⁻⁴ (quadrature).

## 5. Sources and credits

| Source | Opened | Result |
|---|---|---|
| [OSU], [SOU], [SHARP], [OSM] | yes | all statements, numbers and constants are as cited |
| [TW, (1.1)] | yes (arXiv:1208.3410) | same hypothesis, same bound, for sequences |
| [N93] | **no**, the archive did not answer today | quotation, Corollary 2.3, Sections 2.3 and 2.5: confirmed from this file by auditor 2 of the first paper on 29 December; the quotation here is the same |
| [Dem], [BD], [DKSTW] | no | confirmed by auditor 2 of the first paper; the same citations are used here. For [DKSTW] he confirmed the content, not the section number 3.5 |
| [Car], [Ros], [Tol], [Tre], [Mor] | no | general references, not needed beyond [TW] |

Novelty: one web search found no quantitative theorem with both conditions on half-lines. The paper claims nothing as new that I know from elsewhere. Formal points: author line, metadata, sentence in the acknowledgments, no e-mail addresses, no undefined references: in order.

## 6. Sheet N130 (md5 0b2122b46265879addb1157c7a86fb6b)

Theorems B, C and Corollary D agree with Theorems 1.1, 1.2, 1.4 and Corollary 1.3 (a). I found no wrong sentence in the new parts (header, "Both conditions in distribution", "What remains open"). Two changes when the paper is final:

**S1.** Line 189. Old: `13~pp.; draft, paper audit pending` New: `13~pp.; paper final, passed two independent paper audits`

**S2.** Line 108. Theorem 1.5 of the paper is stronger than Theorem R, and the sheet does not say so. Old: `Theorem~R is not contained in Theorem~C, because there the frequencies are cut at $0$.` New: `Theorem~R is not contained in Theorem~C, because there the frequencies are cut at $0$. But it is also true with $\sqrt{ab}$ in place of $ab$ and with $X\in[0,17a]$ (Theorem~1.5 of the paper on Theorems~B and~C).`

## 7. Optional

1. Remark 6.2: the number η is not needed. By [SOU, Theorem 2] with a_k = b_k = k and K_k = √k there is one f ≠ 0 with liminf (1/M)(1+A_f(M))(1+B_f(M)) ≤ 1/(2π²).
2. Corollary 1.3 (b), the border case 1/p+1/q = 2, can now go to the sheet (Corollary D).
