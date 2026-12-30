Curated by Paata Ivanisvili

# N091: paper audit 2 of `paper/nodal-four-arms-projective`, version 2.0

**Verdict: ACCEPT WITH FIXES.** Fatal issues: 0. Major issues: 0. Minor: 6. Cosmetic: 5. All proofs were derived again; no gap was found in a proof of a stated theorem. Read: `main.tex` md5 ff48eb6845d20b4af2fb1a712634a01a (branch commit 058e847b3). Started 30 December 2026, 01:36 PT. Finished 30 December 2026, 02:02 PT. The report of the other auditor was not opened.

## 1. Table of statements

| statement | verdict |
|---|---|
| Theorem 1.1(a), lower and upper bound on the sphere | VALID (one hypothesis to be written in 8.2, issue 2) |
| Theorem 1.1(b), plane | VALID |
| Corollary 1.2 | VALID (issue 9, cosmetic) |
| Theorem 1.3, even n | VALID |
| Theorem 1.4 | VALID |
| Theorem 1.5(a), (b) | VALID (issue 8, cosmetic) |
| (Q1) to (Q8), Lemma 1.6 | VALID as used |
| Lemmas 2.1 to 2.5 | VALID |
| Lemmas 3.1, 3.2, count in 3.4 | VALID |
| Lemma 4.1 | VALID (range of a quoted formula, issue 3) |
| Proposition 5.1, (T), (K), (D), counts (i) to (iv), Lemma 5.2 | VALID |
| Proposition 7.1, Lemmas 7.2 to 7.9 | VALID |
| Remarks 3.3, 7.10, 8.1; Section 9 | correct (issue 10, cosmetic) |
| Sentence on upper bounds for π₄⁽ⁿ⁾ in Section 1.2 | FALSE as printed, not used (issue 1) |

## 2. Necessary changes (number, class, place, old text, new text)

None of these changes concerns a proof of a main statement in an essential way. Lines are lines of `main.tex`.

**1 (minor). Section 1.2, line 119: a false sentence.** The upper bound for π₄⁽ⁿ⁾ is quoted without a range of r. For fixed even n it cannot hold for all r, because Theorem 1.3 gives π₄⁽ⁿ⁾(r) ≥ 2/((n−1)(n+2)) for every r. In [NFA], Theorem 1.1, the range is 1 ≤ r ≤ κ₀n. The sentence is not used.
Old: `Such bounds, $\pi_4^F(r)\le Cr^{-a}$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ with some $a>0$, are proved in \cite{NFA};`
New: `Such bounds, $\pi_4^F(r)\le Cr^{-a}$ for $r\ge1$ and $\pi_4^{(n)}(r)\le Cr^{-a}$ for $1\le r\le cn$, with some $a,c>0$, are proved in \cite[Theorem~1.1]{NFA};`

**2 (minor). Section 8.2, Step 3, line 813: a hypothesis is missing.** The passage from a point z to the net of mesh n^{−1/2}/log n needs a bound for ∇²F.
Old: `Let $\Omega$ be the event that $\nm{f-F}_{C^4(D_{4r})}\le n^{-1.9}$ and that no $z\in D_{4r}$ satisfies`
New: `Let $\Omega$ be the event that $\nm{f-F}_{C^4(D_{4r})}\le n^{-1.9}$, that $\nm F_{C^2(D_{4r})}\le\log n$, and that no $z\in D_{4r}$ satisfies`
Old: `as $(F(z),\nabla F(z))$ has a bounded density, $\P(\Omega^c)`
New: `as $(F(z),\nabla F(z))$ has a bounded density, and as by (Q7) the norm of $F$ exceeds $\log n$ with probability at most $Cr^2e^{-c\log^2n}$, we have $\P(\Omega^c)`

**3 (minor). Proof of Lemma 4.1, line 338: range of a quoted formula.** DLMF (14.12.7) is stated for 1 < x < ∞; here x = cos(r/N).
Old: `give, up to the convention for the sign,`
New: `give, up to the convention for the sign (the first formula is stated there for arguments larger than $1$; both sides are polynomials in $x$ and $(x^2-1)^{1/2}$, so it holds for $x=\cos\frac rN$, too),`

**4 (minor). Section 1.1, line 63: the question is not quoted.** The paraphrase is right, but the reader should see the wording, all the more since the paper treats "at least n^{−α}" and long windows and not "comparable to n^{−α}".
Old: `In \cite[Question~6.2]{NS10} they asked for the mean number of components that are much larger, for instance of those whose diameter is comparable to $n^{-\alpha}$, $0<\alpha<1$.`
New: `In \cite[Question~6.2]{NS10} they asked: ``Estimate the mean number of large components of the nodal set whose diameter is much bigger than $1/n$. For instance, of those whose diameter is comparable to $n^{-\alpha}$ with $0<\alpha<1$.''`

**5 (minor). Section 1.1, line 81.** Old: `there is at least one component of diameter $R/n$ with probability` New: `there is at least one component of diameter at least $R/n$ with probability`

**6 (minor). Section 1.3, line 122: hypothesis and reference are missing.** Positive correlation alone is not enough for the known crossing estimates; the sheet says it correctly.
Old: `For positively correlated planar fields crossing estimates of the type of Russo, Seymour and Welsh are available;`
New: `For positively correlated planar fields with the symmetries of the square crossing estimates of the type of Russo, Seymour and Welsh are available \cite{KST23};`
New reference: `\bibitem{KST23} L.~K\"ohler-Schindler and V.~Tassion, \emph{Crossing probabilities for planar percolation}, Duke Math. J. \textbf{172} (2023), no.~4, 809--838; arXiv:2011.04618.`

**7 (cosmetic). Abstract.** Old: `For even $n$ this has probability` New: `For even $n\ge4$ this has probability`

**8 (cosmetic). Proof of Theorem 1.5(a), line 531.** Old: `Let $p=\pi_4^{(n)}(4R)$.` New: `Let $p=\pi_4^{(n)}(4R)$. In (a) we may assume that $p>0$.`

**9 (cosmetic). Section 8.4, line 825.** For cn < R^{C_*} ≤ n the upper bound is used outside the range of Theorem 1.1. Old: `By Theorem~\ref{thm:main}(a) the mean number` New: `By Theorem~\ref{thm:main}(a), whose upper bound holds for $1\le R\le n$ with another constant because $N_R$ decreases in $R$, the mean number`

**10 (cosmetic). Section 9, (1), line 833.** Old: `there are at least one or two components of this size with probability close to $1$ \cite{LNC}.` New: `with probability close to $1$ there is at least one component of this size, and for even $n$ at least two, since then no component is invariant under $x\mapsto-x$ \cite{LNC,EJN07}.`

**11 (cosmetic). Line 264.** The heading gives four hyperref warnings (STATUS.md says there are none). New: `\subsection{A path from \texorpdfstring{$f$}{f} to \texorpdfstring{$-f$}{-f}}\label{ss:path}`

## 3. The points that decide: own derivations

### 3.1 Section 7 (all steps derived again; no gap found)

- **Theorem 1.5 from Proposition 7.1.** (a) sp ≥ c₅R^{−5/2}p^{11}; for n < 100s^{−2/5}: n²R^{−5/2}p^{11} ≤ 10⁴c₅^{−1}s^{1/5}. (b) s^{−2/5} = n^{11/15} > 100n^{2/3}, n²s = n^{1/6}, n²s^{1.1} = n^{−1/60}. Correct. For p = 0 the choice s = 0 is not allowed, but (a) is trivial then (cosmetic).
- **Lemma 7.2.** A component of diameter δ < d/2 has one side in a disc of radius δ, whose diameter is < d; so all m domains are on the same side of every removed edge. Correct.
- **Lemma 7.3.** F = 1+q+V, different components of X∖G give different faces; 4V/9. (b): if w′ ≠ ±w, every choice of the antipodal pairs of w and w′ gives the same pair; so all such faces have a sector at one point. Correct, n even and odd.
- **Lemma 7.4.** Both cases (return along a neighbouring or along the opposite branch) checked. Correct.
- **Lemma 7.5.** Exponents: (n2) −1.4+2.38+0.14 = 1.12; (n3) t^{1.96}(t^{−0.3}+s^{−0.8}), that is s^{1.66}+s^{1.16}; critical points: s·t^{0.28}, s·t^{0.68}, s^{1.18}. The variables ℓ_i of Lemma 2.3 are at most C(t+rt^{0.69})r^{−3} ≤ Ct^{0.49}. Correct.
- **Lemma 7.6.** 𝒩∩B(y,r_*) ⊂ B(y,t^{0.6}) gives |∇g_i| ≥ ½t^{0.7} where |g_i| ≤ t/2; way ≤ ½t^{0.3}; g₁ ≥ t/4−t/5 on ψ(ζ); the end points stay in different sectors, since the sectors turn by O(t^{0.01}) only. The form with ρ ≥ r (also for radii > r_*) follows. It is applied to f−f(y)χ_y and not to g; this matters, because the pins of other contacts have gradients of order s·t^{−0.1} > t/10. Correct.
- **Lemma 7.7 and (7.9).** Circle lemma, 1+ν_Q faces per bad disc, s^{1.12}log(1/s) ≤ s^{1.1}. P_n(cosh ξ) with sinh(ξ/2) = sin(r/N)sinh η, nξ ≤ 2r·sinh 2 < 44. Correct.
- **Lemma 7.8.** Step 2: outside U a point of 𝒩 would give a critical point with |f| ≤ C₆s^{1.2}+t^{1.2} < s^{1.12} at distance < 2 of w. Step 3: no critical zeros except ±Y within distance 1 of w, so no component is born or lost. Step 4: w′ is connected, because {f′>0} in each sector is connected and contains its outer boundary arc. Step 6: ρ_f(y) ≥ ρ₀−t^{0.2} and (A2) give a contact at distance < ½t^{0.09}. So Y(f′,w′) = Y. Correct.
- **Lemma 7.9.** 4·(2s)^j·2D(v*) against (s/2)^j2^{−j}D(v*): quotient 8·8^j. The inequality is pointwise in f⁰. Correct.

### 3.2 Theorem 1.1(b), the plane, and Section 8

- **8.3, upper bound.** At least R/r−1 = 3 r-arcs per component; C(T/r)²r^{1−c_Q} = CT²R^{−1−c_Q}. Correct.
- **8.3, lower bound.** E N_R−E N_{R′} ≥ c₁n²R^{−K}−C·C_8^{−1}n²R^{−K}, because R′^{1+c} ≥ C_8R^K; a component of diameter ≤ R′ that meets B(z,R′) lies in the closed disc of radius 2R′; division by C(n/R′)² discs gives cR′²R^{−K}. The passage n → ∞ is right: all f_n and F are functions of the same a_k, b_k; the probabilities in Lemma 4.1 are summable; 0 is a regular value of F, so components of {f=0} in a compact disc follow different closed components of {F=0}; the number of components in a disc is at most the number of critical points (the domain next to the curve from inside contains one, and different curves have different such domains), so Lemma 2.5 gives uniform integrability and the reverse Fatou lemma applies. For T ≥ 4R′ at least c(T/R′)² disjoint discs, also for T = 4R′ (one disc, 2R′+2 ≤ 4R′). Replacing R−1 by R costs 2^{−K}. T₀(R) = 4C_8(R+1)^K. Correct.
- **8.1.** n²R^{−C_7} ≥ n for R ≤ n^{β₀}, 4R ≤ n^{c₂}; in the range R ≥ n^{β₀}, ½ ≥ ½n²R^{−2/β₀}. Correct, with [LNC, Theorem 4(a)] as input (see Section 4).
- **8.2, Steps 1 and 2.** R ≤ kr+r; Crofton with the factor Cr; at most 4r+1 pieces of length 1. Correct.
- **8.2, Step 3.** The isotopy moves points by ≤ 2n^{−1.4}; every image arc contains an (r−1)-arc with the same start; r−1 ≥ 1. The estimate of P(Ω^c) needs ‖F‖_{C²(D_{4r})} ≤ log n, which is not said (issue list). Otherwise correct.
- **Corollary 1.2.** (a) For cn < R^{C_*} ≤ n the upper bound of Theorem 1.1 is used outside its range; it follows by monotonicity (cosmetic). (b) 2−(1−α)(1+c) = 1+α−c(1−α). Correct.
- **Remark 8.1.** 5/2+55/4 = 65/4; (1/6)(4/5) = 2/15. Correct.

### 3.3 The other sections

**Section 3 (even n).**
- (3.1): discs are nested or disjoint, the complement of the maximal ones is connected and carries one sign. Correct.
- Lemma 3.1: det G′ = ∂_tf_t·det∇²f_t at zeros; six conditions, five parameters. (3.3): k = n gives w = 0, α = −vn cot τ; k = n−1 ≥ 2 gives −v = 0. This is why n ≥ 3 is needed. Correct.
- Lemma 3.2: ζ avoids −x, since h(−x) = 0, so V can be chosen small; the passage over the bridge and the detour along ζ have lifts with the same end points in the simply connected X. Correct.
- 3.4: E|∇²f|² = ν²−N^{−2}ν (Bochner), E(α²+β²) = ¼ν(ν−2N^{−2}), (2π)^{−3/2}(2/π)^{1/2} = 1/(2π²), M = N²ν−2 = (n−1)(n+2). Correct.

**Section 4.**
- Expansion of n·log(…) with n = N−½; ∂_α²e^{iz} = (−iz−(r²−z²))e^{iz}; log m_k² = k²/N+O(k⁴N^{−3}). The terms k²/(2N) cancel. Correct.
- Large k: |z| ≤ (2R+3)cosh 2 (the text has the weaker 5.4(2R+3)); 2^ke^{−2k+11R+18} ≤ Ce^{−0.94k} for k > 30R; m_k² ≤ 4^k by the monotone factors. Correct.
- (i) needs R² above the mean ≈ 48R of the first sum; true for n ≥ n₀(c₁). (ii), (iii): J₃/J₂ = (r/6)(1+r²/48+…). Correct.
- Use in 8.2: with c₁ = 1/100, D_{4r} ⊂ D_{2R} and n^{−1.93} ≤ n^{−1.9}; the sum then starts at k = 0. Correct.

**Section 2.**
- Lemma 1.6: volume c·ε·ε^{2(k−1)} against ε^{2k}. Lemma 2.1: N sin(d/N) ≥ (2/π)d*. Correct.
- Lemma 2.2: |e^{i⟨p,ϑ⟩}| = exp(ℓ(s) sinh t) with ℓ as printed; a trigonometric polynomial of degree ≤ 2 is ≥ ce^{−2t} for large t. Correct.
- Lemma 2.3: ℓ₆ = −½∫t(1−t)∂₁³f, at s = 0 equal to −(1/12)∂₁₁₁F; determinant s^{−1−1−3}. Correct. Lemma 2.4: G₀ = ¼, factor s^{10}; third point at distance > 2D₀−D₀/4. Correct. Lemma 2.5: density s^{−2} against two determinants of order s. Correct.

**Section 5.**
- (T), (K): determinant η·det∇²G_s; quadratic parts at o are positive multiples of one form. Correct.
- (i) density r^{−5} from r⁸·r², product r²·φr²·r²·r^{−5} = φr, integral φδ₁³. (ii) trace ≤ 3φ, φ·λ²·λ². (iii) R⁶w^{−2} points and w³, R³w^{−1} points and w². (iv) a₂, b₂ = O(φδ₁^{−3}r), a₃ = O(φδ₁^{−3}); φδ₁^{−3}δ₂⁴ ≤ φδ₂³. S(z) = |z|⁶/1152 at 0. Correct.
- 5.4: the inequalities for e₁, …, e₄ are linear and can be satisfied in this order; C(e₁) does not depend on e₂, e₃, e₄. Correct.
- Lemma 5.2: Case 1 with the radii R and R−1; Case 2: |∇²g−H| ≤ λ/4, zero of the gradient within ρ₁/3 of q₁; σv(s,3) ≥ |v(1,0)|+φ/2; an event outside B₁ is nearly critical or belongs to (iv). Correct.
- 5.6: ℓ ≤ n^{−1}, the weight of μ contains only a₂, b₂. Correct.

**Section 6.** 2/(n²+n−2) ≥ 2n^{−2}(1+1/n)^{−1}; C₂ = (2+Cc₁)/c₁; three bad numbers ≤ n^{−1}/4 each; c₂C₂ ≤ 1/3. Correct.

## 4. Quotations, credits, literature

- **Source, Question 6.2** (arXiv:1003.4237, opened): "Estimate the mean number of large components of the nodal set whose diameter is much bigger than 1/n. For instance, of those whose diameter is comparable to n^{−α} with 0 < α < 1." The paper gives a correct paraphrase, not the wording (issue list). Its number is 6.2. "The total length of its nodal set does not exceed Const n" is there, too.
- **[LNC], Theorem 4(a)** (companion paper, opened): the disc B(y,λr) meets a component of diameter ≥ r with probability ≥ 1−C(1/λ+e^{−nr/C}), 1 ≤ λ ≤ 1/(Cr). With r = R/n ≤ c and λ = 1/(Cr) this is ≥ ½ for R ≥ n^{β₀}, n ≥ n₀. The use is correct. Proposition 5 there is the bound that is exponentially small in R.
- **[NDB], Theorem 8** (opened): E M_R² ≤ CR^{2−2c}, for spectral measures in an annulus, a = b = 1 allowed. (Q8) follows. The definition of overlapping arcs is worded differently, but on a one-dimensional manifold the two definitions agree.
- **Nazarov–Sodin 2020** (arXiv:2006.07730, opened): graph of degree 4, |F| ≥ |V|+2, faces with few vertices, antipodal vertices ("at most 8 faces"). The credit in Section 1.3 and Remark 7.10 is accurate.
- **EJN07** (arXiv:math/0611627, opened): one odd component for odd n, none for even n, in Section 1. Correct.
- **DLMF** (14.12.7), (10.9.2) opened: (14.12.7) is stated for x > 1 only (issue list).
- Crossref: BMM20, BMM22, BMR20, BM88, BS07, EJN07, Fre97, NS09, NS20, SW01 agree in title, volume, number, year and pages. The repository of [Che26] exists; its proof was not read.
- Not opened: AT07, AW09, Sze75, the text of BM88, Fre97 and SW01; the statements quoted from them are the usual ones.

## 5. Comparison with the sheet N091

- (7) = Theorems 1.3, 1.4. (10) = Theorem 1.1(a). On the sheet lengths are in units 1/n, in the paper in units 1/(n+½); this changes only constants.
- (9), first part: c n²(π₄(4R)/R)^C−C follows from Theorem 1.5(a) with C = 11, since R^{−5/2} ≥ R^{−11}. Second part: from Theorem 1.5(b); if n^{1/6}π₄ is bounded, then n^{0.01}π₄ → 0 and the bound is trivial.
- (8), sphere: Corollary 1.2(a) with R = n^β. The part of (8) on the plane wave is not stated in the paper; it follows from Theorem 1.1(b) in the same way. The sheet says "(8) as a consequence of (10)", which is right in this sense.
- First page, summary and "What remains open" agree with the paper. The sheet quotes Question 6.2 verbatim, and it names the symmetries of the square for the crossing estimates (compare issues 4 and 6). I found no wrong sentence in the parts on (7) to (10). The parts on (1) to (6) were not checked.

## 6. Optional improvements

1. Add the plane-wave form of Corollary 1.2(a): at least cR^{−C_*} components per unit area with a diameter between R and R^{C_*}.
2. Lemma 4.1, large k: the constant 5.4 can be replaced by cosh 2 < 3.8; any of them works.
3. Section 7.4: say in one sentence why Lemma 7.6 is applied to f−f(y)χ_y and not to g (the pins of other contacts have gradients of order st^{−0.1}).
4. Lemma 7.8, Step 3: say that no new zero component can appear within distance 1 of w, because there are no critical zeros except ±Y.
5. Section 8.3: say that every component in a disc has a critical point next to it on the inside, and that different components have different such domains.

## 7. What I did not check

- The proofs of the quoted results: [NDB, Theorem 8], [LNC, Theorem 4(a)], [NFA], [Che26]; only the statements of the first three were compared.
- The books AT07, AW09, Sze75 and the texts of BM88, Fre97, SW01.
- Novelty: no literature search of my own.
- Numerical tests: only the mean number of zero saddles on the path, counted as critical points of f′/f by Newton's method: n = 4: 17.7 ± 0.65 (40 samples, formula 18); n = 6: 38.9 ± 1.0 (40 samples, formula 40; in some samples the count was odd, so a few points were missed). No numerical test of Sections 4, 5, 7 and 8.
- The target folder (constructor text, audits, blind reconstructions) was not read.

Build: three runs in a clean folder, 20 pages, no undefined references, no overfull boxes, four hyperref warnings (issue 11). First page, pdfauthor and acknowledgments are as required; no other names of companies or products, no e-mail addresses.
