Curated by Paata Ivanisvili

# Revisions — paper/exp-sum-zeros

Response to `AUDIT_paper_1.md` (R1, O1–O5) and `AUDIT_paper_2.md` (R1–R4, O1–O8). Both audits returned PASS WITH MINOR
REVISIONS and found no mathematical error. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `b6dc0a4bf599e4f1ad8bcb1e5e4db289`, 776 | `f1149ceaa6b569151be3a6b123802421`, 15 pp. |
| revised | `ecc1437b8fcde7c068700461dcb888a8`, 778 | `15d16723649ff1c37d212d75e5812386`, 15 pp. |

- Three pdflatex passes give no warnings, no overfull or underfull boxes and no undefined references or citations (`main.log`;
  the only match of "warning" is the banner of the `infwarerr` package).
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- Auxiliary files were removed with `latexmk -c`.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is
  no XMP stream. The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is unchanged (l. 47).
- The acknowledgment line is unchanged and is still the last line before the bibliography (old l. 710, new l. 712). A grep of
  `main.tex` and of the PDF text finds no other mention of companies or software agents.
- Two statements changed, and neither claims anything new.
  - Theorem 5.8 is reworded so that it claims exactly what its proof gives.
  - Theorem B(b) loses the restriction n ≥ 64, which Remark 6.2(1) of the audited paper already removed.
  - The other changes are in the abstract, §1.2, §1.3, Remark 3.5, the proofs of Lemma 5.1 and Theorem 5.8, Remark 6.2, §8
    and §9. The value 0.0359 in §1.2 is audit 2's computation from [Ha] and [RS], checked against both sources (R4 below).
- Code: no script changed. All six scripts were rerun from a copy in /tmp: exit code 0, and every output is byte-identical to the
  committed `.txt` file.
- The page count is unchanged.

## Audit 1

**R1 (§8, l. 691: how far the lower bound for |g(0)| reaches; the same point as audit 2, R2).**
- Check.
  - In §8, after the normalisation ā = 0, g(0) = E e^{iY_a}, where Y_a is the Y of Lemma 4.6 for w = (a_1,…,a_{n−1},0).
    Here Σ_j w_j = 0 and ‖w‖² = (n−1)s_a² ≤ n s_a², so Lemma 4.6 holds with every s ≥ s_a.
  - Lemma 5.2 with s = 0.267 gives |g(0)| ≥ β(0.267) ≥ 0.005182 (`concentration_constants.txt`).
  - Proposition 5.7(c) with s = 0.3358 gives |g(0) − 1| ≤ B(0.3358) ≤ 0.9997793067 (`sun_constants.txt`). Hence
    |g(0)| ≥ 1 − B(0.3358) = 2.2069…·10⁻⁴ > 2.2·10⁻⁴.
  - So the old clause "what fails for s_a > 0.267 is our lower bound for |g(0)|" contradicted Theorem 5.8.
- Old l. 691, new l. 693. "what fails for $s_a>0.267$ is our lower bound for $|g(0)|$." becomes "what we lack for $s_a>0.3358$ is
  a lower bound for $|g(0)|$. For $s_a\le0.267$, Lemma~5.2 gives $|g(0)|\ge\beta(0.267)>0$ (Section~9), and for $s_a\le0.3358$,
  Proposition~5.7(c) gives $|g(0)|\ge1-B(0.3358)>2.2\cdot10^{-4}$, as in Theorem~5.8."
  - The new text uses audit 1's threshold 0.3358, and it names both bounds, as audit 2 suggested.
  - The bounds are evaluated at the endpoints 0.267 and 0.3358 rather than at s_a, so no monotonicity of β in s is needed.
  - "What we lack" replaces "what fails" because B(s) < 1 holds slightly beyond 0.3358 (B(0.33582) < 1 < B(0.33583) in
    `sun_constants.txt`); the paper certifies the bound only up to 0.3358.
  - §9 now lists β(0.267) > 0 among the checks of `concentration_constants.py` (new l. 703; audit 2, O5).

**Optional suggestions.**
- O1 (l. 689: state 0.3358 instead of 0.26 for Question 8.2): not applied.
  - Saying that the answer to Question 8.2 is positive for s_a ≤ 0.3358 would add a new quantitative statement to the paper,
    with a constant such as audit 2's 8.87.
  - The sentence with 0.26 is true and is proved by the remark after Theorem 7.1. After R1, the next paragraph says that the
    lower bound for |g(0)| reaches 0.3358.
  - Only the reference was made explicit (new l. 691): "the answer is positive" became "the answer to Question~8.2 is positive".
    This is needed because the sentence before it now discusses the strengthened version of the question (audit 2, O1(a)).
- O2 (l. 654: Proposition 5.7 gives a finite excess up to 0.3358): not applied, for the same reason. The remark after
  Theorem 7.1 is about the method of Theorem 7.1(a), and it describes that method correctly.
- O3 (l. 698, running time): applied.
  - Timing (rerun in /tmp): `concentration_constants.py` used 32.6 s of CPU time. Its wall time was 95 s, but the machine had a
    load average of about 25 on 8 cores. The other five scripts took 0.2–7.4 s each.
  - Old l. 699, new l. 701. "all of them run in a few seconds and are distributed with the source of this paper" becomes "The
    scripts are distributed with the source of this paper; \texttt{concentration\_constants.py} takes about half a minute, and the
    others run in a few seconds."
- O4 ([McS], "no. 3–4" against Crossref's "issue 3"): not applied.
  - The Crossref record (api.crossref.org/works/10.4171/lem/1017) gives issue 3.
  - The publisher's article page, reached through doi.org/10.4171/lem/1017, lists "Vol. 67, No. 3/4, pp. 229–299", a combined
    fascicle. The entry (l. 750) follows the publisher.
- O5 (§8: say which lower bound for |g(0)| is meant): applied through R1. The new sentence names the β-bound of Lemma 5.2 and
  the 1 − B bound of Proposition 5.7(c), with the range of each.

## Audit 2

**R1 (Theorem 5.8, l. 503–505).**
- Check.
  - `sun_constants.py` was rerun, and its output is byte-identical to the committed file. It gives
    B(0.3358) ∈ [0.9997793067, 0.9997793067], so 1 − B(0.3358) = 2.2069…·10⁻⁴ > 2.2·10⁻⁴.
  - The proof applies Proposition 5.7(c) with s = 0.3358 to the Y of (4.2), where ‖w‖² = n s(x)² ≤ n(0.3358)². It gives
    |e^{−in x̄ λ̄}Φ_Λ(x) − 1| ≤ B(0.3358) < 0.99978, hence |Φ_Λ(x)| > 2.2·10⁻⁴|e^{in x̄ λ̄}|.
  - The old wording ("Theorem 5.3, Corollary 5.4 and the displayed inequality of Corollary 5.5 hold with 0.3358 in place of
    0.26") includes the first statement of Theorem 5.3, |Φ_Λ(x)| > 0.127|e^{in x̄ λ̄}|. That bound comes from Lemma 5.2 with
    s = 0.26 and is not proved at 0.3358.
- Old l. 504, new l. 506. The statement now reads: "Let $n\ge2$, let $\lambda\in\CC^n$ have distinct entries with
  $|\lambda_k|\le1$, and let $x\in\CC^n$ with $s(x)\le0.3358$. Then $|e^{-in\bar x\bar\lambda}\Phi_\Lambda(x)-1|<0.99978$; in
  particular $|\Phi_\Lambda(x)|>2.2\cdot10^{-4}\,|e^{in\bar x\bar\lambda}|>0$. Consequently, no $p\in\cE_n$ vanishes on a multiset
  $x$ of $n$ points with $s(x)\le0.3358$, and Corollary~5.4 and the displayed inequality of Corollary~5.5 hold with $0.3358$ in
  place of $0.26$."
  - This is audit 2's text, except that "the second statement of Theorem 5.3" is written out.
- Old l. 508, new l. 510 (proof).
  - "Apply Proposition 5.7(c) …" now begins "As in the proof of Theorem~5.3, apply …".
  - "The corollaries follow as before." becomes "The other statements follow as in the proofs of Theorem~5.3 and Corollaries~5.4
    and~5.5.", because the statement now lists the non-vanishing separately.
- The other places that use Theorem 5.8 need only the radius 0.3358, which the new wording keeps: l. 129, Remark 6.2(2) (new
  l. 563), §8.1 (new l. 696) and the new paragraph after Theorem B (new l. 140).

**R2 (§8, l. 691).** This is the same point as audit 1's R1; see there. The new text follows audit 2's structure, naming both
lower bounds and their ranges, but it does not say "only": a range of validity is stated, not a failure beyond it.

**R3 (Theorem B(b): drop n ≥ 64; l. 53, 131, 135, before l. 140).**
- Check. Remark 6.2(1) proves (b) for every n ≥ 2.
  - n ≥ 3: the proof of Theorem 6.1(iii) needs ρ = (n−1)/r > 2. This follows from 2c√n < n − 1, which holds since
    c = 0.29 gives 1.0046 < 2 at n = 3 and (n−1)/√n increases.
  - The proof then gives |φ₀(u) − 1| < F(n) ≤ F(3) ≤ 0.34286616 < 1 (`contour_constants.txt`). F is decreasing because
    n/(n−1) and √n/(n−1) decrease and 1 − 2c√n/(n−1) > 0 for n ≥ 3.
  - n = 2: the zeros are at least π > 0.29√2 apart (Proposition 2.3).
  - Theorem 5.8 with Corollary 5.5 (s_a = 0) gives the larger radius 0.3358 n/√(n−1) ≥ 0.3358√n > 0.29√n.
- Old l. 53, new l. 53 (abstract). "moreover $p$ has no other zero in $D(a,0.29\sqrt n)$ when $n\ge64$, and none in
  $D(a,n/40)$ when $n\ge117$" becomes "moreover $p$ has no other zero in $D(a,0.29\sqrt n)$, and none in $D(a,n/40)$ when
  $n\ge117$".
- Old l. 131, new l. 131. The attribution "[Theorems~6.1 and~6.3]" of Theorem B becomes "[Theorem~6.1, Remark~6.2,
  Theorem~6.3]". Audit 2 suggested "Theorems 6.1, 6.3 and Remark 6.2"; this version lists them in numbering order.
- Old l. 135, new l. 135. "(b) if $n\ge64$, then $p$ has no zero in $D(a,0.29\sqrt n)$ other than $a$;" becomes "(b) $p$ has no
  zero in $D(a,0.29\sqrt n)$ other than $a$;".
- New l. 140 is a new paragraph after Theorem B, before old l. 140 (= new l. 142). It reads: "Part~(b) is Theorem~6.1(iii) for
  $n\ge64$ and Remark~6.2(1) for $2\le n\le63$. It also follows from the refinement of Theorem~A: by Theorem~5.8 and
  Corollary~5.5, $p$ has no zero other than $a$ in the larger disc $D(a,0.3358\,n/\sqrt{n-1})$ (Remark~6.2(2)). For $n\ge64$,
  Theorem~6.1(iii) gives in addition the quantitative bound $|e^{-iu\bar\lambda}\varphi(u)-1|<0.0755$ for $|u|<0.29\sqrt n$, where
  $p(a+u)=Cu^{n-1}\varphi(u)$ with $\varphi(0)=1$, and $\bar\lambda$ is the mean of the frequencies."
  - The first two sentences are audit 2's text.
  - The last sentence differs from audit 2's because it defines φ and λ̄, which are not yet defined in the introduction.
  - φ is determined by φ(0) = 1, because the zero has order exactly n − 1. By Theorem 6.1(i), φ(u) = E e^{iu⟨t,λ⟩}.
- Theorem 6.1(iii) itself keeps n ≥ 64, which its constant 0.0755 needs. In interval arithmetic,
  F(63) = 0.0755263… > 0.0755 > F(64) = 0.0754356….
- The novelty sentence is unchanged (old l. 168, new l. 170); see O8.
- `STATUS.md`: the rows for Theorem 6.1 and Remark 6.2 now say which part of Theorem B each one proves. The list of statements
  beyond the verified list records that item 4 (Remark 6.2(1)) was blind-checked by audit 2 and item 1 (Theorem 5.8) by audit 1.

**R4 (Hayman's 0.025 and Rahman–Stankiewicz; l. 114, 129).**
- Check against the sources. Both papers were fetched into /tmp from the journal's website, and the page images were read
  directly, since the text layer garbles the formulas.
  - [Ha, p. 117]: (1.1) is y⁽ⁿ⁾ + a₁y⁽ⁿ⁻¹⁾ + … + aₙy = 0 in D₀ = {|z − z₀| < R}, 0 < R ≤ ∞, with a_ν regular and bounded.
  - [Ha, p. 123], Theorem 6: a solution has at most n − 1 zeros in |z − z₀| ≤ R₁ = min{t₀n^{1/2}/(e√20), R/[4e(5n)^{1/2}]},
    where t₀ is the positive root of Σα_ν t^ν = 1.
  - After Theorem 7, Hayman says that the result for n > 36 is deduced from Theorem 6 and the case n ≤ 36 from Theorem E.
  - [Ha, pp. 129–130]: f = y e^{−ω₀z} satisfies P(D)f = 0, where |b_k| ≤ Δ′^k n^{k/2}, Δ′ ≤ 2Δ and b₁ = 0. Hayman takes
    t₀ = α/(2Δn^{1/2}) with α = (√5−1)/2, and (5.1) gives Σ t₀^ν|b_ν| < Σ_{k≥2} α^k = 1.
  - Theorem 6 with R = ∞ then gives at most n − 1 zeros in |z| ≤ n^{1/2}t₀/(e√20) = α/(4e√5Δ) ≈ (39.3Δ)⁻¹.
  - This deduction does not use n > 36. The split at 36 only says which of the two bounds of Theorem 7 is larger. So the
    constant obtained from Theorem 6 holds for every n.
  - [RS, pp. 166–167]: "Theorems 4 and 6 of his paper may respectively be replaced by" Theorems 4′ and 6′. Theorem 6′ has the
    hypotheses of Hayman's Theorem 6, word for word, and the radius R′₁ = min{t₀√n/(e√10), R/(2e(10n)^{1/2})}.
  - A search of the RS text finds no mention of exponential polynomials or of Theorem 7.
  - With 6′ in place of 6, the radius becomes n^{1/2}t₀/(e√10) = (√5−1)/(4e√10Δ). Interval arithmetic (mpmath.iv, 40 digits;
    the script is in /tmp only) gives (√5−1)/(8e√5) = 0.0254198…, (√5−1)/(4e√10) = 0.0359490… > 0.0359, and a ratio of exactly
    √2. This confirms audit 2's computation.
  - Improvement factors: 0.26/0.0359 ≈ 7.2, 0.3358/0.0359 ≈ 9.4, and 0.26/0.025 = 10.4.
    - The paper states no improvement factor for its own constants, before or after the revision.
    - The only factor in the text is RS's "about √2", which is accurate. The factor is exactly √2 for RS's Theorems A′ and
      6′. For Theorem 4′ it is 12.2/(e√10) ≈ 1.419, because Hayman's Theorem 4 has the rounded constant 12·2 (that is, 12.2).
    - So "about" is kept; audit 2's suggested text dropped it.
- Old l. 114, new l. 114. After "… by a factor of about $\sqrt2$", the clause "; we did not find an improvement of Theorem~7 of
  [Ha]." becomes ". They do not discuss Theorem~7 of [Ha], but their Theorem~6$'$ has the same hypotheses as [Ha, Theorem~6], with
  $e\sqrt{10}$ in place of $e\sqrt{20}$, and Hayman's deduction of the constant $0.025$ from his Theorem~6 [Ha, p.~130] then gives
  $(\sqrt5-1)/(4e\sqrt{10})>0.0359$ in place of $(\sqrt5-1)/(8e\sqrt5)\approx0.0254$. So the case $l=1$ holds with
  $\delta=0.0359$. We did not find a further improvement of Theorem~7 of [Ha]."
- Old l. 129, new l. 129. "Hayman's Theorem~7 gives $0.025$." becomes "Hayman's argument gives $0.025$, or $0.0359$ with the
  refinement of Rahman and Stankiewicz (Section~1.2)."
- Abstract, old l. 53, new l. 53 (this is also the second half of O7). "This improves the constant $0.025$ in a theorem of Hayman
  (1973)." becomes "This improves the constant $0.025$ in a theorem of Hayman (1973), and the value $0.0359$ that his proof gives
  with a refinement of Rahman and Stankiewicz (1974)."
- `STATUS.md`: the §1 and Theorem A rows and the [RS] entry under References now mention 0.0359.

**Optional suggestions.**
- O1(a) (the strengthened Question 8.2 is a reformulation of (P)): applied.
  - Old l. 689, new l. 691. After "would give (8.1), and hence (P)", the text adds "; conversely, (P$'$) gives this version with
    $K=1/\delta$, so it is a reformulation of (P) rather than a reduction".
  - This is the trivial direction: (P′) gives N_p(D(ā,R)) ≤ (n−1) + R/δ ≤ (n−1) + (r+R)/δ.
  - In the same paragraph, "the answer is positive" became "the answer to Question~8.2 is positive".
- O1(b) (constant 8.87 for s_a ≤ 0.3358): not applied. It would be a new quantitative statement; see audit 1, O1.
- O2 (l. 691).
  - (i) Applied. "$w_0\in D(0,1)$" becomes "$w_0\in\overline D(0,1)$" (new l. 693). Check: for |w₀| ≤ 1 we have
    D(0,R) ⊂ D(w₀,R+1), and |g(w)| ≤ B₂(1)e^{1+e(R+1)} on |w − w₀| = e(R+1), so the displayed bound is unchanged. The closed
    disc matches the maximum over |w| ≤ 1, which is attained on |w| = 1.
  - (ii) Not applied. The caveat says that an absolute lower bound can hold only if no configuration with g ≡ 0 and s_a < 1
    exists, and that none exists for n = 3. It is a new mathematical claim, with its own continuity argument and its own n = 3
    argument. The paper's sentence is a correct implication without it.
- O3 (3.06 → 0.865 through Proposition 5.7): not applied, since it is a new constant. The remark after Theorem 7.1 describes the
  method of Theorem 7.1(a) and is correct as it stands.
- O4 (monotonicity in Remark 6.2(1)): applied. Old l. 559, new l. 561. "and $F(3)<0.343$" becomes "and $F(n)\le F(3)<0.343$,
  since $F$ is decreasing (proof of (iii))".
- O5 (end point of the grid; §9): applied.
  - In the script, the Riemann sums cover [t*, T] and the tail bound starts at T, the last grid point. Here
    T = t* + 8 + ⌊256(32 − t*)⌋/256, which lies in (40 − 1/256, 40], and the tail condition is rechecked at T.
  - Old l. 417, new l. 419 (proof of Lemma 5.1). "the tail beyond $t=40$ by $\int_{40}^\infty e^{-t}\dd t$" becomes "the tail
    beyond the last grid point $T\le40$ by $\int_T^\infty e^{-t}\dd t$".
  - Old l. 701, new l. 703 (§9). "over $[t_*,40]$ … on a dyadic grid; and over $[40,\infty)$ by $\int_{40}^\infty e^{-t}\dd t$"
    becomes "over $[t_*,T]$ … on a dyadic grid whose last point is $T\le40$; and over $[T,\infty)$ by $\int_T^\infty e^{-t}\dd t$".
  - The list of checks in the same item now begins "$\beta(0.267)>0$ (used in Section~8), $\log(B_2/\beta)<3.06$ at $s=0.26$
    (remark after Theorem~7.1)". The script prints both checks.
- O6 (l. 289): applied. Old l. 289, new l. 291. "and $C(\eps)$ grows exponentially in $1/\eps$" becomes "and in this method
  $C(\eps)$ grows exponentially in $1/\eps$".
- O7 (abstract): the second half (the value 0.0359) is applied; see R4.
  - The first half (mentioning 0.3358 in item (1)) is not applied. The abstract states Theorems A–D in the form of §1.3, where
    the refinements 0.3358 and 0.0904 are given right after Theorems A and C.
  - Adding one refinement to an already long abstract would not clearly be an improvement.
- O8 (novelty sentence, old l. 168, new l. 170): not applied, as redundant after R3.
  - The paragraph inserted after Theorem B already says that part (b) also follows from Theorem 5.8.
  - The sentence "Theorem A, parts (a)–(c) of Theorem B and Theorem C are new as far as we can tell" remains accurate.

## Files
- Changed: `main.tex`; `main.pdf` (recompiled); `STATUS.md`. In `STATUS.md` the following changed:
  - the paper line (md5 sums);
  - the rows for §1, Theorem A, Theorem 5.8, Theorem 6.1, Remark 6.2, Theorem 7.1(b), the remark after Theorem 7.1, Proposition
    5.6, Corollary 5.5 and §8;
  - the list of statements beyond the verified list (which audit blind-checked each item);
  - the [RS] and [McS] entries under References, and the Code section;
  - the Status, which is now "Revisions applied, awaiting confirmation by both auditors";
  - one line appended to the Audits log.
- New: `REVISIONS.md`.
- `code/` is unchanged.
- Kept in /tmp only: the PDFs and page images of [Ha] and [RS], the Crossref record and the publisher's page for [McS], the
  interval-arithmetic check of 0.0254/0.0359, and the build log.

## Round 2 (after the re-reviews; 21:40 PT)
Paper audit 1 re-review: PASS (md5 ecc1437b…). Paper audit 2 re-review: PASS WITH MINOR REVISIONS, one required change R4′.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| round 1 | `ecc1437b8fcde7c068700461dcb888a8`, 778 | `15d16723649ff1c37d212d75e5812386`, 15 pp. |
| round 2 | `2b9e69e521b93df3c9033f6daef94595`, 778 | `6596f0f401912ec412d92a49c2451482`, 15 pp. |

**R4′ (audit 2; l. 53, 114, 129).** Rahman–Stankiewicz's Lemma A′ [RS, (1.5)] improves the coefficient bound of [Ha, Lemma 1] used on p. 129 of
[Ha] to |b_k| ≤ (√(n/2))^k ρ₀^k (k > 1); with Theorem 6′ (e√10 in place of e√20), Hayman's deduction gives (√5−1)/(4e√5) = 0.050839… > 0.0508
instead of (√5−1)/(4e√10) = 0.03594… (ratio to Hayman's (√5−1)/(8e√5) = 0.02541…: exactly 2). Changes: l. 53 'the value $0.0359$ that his proof gives
with a refinement of' → 'the value $0.0508$ that his proof gives with the refinements of'; l. 114: the sentence on [RS] now cites Lemma A′ and Theorem 6′,
[Ha, pp. 129–130], the value (√5−1)/(4e√5) > 0.0508 and δ = 0.0508; l. 129 'or $0.0359$ with the refinement of' → 'or $0.0508$ with the refinements of'.
No other change. Improvement factors over the previous constants: 0.26/0.0508 ≈ 5.1, 0.3358/0.0508 ≈ 6.6. Three pdflatex passes: no warnings, no
over/underfull boxes, no '??'; auxiliary files removed; metadata unchanged (Author 'Curated by Paata Ivanisvili', Creator/Producer empty).

## Round 3 (21:50 PT; optional note of audit 2's round-2 confirmation)
Both auditors passed round 2 (md5 2b9e69e5…). Audit 2 noted (optional) that l. 114 used b_k and ρ₀ without defining them. Applied: 'improves the
coefficient bound of [Ha, Lemma 1] that Hayman uses on p. 129 of [Ha] to $|b_k|\le(\sqrt{n/2})^k\rho_0^k$ for $k>1$' → 'sharpens the coefficient bound
of [Ha, Lemma 1] that Hayman uses on p. 129 of [Ha] by the factor $2^{-k/2}$ in the $k$-th coefficient ($k\ge2$)'. Nothing else changed.
main.tex md5 a7c76bdf591eba4a3a9462ac78e475ba (778 lines), main.pdf md5 b6c307ecd5df2ee9f61fec7c58a9cfa8 (15 pp.); clean 3-pass build; metadata unchanged.

## Credit correction (2026-12-20 20:24 PT, continuation run; no mathematical change, not re-audited)
Source: the literature re-check of 2026-12-20 (`catalog/recheck/F.md`). Tijdeman's Theorem 1, (2.2) (checked through Waldschmidt's restatement,
Numdam STNB_1971____A4_0): for all real s > 1, t > 0, N ≤ (1/log s){(n−1)log((st+s+t)/t) + (st+s+2t)RΔ + 1/s}; with s = t large this is
(1+ε)(n−1) + C(ε)RΔ, i.e. Theorem D. Van der Poorten (Enseign. Math. 23 (1977), p. 29) reports Voorhoeve's δ = 1/8 for l = 1, n > 4.
Changes: abstract items (1) and (4); §1 known-results items on Tijdeman (now Theorem 1, (2.2), restated by [Wa]; the quoted case 3(n−1)+4rΔ kept)
and on the case l = 1 (Voorhoeve's 1/8 via [vdP]); Theorem D's header ("already in [Ti, Theorem 1]"); the Novelty sentence on Theorem D;
acknowledgment "This work was done with ..." replaced by "The proofs in this paper were generated using Grok Bot using Grok Build."; new
references [vdP], [Wa]. Three pdflatex passes: no warnings, no over/underfull boxes, no '??'; 15 pp.; metadata unchanged.
main.tex md5 dda2da7f64b0e5f6027cceb9a2517049 (784 lines), main.pdf md5 74a3245bdf32edc581c8cff693c456d4.

## Version 1.2 (01:03 PT, 22 December 2026): a statement on matrix integrals that would settle Problem 1 is cited; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N125; `targets/hciz-stable-nonvanishing/NOTE.md` (the same gap, found independently).

1. Section 1.2 (Known results), last paragraph, last sentence. Old: "We found no solution of Problem~1 in the literature, and it remains open." New: "A statement on matrix integrals would settle Problem~1. Novak \cite[Theorem~1.2]{Nov} (preprint) states that for some $\eps>0$ and all $n$ the integral $\Phi_\Lambda(x)$ of Theorem~E below does not vanish if $|\lambda_k|\le1$ and $|x_j|\le\eps n$. By Theorem~E, no $p\in\cE_n$ would then have $n$ zeros in a closed disc of radius $\eps n$; with Tijdeman's bound $3(n-1)+4r$ for $r>\eps n$ this gives (P$'$). The estimates for the proof are given there for Taylor coefficients of order at most $n$; we could not complete the step to orders up to a multiple of $n^2$ \cite[\S4.7]{Nov}. We found no solution of Problem~1 in the literature, and it remains open."
2. Bibliography (layout only: more lines on page 15). Old: "\bibitem[KY]{KY}" New: "\enlargethispage{4\baselineskip}
\bibitem[KY]{KY}"
3. Bibliography, new entry [No]. Old: "\bibitem[RS]{RS}" New: "\bibitem[No]{Nov}
J.~Novak, \emph{Topological expansion of oscillatory BGW and HCIZ integrals at strong coupling}, preprint, arXiv:2203.10746 (2022).

\bibitem[RS]{RS}"
4. Version line "Version 1.2, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 09299c083aba5d1eeb46cd8ead09336a, `main.pdf` ce96a5b9e867836ffdd219b588f21893. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (05:51 PT, 22 December 2026): dated note, Problem 1 is solved; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026. Problem 1 has a positive answer; see `paper/exponential-polynomial-zeros` (target `exponential-sum-zeros-2`; hostile audit VALID, no required fixes).

1. New paragraph after the abstract, before Section 1:
   "\noindent\emph{Note added on 22 December 2026.} Problem~1 has a positive answer: there is an absolute constant $C$ such that every exponential sum $p(z)=\sum_{k=1}^nc_ke^{i\lambda_kz}\not\equiv0$ with $|\lambda_k|\le1$ has at most $(n-1)+Cr$ zeros in every disc of radius $r$ \cite{Iv}. Up to the values of the constants, this supersedes Theorem~D; it also supersedes the statements in the abstract, in Section~\ref{sec:known} and in Section~\ref{sec:open} that Problem~1 is open. It also supersedes the discussion in Section~\ref{sec:open} of what is missing, including the question \eqref{eq:L1} on the excess in unit discs and Question~\ref{q:cluster}; both have a positive answer. Theorems~A, B, C and~E do not follow from \cite{Iv}. They give the bound $n-1$ in larger discs, and better constants near a zero of order $n-1$ or near a tight cluster of $n-1$ zeros. They also bear on a question that is still open: is there an absolute $\eps>0$ such that every disc of radius $\eps n$ contains at most $n-1$ zeros of such a $p$? The rest of the text is unchanged."
2. Bibliography, new entry [Iv] before [KY]: "Curated by Paata Ivanisvili, \emph{The number of zeros of an exponential polynomial in a disc}, companion preprint, 2026."
3. Version line on the first page: "Version 1.2" becomes "Version 1.3".

What is superseded, in the numbering of this paper: Theorem D and Corollary 3.4 (weaker than the new bound in form; for r >= n/1500 the explicit constants of Theorem 3.3 can still be better than the new constant 3500); the statements in the abstract, at the end of Section 1.2 and at the start of Section 8 that Problem 1 is open; the reduction of Proposition 8.1, which is no longer needed; the question (8.2) on the excess in unit discs and Question 8.2, which both have a positive answer. Not superseded: Theorems A, B, C and E, Theorem 5.8 and Remark 6.2 (exact bound n-1 in larger discs, better constants near an (n-1)-fold zero or a tight cluster, the matrix-integral criterion).

No theorem, proof or number of this paper changed. **The new paragraph was not read by the paper auditors.**

md5: `main.tex` ac5b3c40519d224c9fa0212375db99a3, `main.pdf` c1d861f0fbb91483fac98cdc5f4adda7. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; 15 pages; metadata unchanged. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.4 (06:48 PT, 22 December 2026): quotation from van der Poorten's survey corrected; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (record of N125, 06:39 PT; paper audits of `paper/exponential-polynomial-zeros`). Source: A. J. van der Poorten, Enseign. Math. (2) 23 (1977), p. 28, image of the original page: "M. Voorhoeve has shown, using an idea of Hayman [8], that if sigma >= 4 then R <= 1/8 Omega implies n(F,R) <= sigma - 1".

1. Abstract. Old: "the constant $1/8$ (for $n>4$)" New: "the constant $1/8$ (for $n\ge4$)".
2. Section 1.2, item "The case $l=1$". Old: "Van der Poorten \cite[p.~29]{vdP} reports that Voorhoeve showed, using an idea of Hayman, that for $n>4$ there are at most $n-1$ zeros in discs of radius $1/(8\Delta)$, which gives $\delta=1/8$ for $l=1$ and $n>4$; we read this from a poor scan and did not see Voorhoeve's original." New: "Van der Poorten \cite[p.~28]{vdP} reports that Voorhoeve showed, using an idea of Hayman, that for $n\ge4$ there are at most $n-1$ zeros in discs of radius at most $1/(8\Delta)$, which gives $\delta=1/8$ for $l=1$ and $n\ge4$; we did not see Voorhoeve's original."
3. Dated note after the abstract, last sentence. Old: "The rest of the text is unchanged." New: "The rest of the text is unchanged, except that the quotation from \cite{vdP} is corrected (p.~28, $n\ge4$; before: p.~29, $n>4$)."
4. Version line: "Version 1.3" becomes "Version 1.4". Layout: "\enlargethispage{\baselineskip}" after "\maketitle", so that the paper keeps 15 pages.

Checked, no change: the constant in the bound of Khovanskii and Yakovenko (Theorem 2, (1.10c), p. 108 of the original) is 2/pi, as printed in Section 1.2.
No theorem, proof or number of this paper changed.

md5: `main.tex` 51ba7844b347ba16a990111970821ccf, `main.pdf` 2a2593ffb04cbf0512bb64029f192f34. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; 15 pages; metadata unchanged. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.5 (20:58 PT, 22 December 2026): the abstract no longer calls the problem open

1. First page, version line.
   - Old: `\date{Version 1.4, 22 December 2026}`
   - New: `\date{Version 1.5, 22 December 2026}`
2. Abstract, third sentence.
   - Old: `The problem remains open, and we prove several partial results. (1)`
   - New: `The problem was open when this paper was written and has been solved since. We prove several partial results. (1)`
3. Abstract, last sentence.
   - Old: `We also discuss what is missing; already a bound, uniform in $n$, for the excess of zeros over $n-1$ in discs of radius $1$ is open.`
   - New: ``
4. Dated note, second sentence.
   - Old: `it also supersedes the statements in the abstract, in Section~\ref{sec:known} and in Section~\ref{sec:open} that Problem~1 is open.`
   - New: `it also supersedes the statements in Section~\ref{sec:known} and in Section~\ref{sec:open} that Problem~1 is open.`
5. Dated note, last sentence.
   - Old: `The rest of the text is unchanged, except that the quotation from \cite{vdP} is corrected`
   - New: `The rest of the text is unchanged, except that the abstract is adapted and the quotation from \cite{vdP} is corrected`

No theorem, proof or number of a statement changed.

md5: `main.tex` 747e8f0b56b6552195c59e5814a29ca3, `main.pdf` 7cf2849d3d487bdd4889b78cd85671ce. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 15 pages.

## Version 1.6 (11:18 PT, 30 December 2026): the dated note no longer calls a question open

The dated note said that it is still open whether every disc of radius εn contains at most n−1 zeros. The answer is yes, see Section 4.1 of `paper/exponential-polynomial-zeros` (revision 1) and Theorem 4.1 of `paper/turan-canonical-mean`. No theorem, proof or number of a statement changed. The new words were not read by paper auditors.

1. Old: `They also bear on a question that is still open: is there an absolute $\eps>0$ such that every disc of radius $\eps n$ contains at most $n-1$ zeros of such a $p$?`
   New: `They also bear on the question whether there is an absolute $\eps>0$ such that every disc of radius $\eps n$ contains at most $n-1$ zeros of such a $p$. (\emph{Added on 30 December 2026:} the answer is yes, see \cite[Section~4.1]{Iv}.)`
2. Old: `\date{Version 1.5, 22 December 2026}`
   New: `\date{Version 1.6, 30 December 2026}`

md5: `main.tex` 765c13a4c7bec3cb20bf7985c0ff551f, `main.pdf` b2991bb55d6ba3572cfbe035ccb950f2. 15 pages; no warnings, no overfull boxes.
