# AUDIT_paper_2 — paper/dilation-lifting (independent paper auditor 2 of 2)

**Status: COMPLETE** (2026-12-07, 19:40–20:15 UTC). Audited files, unchanged during the audit: `main.tex` md5
726572534a34a98a71691c7f4a83aa7e, `main.pdf` md5 44e8d4f36099df12fe7dd9bef982430d (21 pp.), `STATUS.md` md5
ae48a6930cba53199583270ccd6fe493, `code/check_values.py` md5 70633762007574fd7ee44566a6c37078. `AUDIT_paper_1.md` was not
read. Scratch work only in `/tmp` (`dl_audit2_build_x7`, `dl_audit2_dt`, `dl_audit2_lit`, `dl_audit2_spot`, single-threaded);
no git write command was run.

**Verdict: PASS WITH MINOR REVISIONS.** I found no mathematical error. Three wording changes are required (R1–R3, exact text
below):
- an attainment claim for an extended certificate class that is not proved (Cor. 7.7 and the paragraph after Theorem C);
- a misstated hypothesis in the paraphrase of the Fradelizi–Guédon theorem (§7.2);
- one sentence in §8.5 that lists right truncations among the certificate results (the remaining part of F8).

There are five optional items (O1–O5).

## Duty 1 — Statements and proofs

**Scope.** Every theorem, proposition, lemma and corollary is either on the verified list (`NOTE.md`; `AUDIT.md`, both
coordinator conclusions) or one of the 13 "beyond" items of `STATUS.md`. I found all 13 valid (Duty 2).
- *Withdrawn statements.* Lemma M′ appears only as a statement that fails (Remark 6.3, "a strengthened mixture lemma also
  fails"). The A7 route is not used, and the former Remark 3.4(e) is absent.
- *No claim on nonlinear combinations.* Theorem B is stated for (Lin) and (Push) only, and Theorem C for (Mix⁺) certificates
  and their limits. §1.5(iii) lists nonlinear operations among the mechanisms that are not excluded, and Remark 7.9(2)(ii)
  ends with "We do not claim that Theorem 7.6 covers nonlinear combinations of the premises."
- *Conjecture and numerics.* Conjecture 8.11 is labelled as a conjecture. §9 states that nothing there is used in a proof
  and that nothing is certified.

**Line-by-line checks.** All of the following are correct.
- §2.
  - Lemma 2.1.
  - Lemma 2.2: (a) against BN Lemma 3.1 and pp. 59–60; (b) via compact subsets.
  - Lemma 2.3(a)–(d), and Lemma 2.4 including the cone.
  - Lemma 2.5: at the junction u₁ the convex U has a limit in (−∞, ∞], so the right derivative −lim f is ≤ 0 = left
    derivative.
  - Lemma 2.6: an exponential piece is excluded because T(b) ≤ e^{−λb} − e^{−λc} < e^{−λb}; this step uses c < ∞.
- §3.
  - Lemma 3.4, Defs 3.6–3.7, Lemma 3.8.
  - Prop. 3.5. The Dirac case. K ⊂ K′, because K′ ∩ K is convex and has full measure in K, hence is dense in K. The
    reduction via Lemma 2.3(b).
  - The [DT] steps used by Prop. 3.5, checked in the compiled companion source. Lemma 2.4 there (normalized restrictions and
    reflections stay κ-concave). Lemmas 3.1–3.3 there (closed core, gaps, the BN Lemma 4.2 reduction). Prop. 4.4 there, which
    is (BG_κ) with the same admissible sets. Prop. 5.1 there (interior gaps via the normalized restrictions to (α,z) and
    (z,β), and a reflection).
- §4.
  - Lemma 4.1.
  - Prop. 4.2. Case d = N via Lemma 2.3(d) and cl K₀. Case d < N: κ_d = 1/m, f = p^{1/m} is concave and bounded, K̃ is
    convex with sections of volume p, then Lemma 4.1(a) and Lemma 2.3(d) for cl K̃.
  - Remark 4.3, against [DT] Prop. 8.2 (increasing C² diffeomorphism with T″ ≠ 0 somewhere; A the complement of an open
    interval).
- §5.
  - Thm 5.1: Jensen's inequality; strictness from Lemma 2.1(b).
  - The cube example: the worst segment ends at x₁ = 1, so A_δ = {x₁ ≤ (a−1+δ)/δ}, and this level lies in (0, a).
  - Remark 5.2(i): a^{1−δ}u^δ < a because u < a.
- §6. (6.1), Prop. 6.1, and (6.2) with Z(s) < ∞. Prop. 6.2 (√2(π+2)/8 = 0.90891 < 10/11). Remark 6.3 (formulas of (i)
  re-derived; Duty 2, item 13).
- §7.
  - Prop. 7.1, Cor. 7.2, Prop. 7.4.
  - Prop. 7.3: the proof is correct; R2 concerns only the paraphrase of the cited theorem.
  - Prop. 7.5, including ℓ_max and 0.6036.
  - Thm 7.6(a)–(c).
  - Cor. 7.7: the proof is correct; R1 concerns its last sentence.
  - Remarks 7.8 and 7.9.
- §8.
  - Lemma 8.1: t ↦ M_κ(G,t;δ) is concave, with derivative (1−δ)(M/t)^{1−κ} ≤ 1−δ.
  - Lemma 8.2 (Lemma T).
  - Remark 8.3(a)–(f), including the tail-variable criterion and q′(0) = M − (1−κ) > 0.
  - Prop. 8.4, Cor. 8.5, Example 8.6.
  - Prop. 8.7: W = γ_m independently of ε and a; h(1) = 0 and h′ ≥ δ(1−δ)(X−1); arithmetic–geometric mean inequality when
    X = 1.
  - Lemma 8.8: χ_κ(t)/t is nondecreasing.
  - Cor. 8.9: V_k is convex and positive, and V_k^{−(m+1)} is integrable because a_k ≥ 1; then the limit k → ∞.
  - Remark 8.10, Conj. 8.11 and the surrounding text.
- Appendix: Lemma A.1.

**Fixes F1–F8 and first-pass fixes.** All are applied except the second half of F8 in one sentence of §8.5 (R3).
- F1: Remark 3.4(e) is withdrawn; the signed relaxation is described as the dual of (Mix⁺) (Remark 7.9(2)(ii)).
- F2: the title of Prop. 8.7. The gamma mixture is used only for b ≥ 0, and Prop. 7.5(a) for b ≤ 0.
- F3: attainment is explicitly not claimed for pieces with their own δ′ (Remark 7.8(b) and the paragraph after Theorem C).
- F4: Lemma A.1 says "Compare [Bor74, Theorem 2.2]" and has its own proof.
- F5: §9 says "none is certified". After Prop. 7.3: the lower semicontinuous regularization, and "a finite search does not
  certify (D1)".
- F6: the Fatou formulation and "right extensions" in Remark 8.10.
- F7: Remark 7.9(2)(iii) and §1.5(ii).
- F8: Remark 6.3(ii) now gives 0.99883251… for K = (−∞,10), recomputed by the script. The paragraph after Cor. 8.9 places
  truncations outside (Mix⁺), and Theorem D(c) says "or derivations from (LC) through right extensions".
- First-pass fixes:
  - A2-1: μ(A_δ) > 0 in Theorem 1.2 and for (1.3).
  - A2-2: the Dirac cases of Props 3.5 and 4.2.
  - A3-1: the cone equality via BN §6 and the cylinder lemma.
  - A8-1/A8-2: Remark 4.3 is restricted to monotone C² diffeomorphisms.

## Duty 2 — The 13 "Statements beyond the verified list" (blind check)

| # | Item | Verdict | What I checked |
|---|---|---|---|
| 1 | Lemma A.1 | VALID | The open ε-neighbourhoods satisfy tX^ε + (1−t)Y^ε ⊂ F_ε, the closed ε-neighbourhood of tX + (1−t)Y. Portmanteau for the closed F_ε and the relatively open X^ε, Y^ε. The limsup of the product is at least the product of the liminfs. F_ε decreases to tX+(1−t)Y. Inner regularity gives the Borel case. Diracs are included because the definition is the set inequality. |
| 2 | Thm 7.6(c), attainment | VALID | Tightness in K (portmanteau) gives the homeomorphism onto the image, and LC(K) = {ρ({0,c}) = 0} is a Borel subset of L̄C. All masses are ≤ 1. Prokhorov applies on the compact metrizable L̄C. Since g_k ≤ p_κ ≤ 1 a.e., Helly's theorem and dominated convergence on the bounded J give total-variation convergence. The weak limit λ₀ satisfies 0 ≤ λ₀ ≤ ν_κ, and ∫ρ({0,c}) w ≤ ν_κ({0,c}) = 0. Λ(ρ) = ρ([b,c])^δ is usc, and limsup ∫Λ dw_k ≤ ∫Λ dw. λ₀({b}) = 0 gives λ_{0,k}([b,c]) → λ₀([b,c]), and there are no atoms at c. |
| 3 | Lemmas 2.5, 2.6 | VALID | See Duty 1: the junction at u₁, the exclusion of exponential pieces, and the converse. |
| 4 | Remark 7.8(b) | VALID | b′ = s + (δ/δ′)(b−s). The set (s, s+δ(b−s)) lies in 𝓑_b, and its relative δ′-core is exactly [b′, t). x* = δb + (1−δ)s = δ′b′ + (1−δ′)s, and x* ≥ δb since s ≥ 0. Lemma 2.5 with T(s) = 1 gives T(δb) ≥ T(x*) ≥ T(b′)^{δ′}. Equality forces T(b′) = 0 or log T affine on [s, b′], and then Lemma 2.6. The cases δ′ ≥ δ and δb ≤ s < b are also correct. |
| 5 | Remark 7.9(2)(ii), (iii) | VALID | The choice λ = γ1_{(y,b)} with 0 < γ ≤ inf_{(y,b)} p (positive by continuity) gives B′ ∈ 𝓑_b; the converse is Lemma 3.4. Signed relaxation: ∫h dμ ≤ 1 − val holds for bounded h under the stated constraints (layer-cake for the nondecreasing density; h ≤ 1 and h ≤ 0 on [b,β) for λ₀), and f = 1 − h gives (D1)–(D3). (iii): the normalized restrictions of ν_κ to the components are log-concave; a component of A is its own relative core; the bound obtained is exactly ν_κ(A). |
| 6 | Remark 8.10 | VALID | ∫ρ((x,c)) w ≤ Zκ^{1/κ}(c−x)^{1/κ}. Divide by c − x and apply Fatou (1/κ − 1 > 0). If c is interior to the support of ρ, ρ has a positive continuous density at c. Split the pieces at c: the pieces in [c, β̃) and λ₀ on [c, β̃) contribute exactly 1 − Z, so val = Z·val₀ + 1 − Z. The transferred bound is 1 − val₀. The contradiction uses χ_κ(Zt)/Z ≤ χ_κ(t) (Lemma 2.1(c)) and Thm 7.6(b). |
| 7 | Prop. 8.4 with x_m ∈ [α,β] | VALID | x_m = α is allowed (the increasing part is then empty). min(p,c) is nondecreasing on J. ψ_c′ = (1−cv^{m+1})^{−(m+2)/(m+1)} is positive and increasing, so V_c is convex. Z_c < ∞, since c\|K_c\| ≤ 1, or by linear growth when c = 0. The formula for c = p(b) is correct. |
| 8 | Example 8.6 | VALID | By hand: Z = 111/11, G(b) = 9000/10001, φ₋₁(G(b)) = 900000/901001. The script's exact arithmetic reproduces μ(J) = 1001/10001, ∫(p−p(b))₊ = 1111/11102220111 and the margin 366739335600/3334370474077037 = 1.0998757…·10⁻⁴. |
| 9 | Prop. 3.5, Def. 3.6 as worded | VALID | See Duty 1. The tools that Def. 3.6 excludes are at the cited places: the transfer and bathtub comparisons in [DT] §4, and the rearrangement in BN §5 (Lemma 5.3 there). |
| 10 | Prop. 4.2, details | VALID | See Duty 1: K₀ ⊂ K′, closure via Lemma 2.3(d), K̃ with Q = [−½,½]^m. |
| 11 | Cube example; Remark 5.2(i) | VALID | See Duty 1. |
| 12 | Lemma 2.2(b), Lemma 2.3(d) | VALID | P(Z) is compact and contained in tX + (1−t)Y, and (P_#μ)(P(Z)) ≥ μ(Z). For 2.3(d): y_k ∈ int C, the endpoint form in cl C, and ∂C is a null set. |
| 13 | Remark 6.3(i), closed form | VALID | G(0) = R/(1+R), Z(s) = e^{−s}(1/s+R), ν_s([0,R)) = Rs/(1+Rs), W(ds) = e^{−s}(1+Rs)ds/(1+R). The substitution Rs = (t−1)/2 and ∫₁^∞ e^{−zt}√(t²−1) dt = K₁(z)/z (DLMF 10.32.8 with ν = 1) give e^{1/(2R)}K₁(1/(2R))/(2(1+R)). At R = 5 this is 0.9075152… < 10/11 = φ₋₁(5/6). |

## Duty 3 — Citations and bibliographic data

Sources were downloaded to `/tmp/dl_audit2_lit` only. Bibliographic data were checked against DOI registration metadata.

- **[BN].** The quote in §1.2 matches `data/pdf/P051_bobkov.txt` ll. 24–40 verbatim, including "opposit" and "[15]" = NSV.
  - Locators are correct: p. 57 (endpoint form, universal measurability), pp. 57–58 (δ ∈ {0,1}), Theorem 1.1 (p. 55; same
    hypotheses as the paper's Theorem 1.2, including μ(A_δ) > 0), (1.4), Lemma 3.1 and pp. 59–60, Lemma 3.3 (p. 61), Lemma
    4.2 (p. 63), (4.6)–(4.7) (p. 64), §6 (pp. 70–72).
  - The Zapiski title has no article ("with fixed parameter"); the bibliography uses it, as it should. Data confirmed: Zap.
    Nauchn. Sem. POMI 351 (2007) 54–78, and J. Math. Sci. 152 (2008) no. 6, 826–839.
- **[NSV].** The §1 Proposition, the Remark after it (endpoint intervals), the Claim (only the inclusion ⊂ is proved) and
  the Remark at the end of §1 are as cited. The published title (Algebra i Analiz 14:2 (2002), 214–234, from the journal's
  online archive) matches the bibliography up to "zeros/zeroes". The translation data match BN's reference list.
- **[FGu].** Title and DCG 31 (2004) no. 2, 327–335 are confirmed; the publisher's abstract is consistent. Theorem 2, as
  restated in Fradelizi 2009 (arXiv:0807.0080, §4, "Theorem [FG]") and as quoted verbatim by hostile audit B, has Φ a
  *convex usc function on P(K), the set of all probabilities supported in K*. The paper's paraphrase instead says "Ψ a
  convex upper semicontinuous function on P_h". P_h, a set of log-concave measures under a constraint, is not convex, so
  the hypothesis is misstated. It is harmless for the application, since Ψ = −∫f dρ is affine and usc on all probability
  measures on C. → **R2.** The remaining content (n = 1, s = 0; Diracs with h(x) ≥ 0, or log-affine laws on a segment with
  ∫h dρ = 0) is correct.
- **[Fra].** Theorem 1 is (K_κ) in dilation form.
  - p. 6 says that Bobkov and Nazarov obtained it "simultaneously and independently", which supports "independently".
  - The equality example after Theorem 1 is s-affine on its support, which supports "identified the extremal measures".
  - "Bounded support for s > 0" is in the remarks after Theorem 1.
  - EJP 14 (2009) no. 71, 2068–2090 confirmed.
- **[Bor74], [Bor75].** Borell's description in Lemma 2.2(a) is as restated in Fradelizi 2009 ("Theorem [Bor2]") and in
  Bobkov–Melbourne arXiv v1 (Theorem 2.2 there, credited to [Bor1]), and as in BN Lemma 3.1 / pp. 59–60. Data confirmed:
  Ark. Mat. 12 (1974) 239–252, and Period. Math. Hungar. 6 (1975) no. 2, 111–136. I could not inspect Borell 1974
  *Theorem 2.2* itself, because the journal's hosting sites block automated access. It is cited only as "Compare" for Lemma
  A.1, which has a complete proof (Duty 2, item 1), so nothing depends on it.
- **[BM].** arXiv:1405.2961 exists only as v1. There the cylinder identity is Lemma 5.3, in enlargement form, as the paper
  says. I could not check the published numbering "Lemma A.3" (hosting site blocked). Hostile audit A quotes the published
  text and its Lemmas A.2/A.3, consistent with arXiv Lemmas 5.2/5.3. The paper gives both numberings. Probab. Surv. 13
  (2016) 57–88 confirmed.
- **[Bob07].** EJP 12 (2007) paper 39, 1072–1100 confirmed. I could not re-read Theorem 4.1 and the remark after it
  (hosting site blocked); hostile audit B read them in full.
- **[LS], [Tsu], [Kla].** Data confirmed: RSA 4 (1993) 359–412; AGMS 9 (2021) no. 1, 219–253; Mem. AMS 249 (2017) no. 1180.
- **[DT].** The entry is "Curated by Paata Ivanisvili", and the title matches the companion source. Every cited number
  (Lemmas 2.1, 2.2, 2.4, 3.1–3.3; Props 4.4, 5.1, 8.1 Steps 1–2, 8.2; Theorem 1.2) exists in the compiled companion paper,
  and its content is as used.

## Duty 4 — Novelty

The novelty claims are consistent with both hostile audits; O2 suggests one wording change.
- *What the paper claims.* Novelty is claimed only as "new as far as we can tell", for Theorem B (marked elementary),
  Theorem C, Theorem D(b),(c) and "the duality of Section 7". Theorem A(a) is credited to [BM], NSV's Claim and [DT].
  Theorem A(b) and Theorem D(a) are called elementary consequences of known facts. The known ingredients of Theorem C are
  listed (Fradelizi's s-affine extremals and bounded support, BN §6), and the gamma-mixture form of the Lomax law is called
  classical.
- *Hostile audit A.* A1 known; A2 and A4 partly known; A3 new as far as we can tell.
- *Hostile audit B.* Theorem 3.3 is new with known ingredients. Lemma T, Props 5.3–5.5 and Lemma 5.6 are new and elementary.
  The duality is "standard weak duality; the formulation is new". Hence O2.

## Duty 5 — Numerics

- `code/check_values.py` runs single-threaded in 0.27 s. Its output is identical to `code/check_values_output.txt`, and every
  value quoted in §9.1 matches:
  - √2(π+2)/8 = 0.9089137578…;
  - Remark 6.3(i): the Bessel form equals quadrature for R ∈ {2,3,4,5,10,30,100,1000}; R = 2 gives 0.8018794… > 0.8, and
    R = 5 gives 0.9075152235…;
  - Remark 6.3(ii): 0.9988325094… against 900000/901001 = 0.9988890134…, a difference of −5.65·10⁻⁵;
  - Example 8.6 in exact arithmetic;
  - the example after Prop. 8.7: 0.663358 vs 0.662252;
  - the bound 0.6036.
- **Independent spot-check of §9(ii)** (own code in `/tmp/dl_audit2_spot`). Closed forms in x on the affine pieces; nested
  quadrature in (s, V) for 0 < c < p(b). Configuration: the only one where both endpoint levels fail, (ε,a,b,δ,h) =
  (3, 0.03, 0.1, 0.01, 10), with m = 1 and K = (−1000, 10). The target φ₋₁(G(b)) is 0.9994301345…

  | level | margin val(c) − target | paper |
  |---|---|---|
  | c = 0 | −5.4390·10⁻⁶ | −5.44·10⁻⁶ |
  | c = p(b) | −6.7207·10⁻⁶ | −6.72·10⁻⁶ |
  | c/p(b) = 0.5, 0.75, 0.9, 0.97, 0.995 | +2.894, +2.934, +2.949, +2.951, +2.926 (·10⁻⁵) | "up to +2.95·10⁻⁵" |

  Consistency checks: the nested code with c = 0 reproduces the closed-form val(0) exactly, and c = 10⁻⁹p(b) gives
  −5.4357·10⁻⁶. A first run with an unsplit inner quadrature gave a spurious value at c = 10⁻⁹p(b); all reported values come
  from the split version. This is evidence only, as the paper says.
- The script's labels do not match the compiled paper (O4).

## Duty 6 — Build

- Three pdflatex passes in a scratch copy: exit 0. The third pass has no warning, no undefined reference or citation, and no
  overfull or underfull box. The only warning in pass 2, "Label(s) may have changed", is gone in pass 3.
- The `pdftotext -layout` text of the rebuilt PDF is identical to that of the committed PDF, which has 21 pages. The binary
  files differ only in dates and IDs.
- Metadata: correct title; Author "Curated by Paata Ivanisvili"; empty Creator and Producer. The author line is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The acknowledgment subsection contains only the prescribed one-sentence acknowledgment, verbatim as required, directly
  before `thebibliography`. No other company, lab, product or agent name occurs in `main.tex`, the PDF text, `STATUS.md` or
  `code/`.

## Duty 7 — Writing quality

The paper is written in precise, plain mathematical English. Notation is consistent, and each result is stated with its exact
scope. Hedges are used where they are needed: "as far as we can tell", "essentially forces", "If these numbers are accurate",
"none is certified". §1.5 and Remark 7.9(3) state clearly what the results do not exclude. The abstract matches the theorems.
I found no overclaiming beyond R1 and R3. Optional polish: O1–O3.

## Required changes (exact replacement text)

**R1 (attainment is not proved for n-dimensional pieces).** Remark 7.8(c) reduces n-dimensional pieces to (b), and (b) ends
with "We do not claim attainment (part (c)) for this extended class." Two sentences say more than that.

(a) `main.tex` l. 606, the last sentence of Corollary 7.7. Replace
> By Remark~\ref{rem:extensions}(c), the same holds for certificates whose pieces are $n$-dimensional log-concave measures on convex subsets of $C_n$, applied to the cylinder set $A$.

by
> By Remark~\ref{rem:extensions}(c), no certificate whose pieces are $n$-dimensional log-concave measures on convex subsets of $C_n$, applied to the cylinder set $A$, reaches \textup{(BG$_{1/n}$)} either; for this class we do not claim attainment.

(b) `main.tex` l. 148, the paragraph after Theorem C. Replace
> Remark~\ref{rem:extensions} adds pieces that use their own parameter $\delta'$ (without the attainment statement) and $n$-dimensional pieces for cylinder sets, and

by
> Remark~\ref{rem:extensions} adds pieces that use their own parameter $\delta'$ and $n$-dimensional pieces for cylinder sets (in both cases without the attainment statement), and

**R2 (hypothesis of [FGu, Theorem 2]).** `main.tex` l. 542, in the italic statement of the cited theorem. Replace
> and $\Psi$ a convex upper semicontinuous function on $P_h$ \textup{(}weak topology\textup{)}.

by
> and $\Psi$ a convex upper semicontinuous function on the set of all Borel probability measures on $C$ \textup{(}weak topology\textup{)}.

No change to the proof is needed: there Ψ(ρ) = −∫f dρ is affine and usc on all probability measures on C.

**R3 (truncations are not certificate results; F8).** `main.tex` l. 774. Replace
> Certificates of other forms reach \eqref{BG} when the density is nondecreasing on the gap (Proposition~\ref{prop:gap-jensen}(a)), when $\mu$ is log-concave (Remark~\ref{rem:class}(c)), and for the class of Lemma~\ref{lem:T}; through Lemma~\ref{lem:truncation}, also for all right truncations of these measures.

by
> Certificates of other forms reach \eqref{BG} when the density is nondecreasing on the gap (Proposition~\ref{prop:gap-jensen}(a)), when $\mu$ is log-concave (Remark~\ref{rem:class}(c)), and for the class of Lemma~\ref{lem:T}. For all right truncations of these measures, \eqref{BG} follows through Lemma~\ref{lem:truncation} from the untruncated measure; this derivation is not a \Mixp\ certificate for the truncation (see the paragraph after Corollary~\ref{cor:halfline}).

Each quoted "current" text of R1–R3, O1 and O2 occurs exactly once in `main.tex`, at the lines given. I applied all six
replacements to a scratch copy (`/tmp/dl_audit2_build_r`). Three pdflatex passes are clean: no warning, no overfull or
underfull box, no undefined reference, and still 21 pages.

## Optional changes

- **O1.** `main.tex` l. 772. Replace "whose only analytic input on the gaps is \eqref{LC} (for pieces of $\mu$ or of right
  extensions of normalized restrictions of $\mu$), together with the elementary steps of \OneD." by "whose only analytic
  inputs on the gaps are \eqref{LC} (for pieces of $\mu$ or of right extensions of normalized restrictions of $\mu$) and
  the elementary bound of Lemma~\ref{lem:facts}(b), together with the elementary steps of \OneD." Def. 3.6 already includes
  Lemma 3.4(b), so this only clarifies.
- **O2.** §1.6, l. 177. Replace "and the duality of Section~\ref{sec:certificates} are new as far as we can tell" by "and
  the certificate formulation of Section~\ref{sec:certificates}, with its weak duality (the duality argument itself is
  standard), are new as far as we can tell". This matches hostile audit B.
- **O3.** Theorem 1.1. NSV §1 proves (LC) for closed sets and measures with a log-concave density. For arbitrary Borel sets
  and lower-dimensional μ, add "[BN, Theorem~1.1 with $\kappa=0$]" to the attribution.
- **O4.** `code/check_values.py`: change the section labels "Remark 6.4(i)/(ii)" to "Remark 6.3(i)/(ii)" and the comment
  "formula (6.3)" to "formula (6.2)", then regenerate `code/check_values_output.txt`.
- **O5.** `STATUS.md`, References. [FGu] Theorem 2 has now been checked against its restatement in Fradelizi 2009, §4 (with
  R2). The [Fra] attributions have been checked in full text. Three locators remain uninspected by this auditor, because the
  hosting sites block automated access: [BM] "Lemma A.3" (published numbering), [Bor74] Theorem 2.2 and [Bob07] Theorem
  4.1. If they cannot be checked by hand, cite [BM] primarily as Lemma 5.3 of arXiv:1405.2961v1.

**Final verdict: PASS WITH MINOR REVISIONS** (required R1–R3; optional O1–O5).

## Re-review (round 1)

**Status: COMPLETE** (2026-12-07, 20:27–20:40 UTC). Checked files: `main.tex` md5 d363057a89469acc5eb4055bff4d6b26,
`main.pdf` md5 ffb9216c236d117a2eec3fe37a07f0cd (21 pp.), and the pre-round source `/tmp/dl_before_rev.tex` md5
726572534a34a98a71691c7f4a83aa7e. All three match the request.

**Scope.** I ran a word diff of the pre-round source against `main.tex`. Sixteen source lines changed (51, 148, 154, 155, 171,
177, 433, 503, 542, 606, 721, 748, 756, 772, 774, 813), the number of lines is the same, and nothing else changed. I checked
only this inserted text. No number changed, so I did not re-run the script.

**Inserted text.**
- My R1(a) (Cor. 7.7, l. 606), R1(b) (after Theorem C, l. 148) and R2 (statement of [FGu, Theorem 2], l. 542) are in
  verbatim. So are my optional O1 (l. 772) and O2 (§1.6, l. 177).
- Auditor 1's sentence in place of my R3 (l. 774) makes the same correction, and I accept it. It says "follows from (LC)"
  although the nondecreasing-density case uses only Lemma 3.4(b). That is the paper's usual sense (with the elementary steps,
  compare l. 756), and in that case the truncated measure is covered directly by Proposition 7.5(a). No change needed.
- Remark 6.3, last sentence (l. 503): correct. Example 8.6 is example (ii) (same K and V, b = δ = 1/100) and gives a (Mix⁺)
  certificate. Corollary 8.9(ii) with ε = 1, a = 1/100, R = 10 is the derivation through a right extension, and is correctly
  said not to be a (Mix⁺) certificate for that measure. This is now consistent with l. 756 and l. 774 (F8).
- The label "numerically" (Theorem D(c), Example 8.6, Corollary 8.9(ii), l. 774) is accurate. These failures rest on
  numerical integration, or on a numerical value of K₁ (Remark 6.3, Section 9). The exact rational value of the certificate in
  Example 8.6 is rightly left unlabelled.
- §1.5, last sentence (l. 171): accurate. By Theorems B and C, no derivation in the classes reaches (K_κ) for 0<κ<1, in
  particular (1.3) for n ≥ 2. The earlier claim that a positive answer must use "one of these mechanisms" is gone.
- Theorem D(b) (l. 154): G(−2) = 1 − ½·⅓ = 5/6, and φ₋₁(5/6) = (0.6 + 0.5)⁻¹ = 10/11 for δ = ½. This agrees with
  Proposition 6.2 (l. 473). (G is first defined in §3.2, l. 300, as is (BG) itself. Optional: write $\mu([-2,\infty))$.)
- Auditor 1's optional changes at l. 148 (first sentence), 433, 756 and 813 are correct. The guaranteed part of the relative
  cores is the one used in the proof of Lemma 3.4(a) (l. 318). Lemma 2.2(b) gives the log-concavity of affine images. The
  certificates behind Corollary 8.9 may contain a monotone part, so "(LC) and the elementary monotone bound" is right. Item 5
  of §10 matches Remark 7.9(2)(ii).
- **Abstract (l. 51): not correct as applied.** "and, for $\kappa>0$, answer it negatively within the precisely defined
  classes" includes κ = 1. There, Remark 7.8(a) (l. 614) shows that the (Mix⁺) certificate λ_inc = μ|_J, λ_0 = μ|_{[b,1)}
  reaches (BG) with equality. Theorem C is stated only for 0<κ<1, and the abstract itself says "For $0<\kappa<1$ … no
  certificate reaches the sharp bound". Theorem B covers 0<κ≤1, so for (Cyl), (Lin), (Push) and (Mix⁺) together the negative
  answer holds exactly for 0<κ<1. "The precisely defined classes" correctly leaves out the informal (1D+) (Remark 3.8(d)).
  Fix: replace "for $\kappa>0$" by "for $0<\kappa<1$". A test compile with this change in `/tmp/dl_audit2_rr1_fix` was clean
  (three passes, no warnings or boxes, 21 pp.).

**Build.** Three `pdflatex` passes in the fresh directory `/tmp/dl_audit2_rr1`, each with exit code 0. `main.log` has no line
matching Warning, Overfull, Underfull or undefined. The output has 21 pages and 484 682 bytes, the same size as the committed
file.

**PDF matches source.** The `pdftotext -layout` outputs of the rebuilt and committed PDFs are identical. The two files differ
in 68 bytes, all inside /CreationDate, /ModDate and the trailer /ID.

**Metadata, author line, acknowledgment.** The title is unchanged. Author is "Curated by Paata Ivanisvili"; Creator and
Producer are empty; there are 21 pages. The diff touches neither `\hypersetup` (l. 5) nor
`\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 45). The acknowledgment subsection is unchanged: one sentence,
directly before `\begin{thebibliography}`. The inserted text contains no company names.

**Re-review verdict: one remaining change. In the abstract (l. 51), replace "for $\kappa>0$, answer it negatively" with "for $0<\kappa<1$, answer it negatively". Everything else passes.**

## Re-review (round 2)

**Status: COMPLETE** (2026-12-07, 20:34–20:38 UTC). Checked files: `main.tex` md5 cdf69155c2b34a497ac3c6a865dbeadd and
`main.pdf` md5 2f09aecbbaf9b194b729a0ad4c303c1d (21 pp.). The pre-round source `/tmp/dl_before_r2.tex` (md5
d363057a89469acc5eb4055bff4d6b26) is the source I re-reviewed in round 1.

- **Diff.** The only change is in the abstract (l. 51): "$\kappa>0$," became "$0<\kappa<1$,". Every other line is identical,
  and the new `main.tex` is byte-identical to my test compile of this fix (`/tmp/dl_audit2_rr1_fix`).
- **Build.** Three `pdflatex` passes in the fresh directory `/tmp/dl_audit2_rr2`, each with exit code 0. `main.log` has no line
  matching Warning, Overfull, Underfull or undefined. The output has 21 pages and 484 570 bytes.
- **PDF matches source.** The `pdftotext -layout` outputs of the rebuilt and committed PDFs are identical. The files have the
  same length and differ in 66 bytes, all inside /CreationDate, /ModDate and the trailer /ID.
- **Metadata.** Unchanged: title, Author "Curated by Paata Ivanisvili", empty Creator and Producer, 21 pages. The
  `\hypersetup` (l. 5) and `\author` (l. 45) lines are unchanged, and the acknowledgment is unchanged directly before
  `\begin{thebibliography}`.

**Re-review verdict (round 2): PASS.**
