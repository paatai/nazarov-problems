Curated by Paata Ivanisvili

# N133, paper zygmund-exponent-one: paper audit 2

**Verdict: ACCEPT WITH FIXES** (no fatal, no major issue; 4 minor, 2 cosmetic). Finished: 29 December 2026, 10:19 PM PT. Audited: EX/integration/n133/paper/zygmund-exponent-one/main.tex, md5 677f24e87d07c48917a70844d8fa14c9 (version 1.1).
Started: Tuesday, 29 December 2026, 10:05 PM PT. The report of the other auditor was not opened.

## 1. Table of all statements

"Derived" = I derived the proof again line by line and recomputed the constants.

| Statement | Verdict | What was checked |
|---|---|---|
| Theorem 1.1 | VALID | from 1.4 and 3.2; 14 + 3 = 17; β* = 1 |
| Proposition 1.2 (one reader so far) | VALID | derived; R(Λ) = 1 checked by program for the first six blocks; all m in (0,1/2] |
| Theorem 1.3 (i), (ii); s = 1; the remark on Havin's question, a > 18 (one reader so far) | VALID | derived; s = 1 is Theorem 1 of [Iv2] with s = 2, read there |
| Theorem 1.4 | VALID | Sections 4 to 7, derived |
| Theorem 1.5 (one reader so far) | VALID, proof WITH FIX | derived; the list of changes in Section 10 is not complete (issue 1) |
| Definition 3.1, Theorem 3.2, Proposition 3.4 | VALID | derived; the terminal case, the constant 2^15 and the final sum |
| Lemma 3.3 | VALID | matrix, Hilbert–Schmidt bound |
| Lemmas 3.5, 3.6 | VALID | 2d indices; 1/16, 7/8, 11/16 ≥ 1/2; exchangeability; 20M |
| Lemma 3.7 | VALID | κ₁² ≤ Cn³, Cauchy–Binet, Andréief, Parseval |
| Lemma 3.8, (3.7) to (3.9) | VALID | continuity argument, at most M₀ steps, Vitali, 80Q, classes (α), (β) |
| Lemma 4.1 | VALID | derived; 8·1264^{2(b−1)} ≤ e^{20b}; no counterexample in 80 random cases |
| Lemma 4.2 (a), (b) | VALID; (a) is KNOWN with a better constant (issue 3) | derived; kernels computed in 28 random cases |
| Proposition 4.3 | VALID | derived; 108, 112, 1016, 130048; loss (14/64)ϰ\|J\|; end of the proof |
| Lemma 5.1 | VALID | Σa_i ≤ ηΔ/2 |
| Lemma 5.2 | VALID | derived; Hermite interpolation, k^k-splitting, C₃ is chosen before c_* |
| Lemma 5.3 | VALID | derived; Σ₂ is open; n ≥ 3; energy outside of Σ |
| Lemmas 6.1, 6.2, 6.3 and (6.2), (6.3) | VALID | kernels, tails, (T1) = 1/4, (T2) |
| Lemma 7.1 | VALID | Steps 1 to 9 derived; order of c₈, c₇, C₈, n₀ |
| Lemma 7.2 | VALID | N_* < 1 included; sup of the set 𝓡 attained |
| Section 7.4, (7.14) to (7.16) | VALID | telescoping, last scale, charged frequencies, growth terms |
| Proposition 8.1 (i), (ii) (one reader so far) | VALID | derived; (i) tested for n < 400 |
| Section 9, elementary argument for s > 1 | VALID | derived |
| Section 11.1, 11.2 | VALID WITH FIX | issues 2, 4; the descriptions of proofs A, B, C were compared with the sheet and with the introduction of constructor_C.md only, those proofs were not audited |

## 2. Issues

No fatal and no major issue. Four minor ones (1 to 4), two cosmetic ones (5, 6). Line numbers are those of main.tex.

**1. (minor) Section 10, lines 1085–1092: the list of the places where n = R/ν was used is not complete.** Two places are missing: Section 3.1, line 223 (if |f| is constant, "log 1/|E| ≤ n"), and the last line of the proof of Theorem 3.2, line 259 ("4/|E| ≤ 4n"). Both are harmless with 1/|E| ≤ n^{q/2}. All other uses are in the list (I went through Section 3: Lemma 3.3, n_j ≤ 2n and the sum of the c_j, the terminal case, Lemmas 3.6 and 3.7, κ₃ and B, (3.9)). Replace the item "Iteration" by:

```latex
\item \emph{Constant modulus and iteration.} Let $n=n(|E|)$. Since $R,K\ge1$, we have $\frac1{|E|}\le n^{q/2}$. So $\log\frac1{|E|}\le\frac q2\,n\le\frac q2\,\Phi_F(2n)$ if $|f|$ is constant, and the factor $\frac4{|E|}$ in the last line of the proof of Theorem~\ref{t:red} is at most $4n^{q/2}$. Moreover $n(\frac{|E|}2)\le2n$ and $\sum_jc_j\le2\log\frac2{|E|}\le C_q\log(2en)$.
```

**2. (minor) Section 11.2, item (4), line 1112: Nazarov's remark is quoted without its restriction.** According to the project's record of the source (targets/zygmund-exponent/NOTE.md, 3.2: l. 210–214 of logp.tex) he writes that the power "cannot be replaced by −1/(2p−1)+ε even for arcs E (at least for p=4,6,⋯)". Replace the last sentence of the item by:

```latex
Nazarov \cite{N95} remarks that $\frac1{2q-1}-\eps$ is not possible, even for arcs $E$, at least for $q=4,6,\dots$.
```

The sheet has the same omission (item "Subclasses" of Section 2): add "(at least for $p=4,6,\dots$)" after the quotation.

**3. (minor, credit) Section 1.4, line 163, last sentence: Lemma 4.2(a) is a published theorem.** P. Borwein and T. Erdélyi (Proc. Amer. Math. Soc. 134 (2006), 3243–3246) prove for every translation invariant space of dimension q, also with complex frequencies, |P(x)|² ≤ (2q/d)∫_{x−d}^{x+d}|P|² (their theorem with p = 2 and n+1 = q). The paper has 11q/d and refers to [Er, Section 2]; there the bounds are for an end point of the interval and have the factor q². Replace the sentence by:

```latex
Lemma~\ref{l:point}(a) is known: Borwein and Erd\'elyi \cite{BE2} proved it, with the factor $\frac{2q}d$, for all translation invariant spaces of dimension $q$. Inequalities of this type at an end point of the interval are in \cite[Section~2]{Er}.
```

and add to the bibliography:

```latex
\bibitem[BE2]{BE2}
P.~Borwein and T.~Erd\'elyi, \emph{Nikolskii-type inequalities for shift invariant function spaces}, Proc. Amer. Math. Soc. \textbf{134} (2006), no.~11, 3243--3246, \href{https://doi.org/10.1090/S0002-9939-06-08533-9}{doi:10.1090/S0002-9939-06-08533-9}.
```

The proof can stay (it is three lines after Lemma 4.1).

**4. (minor, wording) Section 11.1, line 1099: "Its author knew the statement …".** The paper names one curator, so a reader cannot know who this "author" is. Replace the first three sentences by:

```latex
The proof in Sections~\ref{s:remez} to~\ref{s:steps} was found after three other ones and independently of their proofs: only the statement of the theorem and the statements of the key lemmas of two of them (A and B below) were known when it was written. The typical point, the clusters, the charged frequencies and the jump come from these statements.
```

**5. (cosmetic) Lemma 5.2, (5.1):** the first condition follows from the second one, because N(ξ,t_*) ≥ 1 gives γ(ηΔt_*)^α ≥ 20. One can delete it, or add "(the first condition follows from the second, since $N(\xi,t_*)\ge1$)".

**6. (cosmetic) Lemma 6.2, line 699:** the tail estimate in its proof needs its own lower bound for n. Write "Let $n\ge n_1(A)$ (we increase $n_1(A)$ if necessary)".

## 3. Own derivations and tests

**3.1 The chain of exponents.** (7.10): the Remez loss is C ℓ^8 ϱK₊q_G (v ≤ Cℓ²ϱK₊, T ≤ Cℓ², ϰ ≥ c/ℓ², so vT²/ϰ ≤ Cℓ^8ϱK₊), and D ≤ 10ℓΔ gives ℓ^9. With K₋ ≥ K₊/e groups the factor K₊ cancels: D ≤ Cℓ^9ϱ·Ch(a). The number N_* = c₇/(ℓ^8ϱ) is what Step 9 needs (Cℓ^9ϱK₊m ≤ Cc₇D with m ≤ CD/ℓ). A jump costs 24·2^ν ℓ and raises 𝒩 by at least 2^νN_*/(2ℓ), 𝒩 ≤ 2nℓ; so Σ2^{ν_k} ≤ 6nℓ²/N_* = Cnϱℓ^10, the same bound for the number of scales, and ℓ^4 per scale gives ℓ^14. The charged frequencies give ϱℓ^9·nℓ² = nϱℓ^11. The reduction adds ℓ² (windows, classes) and ℓ (iteration): 17.

**3.2 Places where a gap could hide, all closed.** (a) Lemma 7.1, Step 5: if y ∉ V, then the cell of y and both neighbours are typical, because V contains the neighbours of every non-typical cell. (b) Step 6: a frequency outside of the large sub-cluster β lies in a cluster of 𝒫(σ_{−1}) with at most #S/2 elements also when β exists. (c) Constants: C in Steps 5 to 9 depends on c₈ only; c₇ is chosen after it. (d) Lemma 7.2 with N_* < 1: K_{i,j}(D) ≥ N_* > 0 is an integer, so 𝒢_ν can be chosen not empty. (e) D = min(2D_k,u(a_k)) is not in 𝒟(a_k), because 𝒟(a_k) is an interval with left end point ℓ^4. (f) (T2) is used for clusters of 𝒫(n^5/r) for all r at once; the family of all clusters has at most 2n members. (g) Lemma 5.2: C₃ comes only from α ∈ [1/2,1], so c_* can be chosen after it.

**3.3 The four points that one reader had seen.** Theorem 1.5: (10.1) by duality; dimension 4·4^{2/q} ≤ 16; terminal case 2^{−15(1−1/q)} ≤ 2^{−7.5}; see issue 1 for the rest. Proposition 1.2: 2D_{i+1} > 3D_i, D_i < r < 3D_i for different blocks, the residue modulo b_i determines λ′; Bertrand gives 2p > 1/(3πe²m). Proposition 8.1(ii): 4e^{−s²/(4n)} = 4/(5n) < 1/n, the set {|Z| ≥ s} is closed, p_N has period 1. Havin's range: ∫(log t)^{17−a}dt/t < ∞ if and only if a > 18; a general f needs a slightly smaller a > 18, as the text says. **All four are correct.** So these statements now have a second reader.

**3.4 Programs** (EX/n133_audit2_code; support only, no proof depends on them). tests.py: R(Λ) = 1 for the blocks of p = 3,…,17 (56 elements, all differences); bounds for |J_p| and (8.1) for all primes < 2000; |f_p| on J_p for p = 5, 7, 11; Proposition 8.1(i) for n < 400; the limit distribution in 8.1(ii). tests_sec4.py: Lemma 4.1 (minimal norm: at most 0.21 for 𝓑 = {0}, claimed 4/9) and Lemma 4.2 (kernels: at most 0.56·q/d in (a), claimed 11). No counterexample.

## 4. Quoted results and credits

| Source | Read | Result |
|---|---|---|
| Borwein–Erdélyi 2000, Theorem 1 | author's PDF (abstract and theorem) | quoted correctly |
| Nazarov 2000 | publisher's abstract | quoted correctly (0 ≤ q ≤ 2, \|E\| ≥ 1/3) |
| Erdélyi 2016, Theorem 14.5, Section 2 | arXiv 1602.02315 | 14.5 correct; Section 2: issue 3 |
| Sartori 2023, Theorem 4.3; Friedland 2026; Kovrizhkin 2003, Lemma 1 | arXiv (first two); indexed full text (third) | quoted correctly |
| [Iv1] Propositions 6.2, 6.3; [Iv2] Theorem 1; sheet N133 (a), (b) | repository | quoted correctly |
| Nazarov 1993 (Theorems 1.5, 2.2, 3.6, Corollary 3.7, § 3.4), Nazarov 1995 | **not opened by me**: the archive and the author's page refuse automated access, and I did not try to get around this | compared only with the verbatim records of the project (catalog/papers/P005.md; targets/zygmund-exponent/NOTE.md): the long quotation and the statements agree; issue 2 |
| Nazarov 1992 (Havin's question) | not opened; record P004.md | agrees |
| Hörmander, Deshpande et al., Erdős–Turán, Zygmund | not opened | standard |

*Novelty.* Two short searches (a bound with the exponent 1; local inequalities of Turán–Nazarov type with a loss e^{Cnϱ}) gave nothing beyond the papers that are quoted. The claim "new as far as we can tell" for Theorems 1.1 and 1.4 is fair.

## 5. Sheet N133 (md5 f064555e04ffdb6801ba96ed01cf6752)

The statements about the answer are correct as printed: Theorems 1, 2(a), 3 and 4, the steps 1, 2, 4 and 5 of the outline, and "What remains open". They follow from the paper, which is stronger: log^20, log^17 and a > 21 on the sheet (version A) against log^17, log^14 and a > 18. **Not examined here:** step 3 of the outline (proof A, which is not in the paper) and the proofs of the earlier results (a) to (f). When the paper is published:
- replace "is in preparation" (paragraph "Papers") by "contains the blind proof of Theorem 3 and therefore the better powers $\log^{14}(en)$ in Theorem 3, $\log^{17}$ in Theorems 1, 2(a) and 4, and $a>18$ in (ii) of \emph{What remains open}";
- Theorem 4: "so far read by one reader only" can be changed, see 3.3;
- item "Subclasses": add the restriction of issue 2;
- optional: "One spectrum" can be replaced by the stronger Proposition 1.2 of the paper (all measures m ≤ 1/2).

## 6. Optional improvements

1. Theorem 1.1: say in one sentence where the three extra logarithms come from (now only in Section 11.2(1)).
2. Section 7.1: remind the reader that u(a) ≥ ℓ^4 makes all e^{u(a)−D/2} ≥ 1 (used in (7.4)).
3. Lemma 7.1, Step 3: name the length 2h and η = 1/8 before Lemma 5.3 is quoted, since Δ has another meaning there.
4. Section 3.2: say that the median σ exists in (0,1/2) because 0 < r(z) < 1/2 on E°.

## Log
- 10:07 PM PT Sections 1 and 2 read; Section 3 (Theorem 3.2, Lemmas 3.3, 3.5 to 3.8, Proposition 3.4) derived again line by line with all constants: VALID, no issue.
- 10:08 PM PT Section 4 (Lemmas 4.1, 4.2, Proposition 4.3) derived again: VALID; constants recomputed: 8*1264^{2(b-1)} <= e^{20b}, 4/9*24 < 11, 48q/s, 108, 112, 1016, 130048, loss (14/64) kappa|J|, contradiction at v < kappa/24.
- 10:10 PM PT Sections 5 and 6 (Lemmas 5.1 to 5.3, 6.1 to 6.3, setting) derived again: VALID. Recomputed: sum of a_i = eta*Delta/2; n_i <= m_i/10; k <= 13.66 m_i'; Z_i = 16 C_3 c_* t_i, C_3 independent of c_*; sum of e^{-2m_i} = 0.49; Sigma_2 is open; (T1) 6*5/120 = 1/4. Remark: the first condition in (5.1) follows from the second (N(xi,t_*) >= 1).
- 10:11 PM PT Section 7.1 and Lemma 7.1 (Steps 1 to 9) derived again: VALID. Checked: (1+theta)^{8 ell} <= e^{0.4} < 3/2; existence of l; |Q_z| bounds with g <= 17D; hypotheses of Lemmas 6.1/6.2 at all five uses (products n^4, n^7/2, n^10 theta/4, w sigma_0/3); typical neighbours; Step 6 charging; T^2/kappa <= C ell^6; C ell^9 rho K_+ m <= C c_7 D with C independent of c_7.
- 10:11 PM PT Lemma 7.2 and Section 7.4 derived again: VALID. Checked: r_* <= n^{-15}a for j >= 1; absorption of e^{-n^2}; G_nu not empty because K_{i,j}(D) >= N_* > 0 is an integer; a' = sup R lies in R (left-continuity) and a' < r_*; D = min(2D_k,u(a_k)) is outside of D(a_k); telescoping with u_+; 4+2 <= 6; 15(M+3)-3 >= 10(M+2); sum of Gamma <= 2u(a_1); k_0 ell^4 gives ell^14; ell^14 log^3 = log^17. So Theorems 1.1, 1.4, 3.2 hold as printed.
- 10:13 PM PT Sections 8 to 10 derived again. Proposition 1.2 (Steps 1 to 3), Proposition 8.1 (i), (ii), Theorem 1.3 and Havin's range a > 18: VALID. Theorem 1.5: VALID, but the list of the places where n = R/nu was used is not complete: the case |f| constant (log 1/|E| <= n) and the last factor 4/|E| <= 4n are missing (both trivial with n^{q/2}); minor.
- 10:13 PM PT Section 11 and the bibliography read; now the sources
- 10:16 PM PT Literature: BE (Math. Ann. 316, Theorem 1), N00 (publisher's abstract), Er Theorem 14.5, Sartori Theorem 4.3, Friedland, Kovrizhkin Lemma 1, Iv1 Propositions 6.2/6.3, Iv2 Theorem 1 (s=2) compared: agree. Lemma 4.2(a) is known: Borwein-Erdelyi, Proc. AMS 134 (2006) 3243-3246. N93/N95: archive and author's page refuse automated access; compared with the project's verbatim records only. N95's remark on 1/(2q-1) has the restriction q=4,6,... that the paper drops.
- 10:18 PM PT table and issues 1 to 6 with LaTeX texts written
- 10:19 PM PT Sections 3 to 6 written; verdict ACCEPT WITH FIXES
- 10:19 PM PT wording of Section 5 corrected (what was not examined); finished
