# Paper audit 1, version 13 — `paper/reflectionless-products/` (N060)

Curated by Paata Ivanisvili

Auditor: paper auditor 1 (v13), 2026-12-11, 13:25–13:37 UTC. Audited: version 13, commit 48f0bdeb, `main.tex` md5
1ef5d4ad3c891f6309a519d8cd2c7e5f, `main.pdf` md5 820b069b8eb02a461f5ac2abb949a41e, 139 pp. I compared it with version 12 (FINAL, commit
3d74d214) through `git diff 3d74d214 48f0bdeb -- paper/reflectionless-products/main.tex`. Sources: `targets/ROLES.md`; the top section of
`STATUS.md`; `targets/reflectionless-products/audit_hostile_O.md` (fixes F1–F6); `blind_reconstruction_O.md`; `blind_statements_O.md`;
constructor O, §3 (O.2); and the coordinator's verdict "fifteenth pass" at the end of `AUDIT.md`. Not opened: `AUDIT_paper_2_v13.md` and
`code_audit2_v13/`. Scratch files are in `code_audit1_v13/`. No git write command was run.

## Verdict: PASS WITH FIXES

There is no mathematical error in Section 20, and I found no stale or overclaiming sentence about (H1-loc). The build is clean and
reproduces the committed PDF byte for byte. There is one required fix, R1, about marker precision. It has two parts, R1a and R1b. The
converse bound in Proposition 20.2(b), together with the "only if" half of its "iff", was checked by the hostile audit only. The
blind's R2 (`blind_statements_O.md`) is one-directional: "one-sided empty intervals give (H1-loc)". The verdict describes the two-pass
content of O.2 + O.4 in the same one-directional way. Yet §1.13 says that Proposition 20.2 was "confirmed by both checks", and the
converse carries no marker. In v10, an inaccurate two-pass list in §1.13 was likewise a required fix.

## 1. Required fix R1 (exact; each old string occurs exactly once in `main.tex`)

I checked the counts with `str.count` in `code_audit1_v13/apply_fixes.py`. I built the file with R1 applied in a fresh `/tmp`
directory, with four passes: 0 errors, 0 warnings, no undefined references, no `??`, 0 overfull/underfull boxes, 139 pages (fixed
`main.tex` md5 144be811f2aba4a4f2356983237f47d5, fixed PDF md5 c952a52faabdcc6573fba96d762fc2ec).

**R1a** (Proposition 20.2(b), statement)
- old: `and, for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,`
- new: `and, \onepass\ for every open interval $I'$ whose distance to $\R\setminus I$ is $d>0$,`

**R1b** (§1.13, "Results added in version 13")
- old: `So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided}, Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete} and Proposition~\ref{prop:edgewall} were checked by the audit only,`
- new: `So Lemmas~\ref{lem:atomid} and~\ref{lem:riemannline}, Proposition~\ref{prop:onesided} except the converse bound in (b), Theorems~\ref{thm:onesidedgap} and~\ref{thm:H1interior} and Corollary~\ref{cor:H1compact} were confirmed by both checks. Lemma~\ref{lem:semidiscrete}, Proposition~\ref{prop:edgewall} and the converse bound in Proposition~\ref{prop:onesided}(b) were checked by the audit only,`

The rest of the R1b sentence is unchanged: "…; the proof of Theorem 20.6 given here uses them, but the reconstruction proved Theorem 20.6
without them, so it carries no marker." That sentence stays correct, because Theorem 20.6 does not use the converse. Nothing else uses
the converse either: Theorem 20.8 uses only (c), and (c) uses only the first inequality of (b). So no other marker changes.

## 2. (a) Proofs (all re-derived line by line against Section 19 and the verified record)

- **Lemma 20.1.** I checked the set identities for p′ on both sides of p, including the null sets [p′,p) and (p,p′]. Lemma 19.2(ii)
  supplies one good p′, and the X/Z quantities are constant on the punctured isolating neighbourhood (Theorem IP*), so no limit is
  needed. The pairs x = p (resp. y = p) split off correctly: X⁻ = X + wL and X⁺ = X + wR. Then w(L − R) = Z(p) − Z(p+) =
  −w(W^Ω(p) − c). The identity W_ν = W^Ω + ∫_Ω k(p − τ) dν follows from (eq:WOmega) and k(0) = 0. Correct.
  The sentence after the lemma, that (a) of Cor. `cor:atomsH1free` now follows, is correct: by Lemma 19.1(a) every atom lies inside a
  good window.
- **Proposition 20.2.** The window choice through s₁, s₂ ∈ S (the blind's R2) makes F2 moot. It gives u₁ > 0 and u₂ < m_Ω, so the proof
  of Theorem 19.12 applies with this δ (F5).
  - (a) Correct.
  - (b), first inequality. The atom/non-atom split is correct, with I ⊂ (a,b) and ν_na ≤ C_* m₁ on (a′,b′) ⊃ I, and
    L + R ≤ 2 min + M.
  - (b), converse (writer's Q4). For p ∈ I′ ⊂ I, the parts of L(p) and R(p) from Ω∖I are each ≤ d^{−β}ν(Ω), and the atom–I pairs
    give ≤ E(I). So the converse inequality holds.
  - (b), "iff". The "if" direction is the first inequality applied on I ∩ (a′,b′), with Σ_p w_p M ≤ Mν(Ω). The "only if" direction is
    the converse with I = (x−r,x+r) ∩ (a′,b′) and I′ = (x−r′,x+r′). **The iff is correct.**
  - (c). This is the blind's R2. The E_p are disjoint. For s ∈ E_p, κw_p R(p) ≤ ∫_{E_p} ∫_{(s,b]}(y−s)^{−β} dν ds. Tonelli then gives
    ≤ (b−a)^{1−β}ν(Ω)/(κ(1−β)) on each side, hence the stated factor 2. Correct.
- **Lemma 20.3.** M(0) = κ_β L, M′ = A^{−(1+β)/β} E Y^{−1−β} ≥ 1 by Jensen, and log κ_β = β^{−1} log(1−β) < −1. Correct; this is the
  blind's Lemma 0(a).
- **Lemma 20.4.** At the index of max D > 0 we have s ≠ s₀ and a ≤ q*_s < ρ_s ≤ b, so f_s(ρ) ≥ c ≥ f_s(q*) by Prop. 19.5(a). Order
  and monotonicity give a strict reverse inequality, a contradiction. Entries below a (in (i)), resp. above b (in (ii)), are never at
  the extremal index. Correct.
- **Lemma 20.5.**
  - Setting: J ⊂ (u₁ − 2m_n, u₂ + 2m_n) ⊂ 𝒰 for large n, with cells on both sides.
  - (a) Helly and strict convexity give existence and uniqueness a.e. (F3 applied).
  - (b) Splitting J is possible, since W ≥ w_j ≥ 2m_n ≥ 4h_k. The sandwich 𝔍(R̂) ≤ 𝔍(R_k) ≤ 𝔍(R̃_k) → 𝔍(R̂) holds. The chain
    𝒫_k⁰ → 𝒫_{n,k} keeps the J-cells and has at least 3 cells, so Theorem 19.9 applies. ε(2h_k) is taken over 𝒰, and
    f_eq ≤ C_* on K_eq. So μ_J(T) ≤ C_*|T|, which extends to all sets by outer regularity.
  - (c) The cusp argument at x_R uses the Lipschitz bound 2C_*(b−a)^{1−β}/(1−β) on V_β * μ_J. Blocks with equal values are split.
  - (d) The KKT conditions hold.
- **Theorem 20.6.**
  - Step 1 (bathtub): μ_J − μ* changes sign once, at t₀ ≥ y₁. This gives ȳ ∈ [y₁ + W/2C_*, y₂ − W/2C_*] and, with κ_β < ½, the
    chain x_L < y₁ < ζ_L < ȳ < ζ_R < y₂ < x_R.
  - Step 2: the bracket identity is exact. On the right I used the bathtub with Lemma 20.3 (t = u, L = W/C_*), on the left Jensen
    with ȳ < ζ_R.
  - Step 3: the translation keeps the force inequalities, because W^Ω is monotone and x_σ ∈ (a,b] (resp. [a,b)). Lemma 20.4(i)/(ii)
    then gives a gap > κ_β W/C_*.
  - Step 4: e ≤ κ_β W/C_*. One side recurs along a subsequence. O_η is relatively open, so the portmanteau theorem applies. The
    case p + e > b is excluded by ν((b′+δ,b]) > 0, and the mirror case by ν((a,a′−δ)) > 0. Correct.
  - The paragraph after the theorem, on one side only and both sides open, is accurate.
- **Remark 20.7** matches the blind's R3, Steps 1–4: the pinned minimizer q(ζ), the K_N comparison, 0 ≤ q(ζ₂) − q(ζ₁) ≤ ζ₂ − ζ₁,
  λ ≤ C_* m₁ via K equal cells and Lemma 19.11(d), and the compressions. (Wording: ρ′ is defined in Step 3; see O1.)
- **Theorem 20.8.** The same Ω, δ and C_* feed Theorem 20.6 and Prop. 20.2(c). Correct.
- **Corollary 20.9.** A′ is closed (by IP*, no atom is a limit of atoms). Off A′, Prop. FE applies to compact K ⊂ ℝ∖A′. Points of
  A′ ∖ E_ν lie in (inf S, sup S). A Lebesgue number bounds the far pairs by ℓ^{−β}ν(K)². Both the "iff" and the "in particular" are
  correct.
- **Proposition 20.10.** T*(i) on (−∞, x) with x ∉ A gives W_ν(x−) ≥ c. W_ν is strictly decreasing left of S, and W^Ω ≥ W_ν on
  [a,x). The Hölder bound gives P(t) − P(x−1) ≥ c₀d − m_Ω d^{1−β}/(1−β) > 0 for d > M₀. Strict convexity on [a,α] then gives a
  decreasing P. Correct.
- **Remark 20.11** describes O.10 accurately: conditional, a sketch, not examined as a proof, not used.

## 3. (b) Markers, and the writer's four questions

The paper's markers are: † on Lemmas 20.4 and 20.5, Remark 20.7 and Proposition 20.10; ‡ on the ℝ^d sentence after Cor. 20.9; no
marker on Lemmas 20.1 and 20.3, Proposition 20.2, Theorems 20.6 and 20.8 and Cor. 20.9. These agree with the verdict (single pass:
O.3, O.5 as stated, O.9; two passes: O.1, O.2 + O.4, O.6, O.7, O.8), with one exception, the converse in 20.2(b), fixed by R1.

- **Q1.** Lemma 20.3 needs no marker: the hostile audit re-checked it in full, and the blind proved it (Lemma 0(a)). Lemma 20.4 needs
  † as stated: entries outside [a,b] were checked by hostile audits N and O only, and the blind's (1c) is the K_N case. Theorem 20.6
  needs no marker: its statement was confirmed by both checks, and the blind's proof avoids Lemmas 20.4 and 20.5. This is the v12
  convention, as for Theorem 19.9 (printed proof by one check, other route in a † remark), and §1.13 states it explicitly.
  Consistent with the legend.
- **Q2.** Keep the † on Cor. `cor:atomsH1free`. One marker covers (a)–(c), and the new sentence after Lemma 20.1 records that (a) now
  follows from unmarked results. This is the same treatment as Prop. WI (†, with its good-window case declared two-pass). It is an
  under-claim, not an overclaim.
- **Q3.** The abstract's "the local integrability condition holds away from the hyperplanes that bound the support" is true. It is
  implied by Cor. 20.9, since E_ν ⊂ {inf S, sup S}. With "…and so does the local integrability condition near a bounding hyperplane at
  which weighted hyperplanes accumulate" as the open part, the abstract neither overclaims nor misstates. Acceptable.
- **Q4.** The iff is correct (§2). Its converse half is audit-only, hence R1.

## 4. (c) Consistency

I grepped for "remains open", "is open", "non-periodic", "we know no argument", "do not know whether" and "(H1-loc)" (41
occurrences on 22 source lines, all read). (H1-loc) is stated as open only at a finite end of the support lying in A′: in §1.9, §1.10, §1.12, Remark
`rem:gaplawopen`, the start of Section 18, after Cor. 19.14, Remark 20.11, and the start of Section 21 with its (H1-loc) paragraph.
"It does not decide (H1) for non-periodic measures" (§1.12) is historical and is followed by the v13 sentence. N060 remains PARTIAL,
and the full description is said to be open throughout. Line 325 ("whether it excludes any k-reflectionless measure is open") is still
true (optional O4). The numbering in the PDF runs 20.1–20.11 as listed; Section 20 is on pp. 120–126 and Section 21 starts on p. 126.

## 5. (d) Formalities

The title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment line are byte-identical to v12.
The acknowledgment sentence prescribed in `targets/ROLES.md` occurs exactly once, and it is the only place where company or product
names appear. All 30 `\href`s go to https://doi.org; there are no other URLs and no e-mail addresses. `pdfinfo` gives Author
"Curated by Paata Ivanisvili".

## 6. (e) Build

I built in a fresh `/tmp/refl_v13_audit1_build_132530/` from `git show 48f0bdeb:…/main.tex` (md5 1ef5d4ad…), with four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` on 2 cores.
All passes exited 0. The log has 0 errors; its only "warning" match is the package name `infwarerr`. There are no undefined or
multiply defined references, no `??` in `pdftotext`, and 0 overfull/underfull boxes. The PDF has 139 pages, and its md5
820b069b8eb02a461f5ac2abb949a41e is identical to the committed `main.pdf`.

## 7. Optional suggestions (not required; each old string occurs exactly once, checked in `check_optional.py`)

- **O1** (Remark 20.7). old `The configurations $\rho$ and $\rho'$ of Step~2 of the proof above` → new
  `The configurations $\rho$ and $\rho'$ of Steps~2 and~3 of the proof above` (ρ′ is defined in Step 3).
- **O2** (§1.13). The audit itself calls F3 cosmetic; the coordinator listed it among the required fixes. old
  `Its required fixes concern a clause and the choice of a parameter in the write-up's proof that one side of each atom suffices, which the proof of Proposition~\ref{prop:onesided} given here avoids, and the uniqueness of the representation in the proof of Lemma~\ref{lem:semidiscrete}(c);`
  → new `Its required fixes concern a clause and the choice of a parameter in the write-up's proof that one side of each atom suffices, which the proof of Proposition~\ref{prop:onesided} given here avoids; a cosmetic fix concerns the uniqueness of the representation in the proof of Lemma~\ref{lem:semidiscrete}(c);`
- **O3** (Lemma 20.1, strict reading). The blind's R1 proved the conclusions ("In particular…") by another route, not the identities
  for X^±_Ω, which the audit checked. The verdict lists the "atom identities" O.1 as two-pass, and the identities are used only inside
  the lemma's own proof, so I do not require a change. If the writer wants the strict form: old
  `Then $X_\Omega^-(p)=Z_\Omega(p)$, $X_\Omega^+(p)=Z_\Omega(p+)$, $wL(p)=Z_\Omega(p)-X_\Omega(p)$ and $wR(p)=Z_\Omega(p+)-X_\Omega(p)$. In particular,`
  → new `Then \onepass\ $X_\Omega^-(p)=Z_\Omega(p)$, $X_\Omega^+(p)=Z_\Omega(p+)$, $wL(p)=Z_\Omega(p)-X_\Omega(p)$ and $wR(p)=Z_\Omega(p+)-X_\Omega(p)$. In particular,`
  This would need a §1.13 clause saying that the conclusions were proved by the reconstruction without these identities.
- **O4** (line 325). old `and whether it excludes any $k$-reflectionless measure is open (\S\ref{subsec:problems})` → new
  `and whether it excludes any $k$-reflectionless measure is open (\S\ref{subsec:problems}); by Corollary~\ref{cor:H1compact}, it can exclude only measures for which a finite end of the support is an accumulation point of atoms`

STATUS: complete.

## Confirmation of revision 1

**PASS.** Checked 2026-12-11, 13:38–13:40 UTC. Revision 1 is commit 9c18cb4b: `main.tex` md5 c942d9e940f65881d2b9a9d24d8ebb3a and `main.pdf` md5
3ea6a707fa7ce40fe4e42ff64150a53a (139 pages), both equal to the files in the commit. The other auditor's report was not opened. No
git write command was run.

- **The three changes, and nothing else.** I applied R1a, R1b and the other auditor's §1.9 replacement, verbatim, to the v13
  `main.tex` (md5 1ef5d4ad…). The result is byte-identical to the revision-1 `main.tex` (`code_audit1_v13/confirm_rev1.py`). Each old
  string occurred exactly once in v13 and occurs nowhere in revision 1; each new string occurs exactly once.
- **R1a, R1b.** Both are applied as I specified them. The PDF shows "and, (†) for every open interval I′ …" in Proposition 20.2(b).
  In §1.13 it shows "Proposition 20.2 except the converse bound in (b)" among the two-pass statements and "the converse bound in
  Proposition 20.2(b)" among the audit-only ones.
- **§1.9 replacement (other auditor).** It is correct, and it removes a stale v12 sentence that my first report missed. The new
  sentence reads: "By Theorem 20.8 and Corollary 20.9, (H1) can fail only near a finite end of the support that lies in A′; whether it
  can fail there is open (§21.1)." This is exactly what Corollary 20.9 gives, since E_ν = A′ ∩ {inf S, sup S}. It also holds in that
  subsection's setting, where ν ≠ 0 may be a single atom: a single atom satisfies (H1) trivially, since k(0) = 0.
- **No stale sentence remains.** A new sentence-by-sentence sweep of revision 1 (`code_audit1_v13/stale_sweep.py`) looked for
  "open", "do not know", "we know no" or "not decide" together with (H1), (H1-loc), A′, "non-periodic" or "accumulation point". It
  found 22 sentences. All are consistent with Theorem 20.8 and Corollary 20.9, or they are historical, or they concern other
  questions.
- **Clean build.** I built in a fresh `/tmp/refl_v13r1_audit1_build_133812/` from `git show 9c18cb4b:…/main.tex`, with four passes of
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` on 2 cores.
  All passes exited 0. The log has 0 errors; its only "warning" match is the package name `infwarerr`. There are no undefined or
  multiply defined references, no `??` in `pdftotext`, and 0 overfull/underfull boxes. The PDF has 139 pages, `pdfinfo` gives Author
  "Curated by Paata Ivanisvili", and the md5 3ea6a707fa7ce40fe4e42ff64150a53a is identical to the committed `main.pdf`. Title,
  author line, `pdfauthor` and the acknowledgment are unchanged, since revision 1 differs from v13 only in the three replacements.
