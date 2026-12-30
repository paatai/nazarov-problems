Curated by Paata Ivanisvili

# INTEGRATION — target `dilation-needles-forced` (problem N105; 29 December 2026, PT)

Contents: (a) proposed fields for `problems.yaml`; (b) line for `catalog/openness/D_convex.md`; (c) files changed or created; (d) what was not done; (e) memo for a panel of independent readers.

## (a) Proposed fields for `problems.yaml`, entry N105

The status is not changed here (`progress: partial`, `result: partial`); a new panel may decide after the memo in (e).

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the sharp dilation inequality of Bobkov and Nazarov follows from the density of A (at least 1 − δ) on the initial pieces of the segments [x,T(x)] of one transference plan T from the normalized restriction of μ to C onto μ, in dimension one from the increasing map and in every dimension n ≥ 2 from Monge''s map for the cost |x−y| (all κ-concave probability measures μ, κ ≤ 1, and all Borel sets C; no smoothness, no first moment). So the literal question has a positive answer in every dimension. For n ≥ 2, however, the proof is a localization argument along the transport rays of this map, the method with which the source contrasts transference plans: the rays are the needles of Klartag, who stated the inequality on manifolds with these needles in 2017 (following a suggestion of Bobkov), and Tsuji derived it from them in 2021. New as far as we can tell is the statement about one map; it comes from our theorem in dimension one. For the Knothe map and the Brenier map the same information does not suffice: there are counterexamples with the uniform measure on a cube for every n ≥ 2, every δ in (0,1) and every κ ≤ 1/n. Which segments suffice: a closed family of segments that start in C gives the sharp bound if and only if μ outside C is a superposition of measures on these segments (needles, which may cross) and of a rest, with a total cost of at most 1 minus the bound; in the strictly convex extremal cases every sufficient family contains, up to closure, all needles of localization. This is about the information that suffices and not about proofs: every proof of the inequality shows that such superpositions exist, and a proof that never mentions needles is not excluded. Open: for n ≥ 2 a proof by a transference plan that does not use a decomposition into needles, or a theorem that excludes such a proof. The paper (version 5) contains all these results; the paper audit of its new Section 13 is pending.'
```

`short_title` (complete new field):

```yaml
  short_title: 'Sharp dilation inequality for κ-concave measures from one transport map: the increasing map for n = 1, Monge''s map (by needles) for n ≥ 2; the Knothe and Brenier maps carry too little information; a duality describes which segments suffice'
```

`status_refs` (complete new field; the first three entries are the present ones, the last two are new):

```yaml
  status_refs:
  - label: S. G. Bobkov, Electron. J. Probab. 12 (2007), 1072–1100; weaker dilation inequalities for κ-concave measures by the Knothe map
    url: https://doi.org/10.1214/EJP.v12-440
    locator: Theorem 4.1, p. 1080
  - label: B. Klartag, Mem. Amer. Math. Soc. 249 (2017), no. 1180; needle decomposition from L¹ optimal transport, and the sharp inequality on manifolds stated with these needles
    url: https://doi.org/10.1090/memo/1180
    locator: Theorem 1.4; Section 5.3, inequality (2)
  - label: H. Tsuji, Anal. Geom. Metr. Spaces 9 (2021), 219–253; sharp dilation inequalities on weighted Riemannian manifolds by needles
    url: https://doi.org/10.1515/agms-2020-0128
    locator: Section 1; Remark 4.2
  - label: H. G. Kellerer, Z. Wahrsch. Verw. Gebiete 67 (1984), 399–432; duality theorems for marginal problems, the known type of duality behind the criterion
    url: https://doi.org/10.1007/BF00532047
  - label: R. Aharoni, R. Holzman, M. Krivelevich, R. Meshulam, Discrete Comput. Geom. 27 (2002), 585–602; fractional covering number = matching number, a duality of the same type
    url: https://doi.org/10.1007/s00454-001-0088-x
    locator: Section 2
```

Other fields: `target: dilation-needles-forced` (the older targets are named on the sheet); `papers: [dilation-transport]` unchanged; new keywords: "needles", "linear programming duality".

## (b) Line for `catalog/openness/D_convex.md`, block P051-Q2

> - 2026-12-29: literature status unchanged (STILL OPEN); own result, stays partial until new readers decide. A criterion for the segments whose information suffices: a closed family of segments that start in C gives the sharp bound for all A if and only if it carries a superposition of needles, possibly crossing, of small enough cost (duality; true for every Borel probability measure). In the strictly convex extremal pairs, for every n ≥ 2 and κ ≤ 1/n, every sufficient family or plan contains, up to closure, all needles of localization. This does not exclude a proof without needles. Credits added: Kellerer 1984; Aharoni–Holzman–Krivelevich–Meshulam 2002; Artstein-Avidan–Slomka 2015 (dualities of the same type). Open: for n ≥ 2 a proof by a transference plan that does not use a decomposition into needles, or a theorem that excludes it. Sheet N105, `targets/dilation-needles-forced/AUDIT.md`, `paper/dilation-transport` version 5, Section 13.

## (c) Files changed or created

| File | What |
|---|---|
| `targets/dilation-needles-forced/AUDIT.md` | new |
| `targets/dilation-needles-forced/INTEGRATION.md` | new (this file) |
| `targets/dilation-needles-forced/code_integrator/check_section13.py`, `check_section13_output.txt` | new; numerical tests of the additions of the integrator, evidence only |
| `paper/dilation-transport/main.tex`, `main.pdf` | version 5, 49 pages |
| `paper/dilation-transport/STATUS.md` | rewritten for version 5 (final since 29 December 2026, 17:41 PT: two independent paper audits) |
| `paper/dilation-transport/STATUS_v4.md` | new; copy of the STATUS.md of version 4 |
| `paper/dilation-transport/REVISIONS.md` | last section: version 5 |
| `problems/N105-a-transport-proof-of-the-sharp-dilation-inequali/problem.tex`, `problem.pdf` | first lines; new part "Which segments suffice" with Theorems 4 and 5; "What remains open"; audit records; three references |

Not touched: `constructor_A.md`, `audit_hostile_A.md`, `blind_*`, `problems.yaml`, the catalog and all other files.

## (d) What was not done, and open points

*Note of 30 December 2026, 12:24 PT.* Parts (a), (b) and (e) were written before the paper audits. Where they say "the strictly convex extremal cases" or "pairs", they mean the three classes (E₊), (E₀), (E₋) of Theorem 13.4; these are not all such pairs. "The needles of localization" means the parts of these needles outside C. Outside these classes the needles need not be forced: there are extremal pairs without strict convexity in which they are not forced (Remark 13.19), and others in which they are (`paper/dilation-transport/AUDIT_v5_1.md`, issue 4). The sheet, `problems.yaml` and `catalog/openness/D_convex.md` have the exact wording.

1. The two paper audits of Section 13 were finished on 29 December 2026 (see `paper/dilation-transport/STATUS.md`). Before them three things had only one check besides that of the integrator, or were completed by the integrator: Theorem 13.1 for measures without a density, Proposition 13.17 (needles that must cross), Proposition 13.18. Both paper auditors have checked these three as well (table "Checked by" in `STATUS.md`).
2. Kellerer's paper was not opened in full text; the summary on the publisher's page and its use in *Fractional planks* (Section 2, Corollary 2.18 of Kellerer) were read. All other new references were opened in full text.
3. The server of the Zapiski (pdmi.ras.ru) did not answer; the source was read in the PDF of the published text on Bobkov's page (pp. 54–78).
4. Not in the paper: a sufficient *map* that avoids extremal needles when strict convexity fails (E3 of the hostile audit; Remark 13.19 has a family of segments), and the example which shows that the closure in 𝓕_γ is needed for unbounded K (7.2 of the blind reconstruction). They are side remarks.
5. No new literature search was made. The sweeps of 29 December 2026 (`catalog/recheck/sweep_2026_12_29/`, `sweep_2026_12_29_older/`) found nothing for N105.

## (e) Memo for a panel of independent readers (N105)

This memo takes no side. Its writer took no part in the proofs, in the two checks or in the panel of 22 December 2026.

**1. What the source asks.** S. G. Bobkov, F. L. Nazarov, Zap. Nauchn. Sem. POMI 351 (2007), 54–78; no arXiv version; read in the published text. Theorem 1.1 there is the sharp inequality (1.5), μ(A) ≥ (δμ(A_δ)^κ + 1 − δ)^{1/κ} for κ-concave probability measures μ. The introduction goes on (p. 56, after known results by localization):

> "Using a transportation argument, somewhat weaker forms of (1.2)–(1.3) and (1.5), including suitable functional formulations, similar to (1.6), were derived in [1–2]. The transport approach, interesting in itself, goes back to the work of H. Knothe [12] about certain generalizations of the Brunn–Minkowski inequality. J. Bourgain [5] developed it to study large deviations of polynomials over high-dimensional convex bodies. As it turned out, basic ideas in this approach may properly be adapted to the full range in the hierarchy of convex measures and allow one to involve general functionals rather than polynomials, only.
>
> It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma and with some modifications involve the arguments, proposed in [15] for the log-concave case in dimension one."

This is a remark on a method; (1.5) itself is a theorem. "Suitable" and "by virtue of" are not explained. In [1–2] (Bobkov 2003, 2007) a map T transports the normalized restriction μ_C to μ, and one uses the density of A on the segments [x,T(x)].

**2. What is proved now** (numbers of `paper/dilation-transport`, version 5).
- *n = 1:* yes, by the increasing map, without localization (Theorem 1.2).
- *Every n:* yes, by Monge's map (Theorem 1.7). For n ≥ 2 the proof cuts μ into measures on the transport rays, Klartag's needles, and uses n = 1 on each. For the Knothe and the Brenier map the same information does not suffice (Theorem 1.5).
- *New:* a closed family of segments suffices if and only if it carries a superposition of needles, possibly crossing, of small enough cost (Theorem 13.1; for plans with closed sets A: Corollary 13.2). In strictly convex extremal pairs, for all n ≥ 2 and κ ≤ 1/n, every sufficient plan contains all needles of localization (Theorem 13.4).
- *Not proved:* a proof for n ≥ 2 without needles; a theorem that there is none.

**3. The strongest argument for "answered".** The sentence asks whether suitable plans reach the sharp inequality, "even in dimension one". In dimension one they do, without localization. In every dimension one classical plan, fixed by μ and C alone, does it from the density of A along its segments, the kind of information that [1–2] use (there on the whole segments, here on all their initial pieces). How one proves that a plan is suitable is not a part of the sentence. The new theorems show that the needles are not the fault of this plan or of its proof: the segments of every plan that suffices carry needles which prove the bound for closed sets A, and in the extremal pairs these are the needles of localization.

**4. The strongest argument against.** The source sets two methods against each other: "Instead, here we apply the … localization lemma". For n ≥ 2 the only known proof that a plan suffices is localization, and in substance this route was known (Klartag 2017, Tsuji 2021); if C ⊂ A_δ, the plan contributes only the decomposition. The panel of 22 December 2026 asked for a proof without needles or a theorem that excludes it. The new theorems are neither. Theorem 13.1 is linear programming duality: a certificate by needles exists for every true bound, whatever the proof is, so it says nothing about how a proof must work. For some sufficient plans the needles must cross (Proposition 13.17), so such a plan does not decompose μ in the usual sense. That the needles are forced is proved only for the exact constant and for three classes of special pairs, in which the Knothe, Brenier and Monge maps coincide (Theorem 13.4, Remark 13.20). A proof for n ≥ 2 by estimates along a plan, as in [1–2], is not known and not excluded; with the density on whole segments only, which is what [1–2] use, the sharp bound is false, for Monge's map too (Remark 11.6(b)).

**5. Readings of "a proof by a plan that is not a decomposition into needles"** (after Section 13.3 of the hostile audit)

| Reading | State |
|---|---|
| a sufficient plan whose segments carry no superposition of needles of the right cost | does not exist (Theorem 13.1) |
| a sufficient plan that avoids needles of localization, strictly convex extremal pair | does not exist (Theorem 13.4) |
| a sufficient plan for which some needles have to cross | exists (Proposition 13.17) |
| a proof that does not use a decomposition into needles | n = 1: exists (Theorem 1.2); n ≥ 2: open |

**6. Questions.** Which reading does the passage support? If "solved in the literal sense": which words must stand next to the label? If "partial": is the last line of the table, for n ≥ 2, the exact missing statement?
