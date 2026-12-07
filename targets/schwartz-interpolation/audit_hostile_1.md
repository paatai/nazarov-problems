# Hostile audit 1 (architecture + literature) — schwartz-interpolation (N163 / P138-Q1)

Curated by Paata Ivanisvili. Auditor role: hostile auditor 1 with the literature-novelty duty (see `targets/ROLES.md`).
Version audited: `constructor_A.md` as committed in c3b7b8b ("schwartz-interpolation: constructor A (YES claimed, unaudited)"),
read in full together with `NOTE.md`. Sources checked: KNS arXiv TeX `data/src/P138/main.tex` (git-ignored copy) and the journal
version (J. Math. Phys. Anal. Geom. 21 (2025) 84–130); Cassese–Ramos arXiv:2503.15733v1 TeX source (in `/tmp`, not in the repo);
D. Vogt's survey "Operators between Fréchet spaces" (Wuppertal manuscript N_03b) and Vogt's paper "Interpolation of nuclear
operators and a splitting theorem for exact sequences of Fréchet spaces" (Wuppertal manuscript N_12); the abstract of
Meise–Vogt, *Einführung in die Funktionalanalysis* (Vieweg 1992), §30 "Ein Splittingsatz".

Status of this file: IN PROGRESS (saved incrementally).

Numbering: the task message and `NOTE.md` §6 number the claims C1–C8 (C7 = Theorem 5.2, C8 = Main Theorem); `constructor_A.md` §8
uses C1–C10 (C7 = Lemma 5.1, C8 = Theorem 5.2, C9 = Main Theorem). This report uses the NOTE/task numbering.

## 0. Scope
Audit of §1, §2 (Lemma 2.1, Prop. 2.2, Lemma 2.3, Thm 2.4, Prop. 2.5, Cor. 2.6 and the necessity remark), §5 as it feeds §2,
§6, §7; sanity check of the statements of Lemma A (§3), Lemma B (§4), Lemma 5.1 and Theorem 5.2 against their use; literature
novelty.

## L. Literature-novelty check (done 2026-12-07)

### L1. The question and the conjecture (exact sources)
- KNS question: A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, arXiv:2306.14013, published
  J. Math. Phys. Anal. Geom. 21 (2025), no. 1, 84–130 (doi:10.15407/mag21.01.04). The sentence "we do not know whether there
  exists a similar interpolation formula convergent in the topology of the Schwartz space" is present in arXiv v1 (`main.tex`
  lines 539–540) **and unchanged in the journal version** (after Corollary 2.2). Numbering in the journal version: Claim 1.7
  (= arXiv Claim 1), Theorem 1.8 (= arXiv Theorem 2), Corollaries 2.1, 2.2 (= arXiv Corollaries 1, 2). The norm typo in the
  definition of $\mathcal H_{s,p,q}$ is also unchanged in the journal version, so the NOTE's correction is still needed; I checked
  that the corrected norm (space weight $|x|^{2ps}$, frequency weight $|\xi|^{2qs}$) is the one forced by the sampling weights
  $(1+|\lambda|)^{(2s-1)p+1}$ (Riemann sums with gaps $\asymp|\lambda|^{1-p}$) and by the last display of KNS §6.1.
- Conjecture: G. Cassese, J. P. G. Ramos, *On the regularity of Fourier interpolation formulas*, arXiv:2503.15733 (v1, 19 Mar 2025;
  only version). Conjecture `conj:KNS-frame` (Conjecture 4.5 in the arXiv HTML numbering, stated in Remark 4.4): "Every
  $\mathfrak s$-frame for $\mathcal S$ induced by a pair of sequences as in Theorem 2 of [KNS] is a strong frame." Theorem 2 of KNS
  is about **separated** supercritical pairs, so the conjecture is exactly "X complemented in $E\cong\mathfrak s\oplus\mathfrak s$
  for separated pairs" (for separated pairs $|\lambda_n|\asymp|n|^{1/p}$, $|\mu_n|\asymp|n|^{1/q}$, so the Köthe space $E$ of the
  constructor equals $\mathfrak s(\mathbb Z)\oplus\mathfrak s(\mathbb Z)$ with the same topology). They write (§4, after the
  Fréchet-frame discussion): "While Conjecture … seems to be out of reach with our current methods". Their positive results:
  Thm 1.2 (perturbed Radchenko–Viazovska nodes, even functions), Thm 1.3 (even sequences with gaps $\le c|x|^{-D}$, $D>7/2$), both
  via sc-Fredholm perturbation arguments; Cor. 4.2 (absolutely convergent formula ⟺ range complemented in $\mathfrak s\oplus\mathfrak s$).
- The "false Fréchet-frame claim" is [FFS] = S. Pilipović, D. T. Stoeva, N. Teofanov, *Frames for Fréchet spaces*, Bull. Cl. Sci.
  Math. Nat. Sci. Math. 32 (2007) 69–84, Theorem 5.3 / Corollary 5.4 (as cited by CR). **The NOTE's "2005 paper" is a slip: CR's
  bibliography gives 2007.** The false implication, as reproduced by CR, is "(2) the range $\{(g_i(f))\}$ is nuclear and has (DN)
  and (Ω) ⟹ (3) the range is complemented in $\mathfrak s$", i.e. exactly the route listed as forbidden in NOTE §5.

### L2. Searches (all on 2026-12-07)
- OpenAlex `filter=cites:W4406677856` (KNS; the only OpenAlex record of KNS, found by title search): 29 citing works, all titles
  scanned; abstracts read for the 12 Fourier-uniqueness/interpolation ones. `filter=cites:W4415286868` (CR): 3 citing works
  (Lysen arXiv:2509.17600; Zhang–Yang arXiv:2608.12094 on the Leech-lattice auxiliary-function conjecture; Jensen–Pilod–Ramos
  arXiv:2611.17073 on discrete unique continuation). None addresses Schwartz-convergent formulas for general supercritical pairs.
- Semantic Scholar citations of arXiv:2306.14013: 29, same set plus 2504.02741, 2505.04286, 2608.10121, 2611.18418 (abstracts read;
  unrelated to the question).
- arXiv API (sorted by date, results since 2025-01-01 listed and scanned): `abs:"Fourier interpolation"` (41 total);
  `abs:"uniqueness pair" OR abs:"uniqueness pairs"` (109); `abs:supercritical AND abs:Fourier AND abs:uniqueness` (8);
  `abs:"interpolation formula" AND abs:Schwartz` (6; only CR since 2025); `abs:Kulikov AND abs:Nazarov AND abs:Sodin` (7);
  `abs:"Fourier uniqueness"` (15); `abs:"crystalline measures"` (16); `abs:complemented AND abs:frame AND abs:Schwartz` (0);
  Fréchet-frame searches (3; Pilipović–Stoeva 2017/2019, not about this question).
- Full-text greps (arXiv sources, in `/tmp`) of the closest works for "Cassese", "complemented", "Schwartz topology",
  "independent of $s$", "strong frame": Lysen arXiv:2509.17600 (critical/asymmetric pairs; cites CR only for perturbed RV pairs),
  Lysen arXiv:2605.03679 (discrete Hardy uncertainty principle: decay transfer for supercritical pairs), Lysen arXiv:2605.23079
  (discrete Pauli pairs), Berghaus–Bondarenko–Radchenko–Seip–Sun arXiv:2512.18677 (RV basis functions; not a Riesz basis in the
  KNS space), Bondarenko–Seip arXiv:2608.13468 (Fourier-invariant functions with dense zero sets; negative answer to a RV question),
  Jensen–Pilod–Ramos arXiv:2611.17073. No hit on the conjecture.
- D. Radchenko, *Fourier uniqueness pairs and interpolation formulas*, 9ECM proceedings (EMS Press, published 2026-10-14,
  doi:10.4171/9ecm/40, open access; read in `/tmp`): §4.1 discusses KNS and asks only the **critical** question ("is it a tight
  uniqueness pair, and is there a well-behaved interpolation formula?"); nothing on the supercritical Schwartz question.
- WebSearch (3 queries: KNS/CR conjecture 2026; "strong frame" Schwartz Fourier interpolation 2026; (DN)/splitting + Fourier
  interpolation): only KNS, CR, Lysen and a machine-generated review page of CR; nothing newer.

### L3. Verdict on novelty
**NEW AS FAR AS WE CAN TELL.** As of 2026-12-07 the KNS question (Q) for general supercritical pairs and the CR conjecture
"KNS-frame" are open in the literature: no paper proves or refutes them; the known positive cases are CR Thms 1.2–1.3 (dense or
perturbed even sequences), and RV-type arithmetic formulas in the critical case. I also found no prior use of the
(DN)/(Ω)-splitting + K-closedness mechanism for Fourier interpolation; CR explicitly discuss (DN)/(Ω) only to show that properties
of the range alone cannot decide complementedness, which the constructor does not use (see §A3 below). Caveat: novelty of the
*mechanism* is distinct from correctness; see the audit sections.
