# Paper audit 1 — version 2 of `paper/dilation-transport/` (N105)

Paper Auditor 1, independent. I did not open any other auditor's report or scratch directory (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `AUDIT_paper_2_v2.md`, `code_audit1/`, `code_audit2_v2/`). I made no git writes and did not edit `main.tex`.

Audited files: `main.tex` (md5 `2afd78f156a6338c4bcdf017c850c1ee`) and `main.pdf` (md5 `09753a612bef7b34b4221a966e6ba77f`), both re-verified at the end of the audit. The comparison text is v1 = `git show 703053c9:paper/dilation-transport/main.tex`.

## Verdict: PASS WITH FIXES

I found no mathematical error. Everything listed below checks:

- Theorem R (Theorem 1.4) and Corollary R′ (Corollary 1.5), including Lemma 8.2 with accumulating gaps, the three cases and the share identities.
- The equality statement (Proposition 8.6) and the hierarchy (Proposition 8.7), and Remark 8.8.
- The variable-time setting and Proposition 8.9, including the interval certificate, which I reran.
- Proposition K2 (Proposition 8.10) and Remark 8.11, including the criterion in (c).
- The product case of §8.6 and the hypotheses of Remark 8.12.

The required fixes concern wording and attribution:

1. Remark 8.12 misdescribes Tsuji's guiding function.
2. The new "only information about A" sentences drop the null-set step of Lemma 3.1(c), which Remark 6.1 itself lists.
3. The variable-time obstruction is stated without "κ = 0" and without the admissible class of times.
4. The insufficiency of (H_T) is stated without "κ = 0" in two places.
5. The abstract omits the reflected half-line measures.
6. §1.7 omits Remark 8.8 from its list of numerical illustrations.

Formalities, the clean rebuild and all script reruns pass.

---

## Required fixes

Every "old" string below occurs exactly once in `main.tex` (checked by substring count).

### R1. Remark 8.12 (`rem:needlesK`), second paragraph: Tsuji's guiding function is not the core's

**Why.** In Tsuji (arXiv:2104.04705v1, proof of Theorem 1.2 in §3.2, line "We define a function f on M by f := 1_A − θ₀ … (iii) means that μ_I(A) = θ₀"), the guiding function fixes on every needle the proportion of the set A that is dilated. §4 reduces Theorem 4.1 to dimension one "similarly to the proof of Theorem 1.2 via Theorem 2.1", with the same reduction.

In the paper's (Bobkov–Nazarov) notation, Tsuji's set A is K∖A and his A_ε is K∖A_δ. Tsuji fixes the proportion of K∖A (equivalently of A), not of the core.

What Klartag's p. 65 does cannot be checked: the memoir is paywalled and the arXiv version contains no dilation statement. The text should therefore not ascribe a specific guiding function to it. Tsuji's Remark 4.2 (arXiv numbering: Theorem 4.1, then Remark 4.2) says that for K = 0 his arguments, together with one of his remarks in §3 and the decreasing rearrangement of [NSV], [BN], recover Klartag's theorem. The replacement says exactly that.

Old:
```latex
Needles with a guiding function that fixes the proportion of the core on every needle, followed by a sharp one-dimensional inequality on each needle, are the route of the sharp dilation inequality on geodesically convex weighted manifolds of class $\mathrm{CD}(0,N)$ that Tsuji \cite[\S1]{Tsu} attributes to Klartag \cite[p.~65 of the published version; the statement is not in the arXiv version]{Kla}, which recovers \eqref{eq:main} in $\R^n$ for $\kappa\le\frac1n$, and of Tsuji's generalization \cite{Tsu}, whose one-dimensional step uses the decreasing rearrangement of \cite{NSV,BN} \cite[Remark~4.2]{Tsu}.
```
New:
```latex
Needles with a guiding function that fixes the proportion of a set on every needle, followed by a sharp one-dimensional inequality on each needle, are the route of Tsuji's dilation inequalities on weighted Riemannian manifolds \cite{Tsu}; there the guiding function is $\mathbf 1_E-\mu(E)$ for the set $E$ that is dilated, which is $K\setminus A$ in our notation, and not the core \cite[\S3.2 and \S4]{Tsu}. By \cite[Remark~4.2]{Tsu}, this route, with the decreasing rearrangement of \cite{NSV,BN} in the one-dimensional step, recovers the sharp dilation inequality on geodesically convex weighted manifolds of class $\mathrm{CD}(0,N)$ that Tsuji \cite[\S1]{Tsu} attributes to Klartag \cite[p.~65 of the published version; the statement is not in the arXiv version]{Kla}, which contains \eqref{eq:main} in $\R^n$ for $\kappa\le\frac1n$. Here the guiding function fixes the proportion of the core instead.
```

### R2. "Only information about A": include the null-set step of Lemma 3.1(c) (three places)

**Why.** Corollary R′ uses μ(A) = μ(A ∪ Ã) and μ(Ã) = μ(A_δ), which is Lemma 3.1(c). Its proof uses the δ-property of points of the core on the symmetric intervals [x−r, x+r] and Lebesgue's density theorem. The source set of the plan is the core itself.

Remark 6.1 (`rem:ingredients`, last sentence) lists exactly this for Theorem T1, and v1's final text did the same. As written, the three new sentences below contradict Remark 6.1.

(a) Abstract. Old:
```latex
The plan supplies all the information about $A$ that is used, the decomposition
```
New:
```latex
Apart from the core itself and the fact that it lies in $A$ up to a null set, the plan supplies all the information about $A$ that is used, the decomposition
```

(b) §1.6, paragraph after Corollary R′. Old:
```latex
the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.
```
New:
```latex
apart from $\Ac$ itself and the fact that $\Ac\setminus A$ is a null set (Lemma~\ref{lem:core}(c)), the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.
```

(c) Proof of Corollary R′. Old:
```latex
By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.
```
New:
```latex
By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, apart from $\Ac$ itself and Lemma~\ref{lem:core}(c), the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.
```

### R3. Variable-time obstruction: state κ = 0 and the admissible class (three places)

**Why.** Proposition 8.9 concerns κ = 0, one configuration, and times satisfying (V1)–(V3), which have locally bounded variation. The paper itself adds: "We have not treated time functions that are only measurable, nor other Jacobian estimates." Without these qualifiers, the abstract and §1.6 read as an impossibility result for every κ and every time function.

(a) Abstract. Old:
```latex
Nor can the estimate be carried by the Jacobian of the interpolations of the plan, even with times that depend on the point and are chosen with knowledge of $A$; an interval-certified example with one gap shows this.
```
New:
```latex
Nor can the estimate be carried by Bobkov's Jacobian estimate along the interpolations of the plan, even with times of locally bounded variation that depend on the point and are chosen with knowledge of $A$: for $\kappa=0$ an interval-certified example with one gap shows this.
```

(b) §1.6, paragraph "Section 8 also contains…". Old:
```latex
The Jacobian estimate along the plan does not give the sharp form, even with a time that depends on the point and is chosen with knowledge of $A$, already for one gap (Proposition~\ref{prop:VT}; its proof is computer-assisted, with interval arithmetic).
```
New:
```latex
For $\kappa=0$, the Jacobian estimate along the plan does not give the sharp form, even with a time that depends on the point and is chosen with knowledge of $A$ (among the admissible times of \S\ref{sec:single-VT}, which have locally bounded variation), already for one gap (Proposition~\ref{prop:VT}; its proof is computer-assisted, with interval arithmetic).
```

(c) Remark 8.5(c) (`rem:RvsT1`). Old:
```latex
which cannot give the sharp form even with variable times (Proposition~\ref{prop:VT}).
```
New:
```latex
which, for $\kappa=0$, cannot give the sharp form even with admissible variable times (Proposition~\ref{prop:VT}).
```

### R4. Insufficiency of (H_T): state κ = 0 (three strings, two places)

**Why.** Theorem P7 and Proposition 8.7(b) are proved for κ = 0. Problem 10.3 (`prob:other-kappa`) and the end of §1.3 say that other κ are open. The unqualified sentences contradict Problem 10.3.

(a) §1.6. Old:
```latex
\eqref{eq:HT} does not suffice (Theorem~\ref{thm:P7}), \eqref{eq:I2} does,
```
New:
```latex
\eqref{eq:HT} does not suffice for $\kappa=0$ (Theorem~\ref{thm:P7}), \eqref{eq:I2} does for every $\kappa$,
```

(b) §1.6. Old:
```latex
So, of these two readings of ``the $\delta$-property along the transport segments'', the reading on initial pieces gives the sharp form and the reading on whole segments does not.
```
New:
```latex
So, of these two readings of ``the $\delta$-property along the transport segments'', the reading on initial pieces gives the sharp form, and for $\kappa=0$ the reading on whole segments does not.
```

(c) After Proposition 8.7. Old:
```latex
So the $\delta$-property along the transport segments gives the sharp form when it is read on initial pieces of the segments, and not when it is read on whole segments only;
```
New:
```latex
So the $\delta$-property along the transport segments gives the sharp form when it is read on initial pieces of the segments, and, for $\kappa=0$, not when it is read on whole segments only;
```

### R5. Abstract: the pieces on left half-lines use the reflected measure

**Why.** In Case 2 and on J⁻ in Case 3 the half-line is (α, ·). Lemma 8.4 (`lem:halfline`) then applies the symmetric part of Proposition 4.4 (`prop:boundary`), which is the first part for the reflected measure. Remark 6.1(c) itself lists "μ_R or … the reflection μ̌_L of μ_L". So the increasing map goes to the reflection, not to "a normalized restriction of μ".

Old:
```latex
each piece is estimated through the increasing map from the extremal measure of Bobkov and Nazarov to a normalized restriction of $\mu$.
```
New:
```latex
each piece is estimated through the increasing map from the extremal measure of Bobkov and Nazarov to the normalized restriction of $\mu$ to a half-line or to the reflection of this restriction.
```

### R6. §1.7: Remark 8.8 also contains computed numbers

**Why.** Remark 8.8 (`rem:hierarchy-values`) quotes 0.978134… and 0.979322…, computed by `code/h6_hierarchy_example.py`. The sentence that says which numbers are illustrations omits it.

Old:
```latex
The numbers in Remarks~\ref{rem:P7numbers} and~\ref{rem:K2} are illustrations;
```
New:
```latex
The numbers in Remarks~\ref{rem:P7numbers}, \ref{rem:hierarchy-values} and~\ref{rem:K2} are illustrations;
```

---

## Optional suggestions

Every "old" string here is also unique in `main.tex`.

- **O1. (8.8), equality case.** The Cauchy–Schwarz gap is θ(1−θ)(√T₁′ − √∂₂T₂)², so equality holds for every T at θ ∈ {0, 1}, and Step 3 allows θ = 0.
  - Old: `with equality if and only if $T_1'=\partial_2T_2$.`
  - New: `with equality, for $\theta\in(0,1)$, if and only if $T_1'=\partial_2T_2$.`
- **O2. §8.6, product case.** (I_T) is required at every point of C, so every section satisfies it, which is more than Fubini needs.
  - Old: `says that almost every section $A^y=\{x_1:(x_1,y)\in A\}$ satisfies`
  - New: `says that every section $A^y=\{x_1:(x_1,y)\in A\}$, $y\in\Omega$, satisfies`
- **O3. Remark 8.12, Klartag citation.** Theorem 1.5(B) refers to the disintegration over the transport rays T°[u] of Theorem 1.4, which is literally the disintegration the remark describes. Theorems 1.2 and 1.5(C) give needles on which u has unit slope, which is enough. Suggested:
  - Old: `Klartag's localization theorem with a guiding function \cite[Theorems~1.2 and~1.5]{Kla}`
  - New: `Klartag's localization theorem with a guiding function \cite[Theorems~1.2, 1.4 and~1.5]{Kla}`
- **O4. Bobkov–Melbourne (not cited in v1 or v2).** [BM, Theorem 1.3] proves (1.4) for α-concave measures on complete locally convex spaces, again by localization (needles on Fréchet spaces, §§4–6). They also remark that "All proofs are essentially based on Theorem 1.1 [localization] … to reduce (1.8) to dimension one". This supports the sentence "All proofs of (1.4) that we know of use localization".
  - Old: `for $\frac12<s\le1$ he refers to the one-dimensional argument of \cite{NSV}.`
  - New: `for $\frac12<s\le1$ he refers to the one-dimensional argument of \cite{NSV}. Bobkov and Melbourne \cite[Theorem~1.3]{BM} extend \eqref{eq:main} to $\kappa$-concave measures on locally convex spaces, again by localization.`
  - Add before `\bibitem[BN]`:
    `\bibitem[BM]{BM} S.~G.~Bobkov and J.~Melbourne, \emph{Hyperbolic measures on infinite dimensional spaces}, Probab. Surv. \textbf{13} (2016), 57--88; arXiv:1405.2961.`
- **O5. Bibliography polish.** All entries are correct as they stand; these additions are optional.
  - [Kla]: replace `Mem. Amer. Math. Soc. \textbf{249} (2017), no.~1180; arXiv:1408.6322. Theorem numbers refer to the arXiv version.` by `Mem. Amer. Math. Soc. \textbf{249} (2017), no.~1180, vi+82~pp.; arXiv:1408.6322. Theorem numbers refer to the arXiv version.` (zbMATH gives vi+82 pp.)
  - [Tsu]: replace `Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705.` by `Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705. Section and remark numbers refer to the arXiv version.` I could not retrieve the published PDF, and the cited §1, §3.2, §4 and Remark 4.2 were checked in arXiv v1 only.
  - [BN]: the English translation is titled "Sharp dilation-type inequalities with *a* fixed parameter of convexity" (Crossref, zbMATH). The Zapiski title used in the paper matches Bobkov–Melbourne's citation, so no change is needed.
- **O6. Remark 8.12, process wording.** "both checks of the second pass carried them out" is a process statement. Consider: `We do not write out these routine approximation steps.` (old: `We do not write out these routine approximation steps; both checks of the second pass carried them out.`).
- **O7. Corollary R′, μ(Ã) = 1.** The case excluded by the hypothesis μ(Ã) < 1 is trivial, since then μ(A) = 1 by Lemma 3.1(c). A clause saying so would close the statement.
- **O8. Abstract scope.** A closing clause such as "For $n\ge2$ the question remains open." would mirror §1.6. The abstract does not overclaim without it.

---

## What was checked, and how

**1. Scope and claims.**
- The intro answers the Bobkov–Nazarov question in dimension one only. "n ≥ 2 by plans" stays open: §1.6, Remark 8.12 and Problem 10.1. Remark 8.12 says the needle route is localization, not a plan.
- Hostile point S2 is resolved. There is no "canonical"/"one canonical map" wording and no "no superadditivity" contrast. Remark 8.5(a) says both proofs use the star-shapedness of χ, the inequality behind its superadditivity, and (c) says T1 uses superadditivity over the gaps. This is accurate.
- The needle route is credited to Klartag and Tsuji (§1.7, Remark 8.12). Remark 9.4 says such a proof "uses a decomposition into needles, not a single Knothe or Brenier plan", and §1.5 says "localization is not a transport step". The overclaims found are R2–R5.

**2. Theorem R and Corollary R′.** I re-derived these line by line.
- Lemma 8.1, and Lemma 8.2 (`lem:I2reduction`) in both directions. The sup argument handles accumulating gaps: every component of (y,x)∖C has its right endpoint b′ in C with z_{J′} = T(b′) ≤ T(x) ≤ y < b′, and the bound passes to c = sup b′ by monotone limits.
- Lemmas 8.3 and 8.4, the case analysis, and the impossibility of Case 1 with b = β and Case 2 with a = α.
- The share identities (8.3)–(8.5), symbolically (`code_audit1_v2/a1v2_symbolic.py`).
- Proposition 8.6:
  - With ω strictly increasing for κ < 1, equality forces Γ⁺ = 0 or Γ⁻ = 0 for each gap.
  - The two-gap algebra s(t₂−t₁) = F(a₂) − F(b₁) forces a₂ = b₁, checked symbolically.
  - Both examples are κ-concave and satisfy (I_T).
- Proposition 8.7(a), (b) and (d), including the uniform example; Remark 8.5(c), (1−s)v − sm = −s(1−s)t.
- Independent numerical test (`a1v2_thmR_lp.py`):
  - The LP maximizes μ(B) under the in-gap one-sided conditions only, which is a relaxation of (I_T), over profiles that are constant on cells.
  - 217 random κ-concave configurations, with κ ∈ {1, 0.75, 0.5, 0.2, 0, −0.3, −1, −4}, up to four gaps, boundary gaps and isolated core points, and all three cases seen for every κ.
  - Maximum of LP − (1−φ(s)) is 1.1·10⁻¹⁵. The LP never exceeds the per-piece bound (8.2) (maximum excess 1.2·10⁻¹⁵), and the piece bound never exceeds the share bound (maximum 1.1·10⁻¹⁶).
  - The one-gap and two-gap equality examples of Proposition 8.6 attain 1 − φ(s) exactly, for κ = 0.5, 0.25 and 0.
  - Remark 8.8 is reproduced: z = 2.9106432338, ratios 0.978133847 and 0.979322279.

**3. Proposition K2.**
- Steps 1–4: area formula, bathtub, the interpolant lying above Γ, and (8.8).
- (8.8): the gap is θ(1−θ)(√T₁′ − √∂₂T₂)², and the linear form fails by −θ(1−θ)(1−T₁′)(1−∂₂T₂), both symbolic.
- Hölder for means with γ = κ/(1−2κ) and 1/κ = 1/γ + 2, tested on 2·10⁵ random cases for n = 1, 2; Borell's exponent for n = 2.
- Remark 8.11(b): μ(T_δ(C)) = s^δ∫a^δ(δ+(1−δ)a), weighted AM–GM, and the fact that R_δ satisfies (I_T) along all Knothe rays under (a).
- Remark 8.11(c), which I derived independently (`a1v2_k2_criterion.py`):
  - ρ′ is a positive multiple of a function affine in λ, so (b) is equivalent to V₀ ≥ 0 and V₁ ≥ 0, where V₁ is the paper's T₁′h(1+h) − h − Dh′.
  - The identity V₀ = T₁′h³ + (1−h)V₁, together with Dh′ ≥ 0, shows V₁ ≥ 0 ⟹ V₀ > 0. So the stated equivalence holds.
  - The minima of V₁ for the four shapes match the paper (0.369714, 0.316971, 0.640738, −0.507444), and V₀ > 0 for all of them.
- The product case in §8.6 and the Unif⊗Exp Jensen example check.

**4. Obstruction V (Proposition 8.9).**
- The exact class is (V1)–(V3): locally bounded variation and a sign condition on the continuous part of (x − T(x))dτ, with no merely measurable times. The paper states this.
- The proof is sound: (V2)–(V3) with T(x) > x make τ nonincreasing, and the four forced times follow by induction.
- I also checked the one-interval positive example.
- `code/h2_vt_recheck.py` reproduces its stored output exactly:
  - x₀ = 0.06538495149025435, s = 0.26271672403947541…, φ(s) = 0.72023345457303164962…, μ(A) = 0.90059132185783414….
  - Bound 0.652537808000247968743684963916 at 40 and 80 digits.
  - Interval enclosures [0.65253780800024796, 0.65253780800024797] < [0.72023345457303164, 0.72023345457303165].

**5. Consistency with v1.**
- The v1 problem "a single plan in dimension one" (`prob:single`) is removed, since Theorem R answers it.
- The v1 passages saying that the plan's ray information is insufficient now say "on whole segments, for κ = 0", except the two spots in R4.
- Remark 6.1's accounting is unchanged; R2 aligns the new sentences with it.
- Theorems T1 and P7 (Theorems 1.2 and 1.3), Corollary 7.2 and Propositions 9.1–9.2 are unchanged from the final v1.

**6. New elementary details (STATUS item 6).** All checked as in items 2–4:
- Lemma 8.1 (the plan pushes μ_C to μ; T(x) ∈ K μ_C-a.e.) and Lemma 8.3 (ω is strictly increasing for κ < 1).
- Lemma 8.4, (8.6) with its equality discussion, and the one-interval variable-time example (admissible, τ* < δ).
- Proposition 8.7(d) (z ∈ J for one interior gap), Remark 8.5(a) (self-similarity S(η+(1−κη)ξ) = S(η)S(ξ), symbolic), and Remark 8.12's Borell/CD(0,N) translation.

**7. Bibliography.** Checked against Crossref, zbMATH and the arXiv sources.
- [Tsu]: Analysis and Geometry in Metric Spaces 9 (2021), no. 1, 219–253, DOI 10.1515/agms-2020-0128, correct. The citations §1 ("as Klartag mentioned in [K, p.65]", Theorem 1.1 for Ric_N ≥ 0 with N ∈ (−∞,0)∪[n,∞], recovering s ≤ 1/n) and Remark 4.2 are correct in arXiv v1.
- [Kla]: Mem. AMS 249 (2017), no. 1180 (vi+82 pp., DOI 10.1090/memo/1180), correct. Theorem 1.2 is the "Localization theorem" and Theorem 1.5 the "Localization theorem with a guiding function" (arXiv v1, the only version), correct. The arXiv version contains no dilation statement, consistent with the caveat. p. 65 of the memoir could not be inspected (paywalled); the paper attributes it through Tsuji, which is accurate.
- [Fra]: EJP 14 (2009), 2068–2090, DOI 10.1214/EJP.v14-695, correct.
- [Bob07]: EJP 12 (2007), 1072–1100, DOI 10.1214/EJP.v12-440, correct.
  - For both [Fra] and [Bob07], the paper numbers (no. 71 and no. 39) could not be confirmed online, because Project Euclid served only a script stub. Volume, year and pages are confirmed.
- [BN]: Zap. Nauchn. Sem. POMI 351 (2007), 54–78, and J. Math. Sci. 152 (2008), no. 6, 826–839, DOI 10.1007/s10958-008-9100-9, correct.
- [Bob03]: Advances in Mathematics Research Vol. 2, Nova Sci. Publ., 2003, 151–175, correct (zbMATH: ed. G. Oyibo).
- Bobkov–Melbourne: not cited; data in O4.
- The page and theorem citations of [BN], [Bob03], [Bob07], [NSV] and [Fra] are unchanged from the final v1 and were not re-verified here.
- The only wrong statement about the literature is R1.

**8. Scripts.** All five scripts in `code/` were rerun from a copy under `/tmp` (Python 3.12.3). Every output is byte-identical to the stored `.txt` (`code_audit1_v2/rerun_code_comparison.txt`): `h1_identities`, `h2_vt_recheck`, `h3_k2_criteria`, `h6_hierarchy_example`, `p7_check`. My own scripts and outputs are in `code_audit1_v2/`:
- `a1v2_symbolic.py` (35 checks, all OK);
- `a1v2_thmR_lp.py` (LP stress test, equality examples, Remark 8.8);
- `a1v2_k2_criterion.py` (Remark 8.11(c)).

**9. Formalities.**
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders as "Curated by Paata Ivanisvili", also in the running heads.
- `pdfauthor={Curated by Paata Ivanisvili}`; pdfcreator and pdfproducer are empty (pdfinfo confirms).
- The acknowledgment reads exactly "This work was done with Grok Bot and Cursor agents." It is the only place a company or product name occurs.
- Clean rebuild of a copy in `/tmp/a1v2/build`: 3 × pdflatex with exit code 0; no warnings, undefined references, duplicate destinations, or over/underfull boxes; 24 pages. Its text (pdftotext) is identical to the working-tree `main.pdf`.

---

## Confirmation round (version 2, revision 1)

Audited: source commit 076dd193, with `main.tex` md5 `001e140df6081f847c3ef6f132bc2916` and `main.pdf` md5 `34cd005d3e5fe014ce645e6f548d1a47`, both verified. I made no git writes.

### Verdict: PASS

**1. My required fixes are resolved.**
- R1, R2(a), R3(a)–(c), R4(a)–(c), R5 and R6 are applied verbatim. For each one, the new string occurs exactly once in `main.tex` and the old string no longer occurs (checked by substring count against the code blocks above).
- R2(b) (§1.6) and R2(c) (proof of Corollary 1.5) use the other auditor's wording, which names Lemma 3.1 (`lem:core`). This resolves the point. The wording matches the proof of Lemma 3.1:
  - closedness of Ã follows from its definition, item (b);
  - |Ã∖A| = 0, and hence μ(A′) = μ(A) and μ(Ã) = μ(A_δ), come from the δ-property of points of Ã on short centred intervals [x−r, x+r] together with Lebesgue's density theorem, item (c).
  
  It is also consistent with the accounting in Remark 6.1.

**2. The other changes introduce no error.**
- Remark 8.12: the new sentence "Let $A\supset C$ be a Borel subset of $K$." defines A, which the remark previously used without a definition. It is consistent with the later "C a compact subset of A_δ" and with "K∖A in our notation" in R1.
- Problem 10.1 (`prob:highdim`): both positive results are stated correctly.
  - Product configurations under (I_T) at every point of C: §8.6, Theorem 1.4 on every section, then Fubini. With (I_T) only at μ_C-almost every point, Theorem 1.4 would not apply directly, so "at every point" is the right hypothesis.
  - The planar class of Proposition 8.10, with the whole-segment condition (H_T) at the boundary points of the core in place of (I_T). This is exactly the hypothesis of Proposition 8.10, together with its (a) and (b).

**3. Nothing else changed.** `git diff 923f1780 076dd193 -- paper/dilation-transport/main.tex` changes exactly 10 lines: 35, 154, 156, 161, 640, 648, 691, 797, 799 and 880. A sentence-level comparison of these lines shows only the edits above:
- line 35: R2(a), R5, R3(a);
- line 154: R2(b);
- line 156: R4(a), R4(b), R3(b);
- line 161: R6;
- line 640: R2(c);
- line 648: R3(c);
- line 691: R4(c);
- line 797: the definition of A in Remark 8.12;
- line 799: R1;
- line 880: Problem 10.1.

The line count is unchanged. The other files in the commit are audit reports, notes (`REVISIONS.md`, `STATUS.md`) and scratch code.

**4. Rebuild.** I copied the source to `/tmp/a1v2/build_r1` and ran pdflatex three times; every pass exited with 0.
- There are no warnings, undefined references, or over/underfull boxes, and the PDF has 24 pages.
- Its text (pdftotext) is identical to the working-tree `main.pdf`.
- pdfauthor is "Curated by Paata Ivanisvili"; creator and producer are empty.
- The author line and the acknowledgment "This work was done with Grok Bot and Cursor agents." are unchanged. That acknowledgment is the only place a company name occurs.

The optional suggestions O1–O8 were not applied; none of them is needed for PASS.
