"""Paper audit 2: check that every required fix has an old string occurring exactly once in main.tex, apply all fixes to a
scratch copy under /tmp/audit2_fixtest, and write the fix list (fixes_audit2.txt, markdown) for AUDIT_paper_2.md.
main.tex itself is only read.  Output: check_fixes_audit2.txt."""
import os, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("R1", "Section 5.1 (Exact tilings: Trotter's theorems), quotation from Trotter's concluding remarks. The quotation is not verbatim: Trotter wrote \"elementary result\", not \"argument\", and \"bounded open subset S of R^1 ... touches the boundary of S\" (checked on the author's scanned copy of the article, Section 4). The 1D result is the mechanism of Lerner's rising-sun proof, not of the level-set lemma (layer cake).",
     r"who tried to extend the elementary argument that every bounded open subset of $\R^1$ can be tiled by closed intervals each of which touches the boundary''. That one-dimensional argument is the rising sun argument behind Lemma~\ref{lem:levelset} and $(\FPL_{1,1})$.",
     r"who tried to extend the elementary result that every bounded open subset $S$ of $\R^1$ can be tiled by closed intervals each of which touches the boundary of $S$''. That one-dimensional result is the mechanism of the rising sun proof of Lerner's inequality and of $(\FPL_{1,1})$."),
    ("R2a", "Section 1.3, paragraph after Theorem B. Trotter's Section 4 mentions no maximal or level-set inequality, and Section 5.1 itself says we do not know which inequality Bennett and Sharpley had in mind; \"it is the motivation of\" is therefore not supported by the checked source.",
     r"is known in substance: it is the motivation of a tiling problem of Bennett and Sharpley, as recorded by Trotter \cite[\S4]{Tr85}.",
     r"is elementary and known in substance; exact boundary-touching tilings are the subject of a tiling problem of Bennett and Sharpley, recorded by Trotter \cite[\S4]{Tr85}."),
    ("R2b", "Section 1.4 (credits), same point.",
     r"is known in substance (the Bennett--Sharpley problem as recorded in \cite[\S4]{Tr85})",
     r"is elementary and known in substance (exact boundary-touching tilings are the Bennett--Sharpley problem recorded in \cite[\S4]{Tr85})"),
    ("R3", "Section 1.2, last sentence. As written it contradicts the same subsection (for n = 1, 2 the centered inequality gives bounds uniform in lambda, explicit for n = 1 by [IZ], [PL]) and [IZ, Section 1] (centered inequality in every dimension for p close to 1, with a constant through B(n)).",
     r"As far as we know, no lower bound for $\eps^*_\cube(n,p,1)$ or $\eps^*_\ball(n,p,1)$ independent of $n$, and no quantitative bound as $\lambda\to0$, was known.",
     r"As far as we know, no lower bound for $\eps^*_\cube(n,p,1)$ or $\eps^*_\ball(n,p,1)$ independent of $n$ was known, and no quantitative bound as $\lambda\to0$ other than those given by the centered inequality (known for $n=1,2$ \cite{Zb}, with explicit constants for $n=1$ \cite{IZ,PL}, and in every dimension for $p$ close to $1$ \cite[\S1]{IZ})."),
    ("R4", "Section 8, Remark (thresholds, rem:thresholds), last sentence. This is the observation of Ivanisvili and Zbarsky [IZ, Section 1] (repeated in [Zb, Section 1] and credited to [IZ] in [PL]): compare M_0 with the uncentered operator and use the IJN bound. It must be credited.",
     r"For $\lambda=0$ and $p$ close to $1$ it gives the centered inequality whenever $1+\frac1{(p-1)B(n)}>2^{np}$.",
     r"For $\lambda=0$ it gives the centered inequality whenever $1+\frac1{(p-1)B(n)}>2^{np}$, that is, for $p$ close to $1$; this observation is due to Ivanisvili and Zbarsky \cite[\S1]{IZ} (see also \cite{Zb})."),
    ("R5", "Section 8 (Question (b)), last sentence: same credit, and \"known only\" is a literature claim that needs \"as far as we know\".",
     r"which is known only for $p$ close to $1$ (Remark~\ref{rem:thresholds})",
     r"which, as far as we know, is known only for $p$ close to $1$ \cite[\S1]{IZ} (Remark~\ref{rem:thresholds})"),
    ("R6", "Section 1.2, Fueredi-Loeb bounds. [FL] could not be checked (publisher blocks access); the statement is verbatim in [IJN, Section 4.2]. Safe wording:",
     r"and $(1.001)^n\le B(n)\le5^n$ for every symmetric body \cite{FL}.",
     r"and $(1.001)^n\le B(n)\le5^n$ for every symmetric body (\cite{FL}, as stated in \cite[\S4.2]{IJN})."),
    ("R7a", "Locator [Le10, Section 4] (four places). Lerner 2010 could not be checked (only the abstract is accessible); the attribution of the one-dimensional bound and of the rising-sun argument to Lerner is confirmed by [IJN, Section 1 and Section 4.1], but the section number is not. Drop the locator (skip R7a-d if someone confirms Section 4 from the article). Section 1.2:",
     r"For $n=1$, Lerner \cite[\S4]{Le10} proved",
     r"For $n=1$, Lerner \cite{Le10} proved"),
    ("R7b", "Section 1.4 (credits):",
     r"it is the mechanism of \cite[\S4]{Le10} and \cite[\S2]{IJN}",
     r"it is the mechanism of \cite{Le10} and \cite[\S2]{IJN}"),
    ("R7c", "Section 2, sentence introducing the level-set lemma:",
     r"level-set mechanism of Lerner \cite[\S4]{Le10} and of",
     r"level-set mechanism of Lerner \cite{Le10} and of"),
    ("R7d", "Proof of Theorem A:",
     r"is Lerner's bound \cite[\S4]{Le10} together with",
     r"is Lerner's bound \cite{Le10} together with"),
    ("R8", "Section 4, sentence after the proof of Theorem B. (FPL_C) is defined for voxel sets only, and the level sets {Mf>t} are not voxel sets; the proof applies (FPL_C) exactly to the dyadic outer approximations V_j of the level sets of f in C_c^+ at levels t with null boundary. State that precisely:",
     r"Only the sets $\{Mf>t\}$ and their dyadic outer approximations are used, so $(\FPL_C)$ for those sets suffices.",
     r"Only the voxel sets $V_j$, the dyadic outer approximations of the level sets $\{Mf>t\}$ with $f\in C_c^+$ and $|\partial\{Mf>t\}|=0$, enter the proof, so $(\FPL_C)$ for these voxel sets suffices."),
    ("R9", "Section 5.2, last sentence. Trotter proves non-tileability for his specific sets; nothing shows that the obstruction needs these ratios.",
     r"The obstruction in Trotter's examples needs extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side.",
     r"Trotter's examples use extreme ratios of scales, about $1:100:20000$ for hole, gap and outer side; we do not know whether milder ratios can also obstruct exact tilings."),
    ("R10", "Section 6, after the proof of Theorem C(c). Cross-polytope growth is a heuristic (as the same paragraph says two sentences later), so it must not be asserted first:",
     r"The indicator $E$ of the cross-polytope $\{\|x\|_1\le1\}$ also grows exponentially for cubes:",
     r"The indicator $E$ of the cross-polytope $\{\|x\|_1\le1\}$ appears to grow exponentially for cubes as well (heuristic):"),
    ("R11", "Section 5.4 (Local versus global). Only three levels were computed, numerically; \"holds there\" generalizes to all t:",
     r"So the level-set inequality with $C=1$ holds there even locally, although",
     r"So, at these three levels, the level-set inequality with $C=1$ holds even locally (numerically), although"),
    ("R12", "Section 1.4 (credits). Make clear that the constant-1 restricted inequality is conditional:",
     r"The restricted inequality $|\{M_\cube\one_E>t\}|\ge|E|/t$ (constant $1$) was not found in the literature.",
     r"The restricted inequality $|\{M_\cube\one_E>t\}|\ge|E|/t$ (constant $1$), which Theorem~\ref{thmB}(iii) gives under $(\FPL_{n,1})$, was not found in the literature."),
    ("R13", "Section 5.3, text before Table 1. The hostile LP/MILP runs (rerun_fpl, fpl_adversarial, fpl_deep, trotter_test) import the original write-up's fpl_lp_nd.tau; only verify_partitions.py has its own cube enumeration and MILP. So there are two codes plus an independent exact verifier, not three independent codes:",
     r"Three independent sets of computations, with different codes, are summarized in Table~\ref{tab:fpl}.",
     r"Three sets of computations are summarized in Table~\ref{tab:fpl}: the hostile audit ran the code of the original write-up on new sets and checked $7$ partitions with its own code, and the blind reconstruction used its own code."),
    ("R14", "Table 1, hostile row. verify_partitions.py recomputes the partitions (its own cube enumeration and 0/1 program) for 7 sets, 2 from the original tests (disc_R23.4_N48, 3d_ball_R4.6) and 5 hostile ones, and checks those in integers; it does not check the stored partitions of the original or hostile runs:",
     r"$7$ partitions, from the original and the hostile runs, checked in exact integer arithmetic",
     r"partitions of $7$ sets ($2$ original, $5$ hostile), recomputed with an independent enumeration of the admissible cubes, checked in exact integer arithmetic"),
]

out = []
src = open(TEX).read()
ok = True
for tag, where, old, new in FIXES:
    c_old, c_new = src.count(old), src.count(new)
    out.append(f"{tag}: old occurs {c_old}x, new occurs {c_new}x in main.tex")
    ok &= (c_old == 1 and c_new == 0)
fixed = src
for tag, where, old, new in FIXES:
    assert fixed.count(old) == 1, tag
    fixed = fixed.replace(old, new)
out.append("all old strings unique and new strings absent: " + str(ok))

work = "/tmp/audit2_fixtest"
shutil.rmtree(work, ignore_errors=True)
os.makedirs(work)
open(os.path.join(work, "main.tex"), "w").write(fixed)
for _ in range(3):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=work, capture_output=True, text=True)
log = open(os.path.join(work, "main.log"), errors="ignore").read()
warn = [l for l in log.splitlines() if ("Warning" in l or "undefined" in l.lower()) and "Font" not in l]
pages = [l for l in log.splitlines() if "Output written" in l]
out.append(f"scratch build with all fixes: exit {r.returncode}; {pages[-1] if pages else 'no output'}; warnings: {warn if warn else 'none'}")

md = []
for tag, where, old, new in FIXES:
    md.append(f"**{tag}.** {where}\n\nOld:\n```tex\n{old}\n```\nNew:\n```tex\n{new}\n```\n")
open(os.path.join(HERE, "fixes_audit2.txt"), "w").write("\n".join(md))
open(os.path.join(HERE, "check_fixes_audit2.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
