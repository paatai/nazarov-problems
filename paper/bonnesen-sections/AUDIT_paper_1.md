# Paper audit 1: `paper/bonnesen-sections/`, version 1 (problem N110)

Auditor: paper auditor 1 (independent; no other auditor's report was read).
Audited object: `main.tex` md5 `99a7062e2ac64be606a33fa93c197ea4` (source commit e7800f14), `main.pdf` md5 `7f370bce848bf6063a9a025bd7f944b6`, 15 pages.
No git writes were made and `main.tex` was not edited (its md5 is unchanged at the end of the audit). Scratch files are in `code_audit1/` (scripts and text outputs only).

## Verdict: PASS WITH FIXES

All the mathematics checks out. I read every proof line by line, and all are correct. That includes the four items no earlier check saw (Corollary 5.4, Lemma 5.8, Corollary 5.9, Remark 6.6(2)) and the writer's own proofs of Propositions 9.1 and 9.4. All ten scripts that have stored outputs reproduce them byte for byte, and so does the Lemma V search for s = 2, L ≤ 13. Every number in Table 1 and in §10 matches the stored outputs. The formalities pass, and a clean rebuild gives the same text as the stored PDF.

The required fixes are all wording or bibliography; none touches a theorem:

- two scope statements that go beyond what is proved (the abstract, and the introduction's sentence on Lemma V and Corollary E);
- two inaccurate descriptions of the numerics (introduction and §9.3);
- two credit sentences that do not match the audit or the cited document;
- one implication written as an equivalence ("i.e.");
- two bibliography entries.

## Required fixes

Every old text below occurs exactly once in `main.tex`. I checked this with `code_audit1/apply_fixes_check.py`, which also applies all required fixes to a scratch copy under `/tmp`. The patched copy builds with 0 errors, 0 warnings and 15 pages (`code_audit1/apply_fixes_check.txt`).

### R1. The abstract and §1.3 overstate what Lemma V would settle

Lemma V is the open step of the *second-order* analysis. The paper itself says (§1.3 and Remark 9.5) that Lemma V would not by itself give a local theorem for individual bodies. The coordinator's verdict also lists "Lemma V and the local problem for general smooth bodies" as remaining open, so Lemma V is not "the remaining step near the ball".

**(a) Location:** abstract, last sentence.

Old:
```latex
The remaining step near the ball is the uniqueness statement
```
New:
```latex
At second order the question reduces to the uniqueness statement
```

**(b) Location:** §1.3, the sentence just before Lemma V.

Old:
```latex
The missing step is the following uniqueness statement.
```
New:
```latex
The missing step at second order is the following uniqueness statement.
```

### R2. §1.3: the Lemma V / Corollary E sentence lacks the C³ qualification

Corollary E assumes families that are smooth only into C³(S²). By Remark 8.1 (and the hostile audit's fix m2), Lemma V as stated, for C^∞ functions, removes the polynomial hypothesis only for families that are smooth into C^∞. For the families of Corollary E as stated, Lemma V is needed for odd C³ functions. The paper's credit paragraph says this fix was incorporated, but the introduction does not reflect it.

**Location:** §1.3, the paragraph after Lemma V.

Old:
```latex
Lemma~V would remove the polynomial hypothesis from Corollary~\ref{corE} (Remark~\ref{rem:conditional});
```
New:
```latex
Lemma~V would remove the polynomial hypothesis from Corollary~\ref{corE} for families that are smooth into $C^\infty(\Sp)$, and Lemma~V for odd $C^3$ functions would remove it for all families as in Corollary~\ref{corE} (Remark~\ref{rem:conditional});
```

### R3. §1.3: the summary of the numerical search is inaccurate

Table 1 and the paper's own "Reading" in §9.3 say three things that the current sentence contradicts:

- **J₁ is still decreasing.** min J₁ falls by 5% and 3% in the last two steps, and "the data do not decide whether inf J₁ > 0". So "we found no approximate solution with derivative weights" overstates.
- **Minimizers are not all concentrated in degree 3.** The J₀ minimizers keep only about 45% of their energy there, and the J₁ minimizers 82% at L = 19, a share that is still falling.
- **Only J₁ reaches L = 19.** J₂ stops at L = 17 and J₀ at L = 15.

**Location:** §1.3, the paragraph after Lemma V.

Old:
```latex
among odd functions with harmonics of degrees $3$ to $19$ we found no approximate solution with derivative weights, and approximate minimizers stay concentrated in degree $3$.
```
New:
```latex
over odd functions with harmonics of degrees $3$ to $L$, the computed minima of the two residual functionals with derivative weights decrease slowly (up to $L=19$ and $L=17$), with minimizers keeping $82\%$ and $98\%$ of their energy in degree $3$, while the minima of the unweighted functional decrease steadily (up to $L=15$) and its minimizers keep only about $45\%$ of their energy in degree $3$ (\S\ref{sec:numerics}).
```

### R4. §9.3: the number of random starts

`run_lemmaV_s2.sh` runs `python3 lemmaV_search.py $L 1 4` for L = 17 and 19, i.e. four random starts for s = 1. The warm start is real: `lemmaV_search.py` loads `/tmp/lemmaV_best_L{L-2}_s{s}.npy` when that file exists, and saves its own best minimizer at the end.

**Location:** §9.3, first paragraph.

Old:
```latex
by L-BFGS from six random starts and a warm start from the previous $L$.
```
New:
```latex
by L-BFGS from six random starts (four for $s=1$, $L=17,19$) and a warm start from the best minimizer for $L-2$.
```

### R5. §1.4: the credit for Proposition 4.4 must match the audit

The coordinator's verdict says "Proposition 2.3 known in substance"; the constructor's Proposition 2.3 is the paper's Proposition 4.4. The hostile audit's novelty table says "exact P_K formula KNOWN".

**Location:** §1.4, first paragraph.

Old:
```latex
Proposition~\ref{prop:brightness} and the exact projection formula (Lemma~\ref{lem:projection}) are known.
```
New:
```latex
Proposition~\ref{prop:brightness} is known in substance, and the exact projection formula (Lemma~\ref{lem:projection}) is known.
```

### R6. §1.2: "i.e." asserts an equivalence that is false

MM96 Theorem 4 is a statement about CK ⊂ int ΠK. That inclusion implies M_K = ρ_CK < ρ_ΠK ≤ h_ΠK = P_K everywhere, but the converse fails because of Martini's equality cases (quoted in MM96 and in GG99 §2).

Example: take an oblique circular cylinder K = D + [0,1]s, where D is the unit disc in u^⊥ and 0 < ⟨s,u⟩ < 1. Then:

- M_K(u) = π, while P_K(u) = π + 2|s − ⟨s,u⟩u| > π;
- P_K(s) = π⟨s,u⟩, so ρ_ΠK(u) ≤ P_K(s)/⟨s,u⟩ = M_K(u), hence ρ_CK(u) = ρ_ΠK(u).

So at u the strict inequality M_K < P_K holds while CK touches ∂ΠK.

**Location:** §1.2, paragraph "Equal constants", last sentence.

Old:
```latex
the relation $CK\subset\interior\Pi K$, i.e.\ $M_K<P_K$ everywhere, holds
```
New:
```latex
the relation $CK\subset\interior\Pi K$, which implies $M_K<P_K$ everywhere, holds
```

### R7. §1.4: the description of Gardner's update is not supported by the document

I searched the full text of the update (Version 3.0, September 14, 2026, at https://faculty.gardner.wwu.edu/Update%20Version%203_0.pdf). It never mentions Bonnesen. Its only report touching the question is the one on Problem 8.9 of [Gar06]:

> Nazarov, Ryabogin, and Zvavitch [217] provide a strong negative answer to part (i) of this problem when n ≥ 4 is even, by constructing non-congruent coaxial bodies of revolution K and L with ΠK = ΠL, CK = CL, and IK = IL. Parts (ii) and (iii) appear to be open.

Here [217] is NRZ13. The phrase "lists Bonnesen's problem as open without special cases" comes from the hostile audit's novelty table, not from the coordinator's verdict. It cannot be verified against the update, and part (i) does have a special-case answer. The new text says only what the update says.

**Location:** §1.4, first paragraph.

Old:
```latex
or in Gardner's update \cite{Gar26}, which lists Bonnesen's problem as open without special cases.
```
New:
```latex
or in Gardner's update \cite{Gar26}, whose report on the related Problem~8.9 of \cite{Gar06} mentions only the non-uniqueness examples of \cite{NRZ13}.
```

### R8. Bibliography [GG99]: pages and the second author's initials

zbMATH 0935.52007 and the first author's CV (faculty.gardner.wwu.edu/resume.pdf, item 56) both give pp. 593–613. Crossref and the article's title page give "A. A. Giannopoulos". Only the second author's web page gives 593–614, which is probably the source of the writer's "correction". The journal's site was unreachable.

**Location:** bibliography, entry GG99.

Old:
```latex
R.~J.~Gardner and A.~Giannopoulos, \emph{$p$-cross-section bodies}, Indiana Univ. Math. J. \textbf{48} (1999), 593--614.
```
New:
```latex
R.~J.~Gardner and A.~A.~Giannopoulos, \emph{$p$-cross-section bodies}, Indiana Univ. Math. J. \textbf{48} (1999), 593--613.
```

### R9. Bibliography [RYZ12]: missing series volume and editors; year

zbMATH 1276.52001 gives "Springer Proceedings in Mathematics & Statistics 25, 327–337 (2013)", and the volume's Crossref record (issued 2013) lists the editors D. Bilyk, L. De Carli, A. Petukhov, A. M. Stokolos and B. D. Wick. Only the chapter's Crossref record carries 2012, its online-first date (12 September 2012).

The internal key `RYZ12` is kept, so no `\cite` changes; only the printed label becomes [RYZ13]. The quoted "Question 10" and the Nazarov sentence in §1.2 are verbatim (checked against the authors' preprint, `math.kent.edu/~ryabogin/RYZ.pdf`).

**Location:** bibliography, entry RYZ12.

Old:
```latex
\bibitem[RYZ12]{RYZ12} D.~Ryabogin, V.~Yaskin and A.~Zvavitch, \emph{Harmonic analysis and uniqueness questions in convex geometry}, in: Recent Advances in Harmonic Analysis and Applications, Springer Proc. Math. Stat., Springer, New York, 2012, 327--337.
```
New:
```latex
\bibitem[RYZ13]{RYZ12} D.~Ryabogin, V.~Yaskin and A.~Zvavitch, \emph{Harmonic analysis and uniqueness questions in convex geometry}, in: Recent Advances in Harmonic Analysis and Applications (D.~Bilyk, L.~De Carli, A.~Petukhov, A.~M.~Stokolos and B.~D.~Wick, eds.), Springer Proc. Math. Stat. \textbf{25}, Springer, New York, 2013, 327--337.
```

## Optional suggestions

Each old text below is also unique in `main.tex`. Applying all required and optional fixes together still builds with no errors or warnings, but the paper grows to 16 pages.

- **O1** (§2.1). In Sch14 a "convex body" is any non-empty compact convex set and may lack interior points; the paper's convex bodies do not. Old `is the support function of a unique convex body \cite[Thm.~1.7.1]{Sch14}.` → new `is the support function of a unique non-empty compact convex set \cite[Thm.~1.7.1]{Sch14}.`
- **O2** (Remark 6.6(2)). "Of either parity" can be misread as "even or odd", but the statement holds for every spherical polynomial. Old `for a spherical polynomial $\varphi$ of either parity only if` → new `for an arbitrary spherical polynomial $\varphi$ (not necessarily odd or even) only if`
- **O3** (Remark 7.1). It is not known that κ_L → 0. Old `The quantity that degenerates is` → new `The quantity that may degenerate is`
- **O4** (§1.3). (9.3) is quadratic in φ and of third order; "cubic" suggests a cubic nonlinearity. Old `as a local cubic-order equation plus one non-local term` → new `as a local quadratic equation of third order plus one non-local term`
- **O5** (Lemma 5.8). Corollary 5.9's comparison with Lemma 5.3 needs ε₁ ≤ c₀. Old `There are $\eps_1>0$ and $C$ such that, if $f\in C^3(\Sp)$` → new `There are $\eps_1\in(0,c_0]$, with $c_0$ as in Lemma~\ref{lem:sections}, and $C$ such that, if $f\in C^3(\Sp)$`
- **O6** (§9.3, "Reading"). Old `$\min J_0$ decreases towards $0$, with` → new `$\min J_0$ decreases steadily (by a factor of about $7$ from $L=3$ to $L=15$), with`
- **O7** (§9.3, "Reading"). The actual steps are 0.8%, 2.1% and 1.0%. Old `$\min J_2$ decreases by $1$--$2\%$ per step for $L\ge11$,` → new `$\min J_2$ decreases by about $1$--$2\%$ per step for $L\ge11$ ($0.8\%$, $2.1\%$, $1.0\%$),`
- **O8** (§1.4, disclosure). Propositions 9.1 and 9.4 carry † (hostile audit only), but their proofs in the paper are the writer's own, and so is the last sentence of Proposition 9.4 (positivity, and ≥ 15/2 for odd k ≥ 3). All of this is correct (verified below), so this is only a transparency fix. Old `Statements marked \newinpaper{} are new in this write-up and await audit;` → new `The proofs of Propositions~\ref{prop:tensorFunk} and~\ref{prop:mean} given here, and the last sentence of Proposition~\ref{prop:mean}, are new in this write-up. Statements marked \newinpaper{} are new in this write-up and await audit;`
- **O9** (bibliography Gar26). Add the URL. Old `\emph{Geometric Tomography, Second Edition: Corrections and Update}, Version 3.0, September 14, 2026.` → new `\emph{Geometric Tomography, Second Edition: Corrections and Update}, Version 3.0, September 14, 2026, \texttt{https://faculty.gardner.wwu.edu/Update\%20Version\%203\_0.pdf}.`
- **O10** (proof of Theorem A(b)). The mirror symmetry needs one line of justification. Old `every hyperplane containing $\ell$ is a mirror hyperplane.` → new `every hyperplane containing $\ell$ is a mirror hyperplane, because $SO(d-1)$ acts transitively on each sphere in $\ell^\perp$ centred at $0$ ($d-1\ge2$), so $K$ is also invariant under the reflections of $\ell^\perp$.`
- **O11** (abstract). As quoted in NRZ13 and ANRY23, Bonnesen's question was posed in R³; RYZ12 calls the n ≥ 3 version "an old question of Bonnesen", so the current wording is defensible. Possible rewording: "Bonnesen asked whether a convex body in $\R^3$ … must be a Euclidean ball; the question is open in every dimension $d\ge3$."
- **O12.** [GB85] has no locator for the classification of finite subgroups of SO(3); add one if available. I did not check which section.

## Verification record

### 1. Scope

Theorem 3.1, Theorems A–D and Corollary E state exactly what is proved, and they agree with the coordinator's VERIFIED list. Lemma V appears as "Lemma V [open]". It is used only in:

- Remark 8.1, titled "conditional on Lemma V";
- Remark 9.5, titled "conditional local theorems; not proved".

The heuristics are labelled as such: §9.2 says it is "heuristic and not used", and Remark 8.3 ends "(This remark is heuristic.)". The ‡ items are not used in the proofs of Theorems A–D or Corollary E. The overstatements are R1–R3.

### 2. Items that neither earlier check saw

- **Corollary 5.4.** The last display of the proof of (1.2) gives π(t*−m)² ≤ 224 C₂ ε³, hence |t* − m_f(u)| ≤ Cε^{3/2}. The M_K formula follows from Lemma 5.2, (1.2) and |∇f|² = (∂_τ f)² + (∂_u f)² on C_u: M_K = P_K − ½V_f + O(ε³), with P_K = π + Rf + ½R(f²) − ½∫(∂_τ f)² and V_f = ∫(∂_u f)² − (Qf)²/2π. Correct.
- **Lemma 5.8.** All three steps check:
  - Step 1: X is injective (the short-arc argument plus invertibility of dX), and ω = X/|X| is a C² diffeomorphism by the inverse function theorem.
  - Step 2: the bounds for η̄ follow from DΩ(y) = P_y + E with |E| ≤ Cε, the normal component of D²η̄, and ‖η̄‖_{C²} ≤ C.
  - Step 3: (a) follows from |X| = (h² + |∇f|²)^{1/2}; (b) from the splitting (|X| − h)∘η + (f∘η − f), using |η̄(w) − w| ≤ Cε; (c) from Taylor's formula on [v, w] with w − v = ∇f(v) + O(ε²).

  Correct; it needs ‖f‖_{C³} small, as stated.
- **Corollary 5.9.** Polar area plus Lemma 5.8(c) give ρ² = 1 + 2f + f² − |∇f|² + O(ε³). The agreement with Lemma 5.3 at t = 0 is an identity, by Lemma 5.2. Correct, provided ε₁ ≤ c₀ (O5).
- **Remark 6.6(2).** For even L, P_{L−1}(0) = 0, so β_{L,L} = 2πL²P_{2L−2}(0), which is nonzero (negative). The proof of Theorem C goes through unchanged: Lemmas 6.3 and 6.4 hold for all k, l ≥ 1, the H₀ component contributes nothing, and only B(φ_L, φ_L) reaches degree 2L. So V_φ constant forces φ ∈ H₀ ⊕ H₁ for every spherical polynomial. Correct.

  Independent numerical check (`code_audit1/check_remark_parity.py/.txt`): random real polynomials containing all degrees 0..L (mixed parity), for L = 2..8. π_{2L}V_φ = β_{L,L}π_{2L}(φ_L²) holds to relative error ≤ 8·10⁻¹⁵, and the components of degree 2L+1..2L+4 vanish to 2·10⁻¹⁵. The check also gives β_{2,2} = −4π, β₃ = 9π/4, β₅ = 425π/64 and β₇ = 6419π/512.
- **Proposition 9.1, the writer's proof.** The identities div(ℓ div T) = ℓ div div T + ⟨∇ℓ, div T⟩ and div(T(∇ℓ,·)) = ⟨div T, ∇ℓ⟩ + ⟨T, ∇²ℓ⟩ hold, with ∇²ℓ = −ℓg. Both hemisphere computations check, including the normals ∓u, and so does the sum ∫|ℓ|(div div T + tr T) = 2∫_{C_u}T(u,u), with C = ½∫|⟨u,·⟩|.

  For T = ∇φ⊗∇φ, the expressions for div T and div div T are correct. Q follows from the divergence theorem on S_±. T = ψg gives R = C(Δ+2), so C has multiplier −λ_k/((k−1)(k+2)) ≠ 0 on even k ≥ 2, and C1 = π. Hence C is injective on even functions and (9.3) follows. Correct.
- **Proposition 9.4, the writer's proof.** The two O(3)-invariant measures on orthonormal pairs (u, θ) have equal total mass 8π², and the invariant measure on this homogeneous space is unique up to scaling, so they agree. Then:
  - ∫_{C_θ}⟨∇φ(θ), u⟩² ds(u) = π|∇φ(θ)|²;
  - (1/2π)∫(Qφ)² = 2π Σ k²P_{k−1}(0)² ‖φ_k‖².

  The coefficient vanishes at k = 1. Since P_{k−1}(0)² ≤ ¼ for k ≥ 2, it is at least k(k/2 + 1), which is ≥ 15/2 for odd k ≥ 3, with equality at k = 3. Correct.

### 3. All other proofs (all correct)

- **§2 and §3:** Lemmas 2.1, 2.4(a)–(d) (including B(f_o, f_e) ≡ 0) and 2.5; Theorem 3.1 with Remark 3.2 (CK ⊆ ΠK route); Remark 3.3.
- **§4 (Theorem A):** Lemmas 4.1 and 4.2; Theorem A(a); Theorem A(b) (see O10); Theorem A(c):
  - G is finite, has no plane reflection and does not contain −I;
  - the H-construction and the list of index-2 pairs (C_{2n}, C_n), (D_n, C_n), (D_{2n}, D_n), (O, T);
  - only (C_{4m}, C_{2m}) survives, giving S_{4m} generated by −R_{π/2m};
  - the S_{2n} facts after the proof.

  Proposition 4.4: Minkowski existence and uniqueness, Steiner-point equivariance, and the P₃ example.
- **§5:** Lemmas 5.1 (convexity and Hessian bound) and 5.2. Lemma 5.3, all steps: localisation |t*| < 5ε, the duality p_t = min_s g_θ(s), the constant C₁ and the 2/C₁ condition, and the uniform remainder C₂(|t| + ε)³. The proof of (1.2): every condition is covered by ε₀ = min(c₀, c₀²/5, 1/C₂). Theorem 5.5 (second-order system; the even part is solvable because R is a bijection on even C^∞), Lemma 5.6, Corollary 5.7.
- **§6 (Theorem C):** Lemma 6.1 (q has rank 3, so it is prime, and the Nullstellensatz applies); Lemma 6.2; Lemma 6.3 (the Funk–Hecke reduction and β_{k,l}); Lemma 6.4; Lemma 6.5 (Vandermonde and the asymptotics); the proof of Theorem C; Remark 6.6(1) (Clebsch–Gordan multiplicity one and the evaluation at (x₁ + ix₂)^L).
- **§7 (Theorem D):** the compactness argument in the finite-dimensional E_L, and Remark 7.1.
- **§8 (Corollary E):** the normalisation K^♯, Taylor expansion in C³, the even and odd parts, the 3N ≥ 2N + 1 step, and the open–closed argument for real-analytic families. Remarks 8.1–8.3 are correctly hedged.

### 4. Bibliography

| Entry | Status | Checked against |
|---|---|---|
| ANRY23 | ✓ | Crossref (De Gruyter 2023, pp. 445–468). The Problem 1 quote, "five open problems", §7 pp. 21–22 and "We do not know the answer … unit ball" match the local preprint text (`data/pdf/P137.txt`). |
| ABR01 | ✓ (standard) | GTM 137, 2nd ed., 2001; Ch. 5 is "Harmonic Polynomials". Not re-fetched. |
| Bla16 | ✓ (standard) | *Kreis und Kugel*, Veit, Leipzig, 1916. Not re-fetched. |
| BF87 | ✓ | BCS Associates 1987. §68 (Nakajima's proof) is confirmed by How06 ("Bonnesen and Fenchel [1, Section 68]"). NRZ13's own [BF] gives the year 1982, a typo in NRZ13. |
| Gar06 | ✓ | Thm 3.3.6 is Aleksandrov's projection theorem (publisher's chapter abstract). Cor 7.2.7 is Funk's section theorem (Gardner–Ryabogin–Yaskin–Zvavitch, J. Differential Geom. 91 (2012)). |
| Gar26 | ✓ | Title, version and date match the PDF on Gardner's faculty site. Its use in §1.4: R7. |
| GG99 | fix R8 | The §2 content cited is correct: Martini proved IK ⊆ CK ⊆ ΠK, the right-hand inclusion was "noted earlier by Petty" (via Gardner 1st ed., p. 308), and "when n ≥ 3, CK = ΠK if and only if K is an ellipsoid". |
| Gro96 | ✓ | §3.4 contains Theorem 3.4.1 (Funk–Hecke), per citing literature. |
| GB85 | ✓ (standard) | No locator (O12). |
| How06 | ✓ | Published PDF: Adv. Math. 204 (2006) 241–261. |
| Kle69 | ✓ | Crossref: Amer. Math. Monthly 76(5) 539–542. |
| MM96 | ✓ | Crossref and Cambridge Core: Canad. Math. Bull. 39(4) 448–459. Theorem 3 (constant central and constant maximal sections give a ball) and Theorem 4 ({CK ⊂ int ΠK} dense open, d ≥ 3) match §1.2 except for "i.e." (R6). MM96 also confirms "[Pe 52], p. 60, and [Ma 89]". |
| Mar89 | ✓ | Crossref: Arch. Math. 52(4) 402–406. Content as reported by GG99 §2 and MM96. |
| NRZ13 | ✓ | Crossref: Mathematika 59(1) 213–221. arXiv:1112.3976 ✓. The quote is verbatim from the source, and Thm 1 is the d = 4 case. |
| NRZ14 | ✓ | Crossref: JAMS 27(1) 43–68. arXiv:1201.0393 ✓. Bodies of revolution, d ≥ 3. |
| Pet52 | ✓ (secondary) | Matches MM96's [Pe 52] ("On Minkowski geometries, Ph. D. dissertation, Univ. South California, Los Angeles, 1952"); the p. 60 locator is from MM96. Not seen directly. |
| RYZ12 | fix R9 | Question 10 and the quote are verbatim (authors' preprint). |
| Sch14 | ✓ | Thm 1.7.1 and Cor 1.7.3 checked verbatim in the publisher's preview. §7.1 is "The Brunn–Minkowski theorem" (table of contents; Thm 7.1.1's statement not seen). Thm 8.1.1 is Minkowski uniqueness and Thm 8.2.2 Minkowski existence, per several citing papers. |

### 5. Credits and novelty

I compared the paragraph sentence by sentence with the coordinator's verdict and the hostile audit's novelty table. They agree on:

- Theorem 3.1: "known in substance" (Petty–Martini CK ⊆ ΠK plus Nazarov's equal-constant case; also Martini's ellipsoid theorem);
- Theorem A: new as far as we can tell, folklore-level;
- the defect formula, the second-order system, Theorems C and D and Corollary E: new as far as we can tell;
- "Theorem D appears to be the first rigidity result … near the ball" (in the hostile audit's table);
- the Blaschke analogy for Lemma 5.6, and Proposition 9.1 "new as far as we can tell in this application".

There are two mismatches. Proposition 4.4 must read "known in substance" (R5), and the description of Gar26 is not supported (R7).

### 6. Scripts

`code_audit1/rerun_all.sh` copies `code/` into a scratch directory under `/tmp` and reruns the scripts single-threaded. Results are in `code_audit1/rerun_diff.txt`:

| Script | Time | Output vs stored `.txt` |
|---|---|---|
| check_R2_groups.py | 0 s | identical |
| check_R3_defect.py | 79 s | identical |
| check_R4_topdegree.py | 1 s | identical |
| defect_check.py | 2 s | identical |
| indep_defect.py | 2 s | identical |
| indep_topdegree.py | 58 s | identical |
| misc_checks.py | 0 s | identical |
| multipliers.py | 9 s | identical |
| topdegree_check.py | 7 s | identical |
| vformula_check.py | 4 s | identical |
| lemmaV_search.py, s = 2, L = 3..13, 6 starts | — | RESULT lines identical (`code_audit1/lemmaV_s2_rerun.txt`) |

Every cell of Table 1 (J₀, J₁, J₂ and the degree-3 shares) matches `lemmaV_results_s0/s1/s1_large/s2.txt`. The "Reading" claims also hold: the oscillation at the J₀ minimizers is 1.14–1.64 times the mean, and the last two J₁ steps are −4.9% and −2.8%.

All §10 descriptions match the stored outputs:

- 0.6157 vs 0.6171;
- −0.6875, −0.6920, −0.6942, −0.6952;
- 14.5 / 13.4 / 12.9 / 12.6 / 12.5, about 1.0, and O(ε⁴);
- k ≤ 40, and L ≤ 61;
- relative errors < 10⁻¹²;
- the five (k, l) pairs, 1.4·10⁻¹⁵, and κ₃ ≈ 2.83;
- the Q multipliers, as the "mean formula err" line of check_R4;
- 5.6·10⁻¹³ ≤ 6·10⁻¹³, and 2.35·10⁻¹⁴;
- S_{2n} for n ≤ 8;
- C_n for n ≤ 24 and D_n for n ≤ 12.

### 7. Formalities

- **Author.** The author line reads exactly "Curated by Paata Ivanisvili", wrapped in `\NoCaseChange`, so it prints in that case on the title page and in the running heads. pdfauthor is identical; pdfcreator and pdfproducer are empty.
- **Acknowledgment.** It reads exactly "This work was done with Grok Bot and Cursor agents."
- **No identifying details.** There are no other company names, e-mails, URLs or `\thanks` in `main.tex`, and nothing of the kind in `code/`.
- **Clean build.** A scratch copy in `/tmp/audit1-build` (three pdflatex passes) gives 15 pages and no LaTeX or package warnings; the only log entry is one underfull hbox (badness 1014, §10 item at lines 684–685). All fonts are embedded, and the `pdftotext` output is identical to the stored `main.pdf`.

### Files written

- `AUDIT_paper_1.md` (this report).
- `code_audit1/rerun_all.sh`, `code_audit1/rerun_diff.txt`, `code_audit1/lemmaV_s2_rerun.txt`: script reruns.
- `code_audit1/check_remark_parity.py`, `code_audit1/check_remark_parity.txt`: numerical check of Remark 6.6(2).
- `code_audit1/apply_fixes_check.py`, `code_audit1/apply_fixes_check.txt`: uniqueness check and patched rebuild for every fix.

## Confirmation round (revision 1)

Audited object: source commit a95f2afc; `main.tex` md5 `bbd9a1f00c70bd89150ef835094033e5`; `main.pdf` md5 `dbae3d5f0596f95ae12370e8c10933c2` (16 pages, in the working tree). As before, I made no git writes, did not edit `main.tex`, and did not read the other auditor's report. I checked the other auditor's changes from the diff and against the sources.

### Verdict: PASS

### 1. My required fixes are resolved, verbatim

I took the version-1 `main.tex` with R1–R9 applied by `code_audit1/apply_fixes_check.py`, and compared it with the a95f2afc `main.tex` (after squeezing repeated spaces). The only differences are the three changes from the other auditor discussed in item 2. So R1(a), R1(b) and R2–R9 are in place character for character, including the printed label [RYZ13] with the key `RYZ12` unchanged.

### 2. The other auditor's changes introduce no error

**(a) §1.2, the NRZ13 Theorem 2 sentence.** I checked it against NRZ13 (arXiv:1112.3976, which has a single version, linked to DOI 10.1112/S0025579312001027):

- Theorem 2 reads: "If d ≥ 4 is even, there exist two essentially different convex bodies of revolution K₁, K₂ ⊂ ℝ^d such that A_{K₁} ≡ A_{K₂}, M_{K₁} ≡ M_{K₂}, and P_{K₁} ≡ P_{K₂}." Here A_K is the central section function, M_K the maximal section function and P_K the projection function.
- The next sentence reads: "Theorem 2 answers the analogue of the question of Bonnesen in even dimensions."
- The introduction reads: "In 1929 T. Bonnesen asked whether every convex body K ⊂ ℝ³ is uniquely defined by P_K and M_K", and "in any dimension d ≥ 3, it is not even known whether the conditions M_K ≡ c₁, P_K ≡ c₂ are incompatible for c₁ < c₂".
- Theorem 1 is the non-ball body of revolution in ℝ⁴ with constant M_K, so both citations in the paragraph, [NRZ13, Thm. 1] and [NRZ13, Thm. 2], point to the right theorems.

The new sentence states all of this accurately. It is also consistent with R7: Gardner's update describes the same examples as "non-congruent coaxial bodies of revolution K and L with ΠK = ΠL, CK = CL, and IK = IL".

**(b) κ₃ in Remark 7.1 and §10.** `code/indep_topdegree.py` computes κ₃ by Nelder–Mead from 40 starts, with the oscillation sampled at the 561 nodes of `quad(30)`; its stored output is 2.8329. So "sampled at 561 directions" is accurate. Sampling can only lower an oscillation, so "biased low" is the right direction.

My independent check (`code_audit1/check_kappa3.py`, output in `check_kappa3.txt`) uses its own basis of H₃. It passes two sanity checks: Qg = −3πg to 10⁻¹⁴, and the mean of V_g equals 1.875 for ‖g‖ = 1. It gives:

| Computation | κ₃ |
|---|---|
| Minimum over a 2000-direction grid, 60 starts | 2.8966 |
| Minimum over a 40,000-direction grid (local search, so a lower estimate) | 2.9159 |
| Exact oscillation at that minimizer, extrema refined (a true upper bound) | 2.9167 |

So κ₃ ≈ 2.916, and both "κ₃ ≈ 2.9" (Remark 7.1) and "a finer computation gives κ₃ ≈ 2.92" (§10) are correct.

### 3. Nothing else changed

`git diff e7800f14 a95f2afc -- paper/bonnesen-sections/main.tex` changes exactly 11 lines: 58, 91, 93, 147, 153, 156, 545, 644, 684, 708 and 728. Each change is one of R1–R9 or one of the three changes in item 2; the mechanical comparison in item 1 confirms this. Nothing else in the text changed.

### 4. Build

I rebuilt a scratch copy in `/tmp/bonnesen-audit1-r1-build` with three pdflatex passes:

- exit 0, 0 errors, and no LaTeX or package warnings;
- one underfull hbox (badness 1014, the §10 item at lines 684–685), as in version 1;
- 16 pages, all fonts embedded;
- pdfauthor "Curated by Paata Ivanisvili", with empty creator and producer;
- `pdftotext` output identical to the working-tree `main.pdf`.

The author line and the acknowledgment are unchanged, and a grep for company names, e-mails and URLs again finds only the acknowledgment.

### Optional notes (no action required)

- The version-1 optional suggestions O1–O12 still apply; none was required.
- The abstract attributes the constant-function question to Bonnesen in ℝ^d, d ≥ 3, as RYZ12 does. §1.2 now also calls the uniqueness question "Bonnesen's", as NRZ13 does (1929, in ℝ³). Both attributions occur in the literature; O11 would align the abstract with NRZ13.
- §10 cites "a finer computation" of κ₃ that is not in `code/`. Optionally add such a script to `code/` (for example `code_audit1/check_kappa3.py`), or say where it is.

### Files written in this round

- `code_audit1/check_kappa3.py`, `code_audit1/check_kappa3.txt`.
