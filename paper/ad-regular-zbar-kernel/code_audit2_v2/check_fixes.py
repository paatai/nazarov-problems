#!/usr/bin/env python3
"""Paper audit 2 (version 2), N053: check that every OLD text of the required fixes
occurs exactly once in main.tex, apply all fixes to a scratch copy under /tmp, build it
with pdflatex (three passes) and record the result in check_fixes.txt.
main.tex itself is never modified."""
import os, re, shutil, subprocess, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'main.tex')
OUT = os.path.join(HERE, 'check_fixes.txt')
TMP = '/tmp/n053_audit2_v2_fixcheck'

FIXES = [
    ('R1 abstract',
     r"both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, and to graph-directed sets. For the whole span we obtain them for Moran sets whose sequence of patterns has a periodic sequence in its orbit closure,",
     r"both when the pieces are uniformly separated and when they touch under a uniform strong open set condition, provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line, and to graph-directed sets. For the whole span we obtain them for uniformly separated Moran sets whose sequence of patterns has a periodic sequence in its orbit closure,"),
    ('R2 open problem 2',
     r"Theorems~\ref{thm:E} and \ref{thm:F} concern $K$ (and $\bar K$).",
     r"Theorems~\ref{thm:E} and \ref{thm:F} concern $K$ (and $\bar K$). Their proofs apply to every admissible twisted kernel (Section~\ref{sec:moran}); since every kernel in $\cK$ is odd, they give the conclusions for every $k\in\cK\setminus\{0\}$ when all linear parts $L^a_j$ are $\pm\mathrm{id}$, and the problem concerns patterns with other linear parts."),
    ('R3a open problem 3',
     r"Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; we do not know whether the open set condition alone suffices, as Schief's theorem gives for a single set \cite{Sch94}.",
     r"Theorem~\ref{thm:G} assumes the strong form of the graph-directed open set condition; since $\Gamma$ is strongly connected, the open set condition alone implies it, by Wang's extension \cite{Wan97} of Schief's theorem \cite{Sch94} (intersecting the open sets with a large disc $B$ with $S_e(B)\subset B$ for all $e$ makes them bounded), so Theorem~\ref{thm:G} holds under the graph-directed open set condition."),
    ('R3b bibliography',
     r"\bibitem{Wal82} P. Walters, \emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.",
     "\\bibitem{Wal82} P. Walters, \\emph{An Introduction to Ergodic Theory}, Graduate Texts in Mathematics~79, Springer, New York, 1982.\n\n"
     "\\bibitem{Wan97} J. Wang, \\emph{The open set conditions for graph directed self-similar sets}, Random Comput. Dynam. \\textbf{5} (1997), no.~4, 283--305."),
    ('R4a verification, first item',
     r"\item \emph{Full independent reconstruction and audit:} Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line;",
     r"\item \emph{Full independent reconstruction and audit:} the unboundedness in Theorem~\ref{thm:E}, including the fact that no uniformly separated Moran set lies in a line (the pure unrectifiability in Theorem~\ref{thm:E} is proved by Lemma~\ref{lem:touchpu}, see the next item, and its divergence almost everywhere is discussed in the last item);"),
    ('R4b verification, last item',
     r"the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}); it was pointed out by the second blind reconstruction of the third pass, and its proof combines lemmas of version~1 that were checked. It is marked~\flagged.",
     r"the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}) and in Theorem~\ref{thm:E}. Both were pointed out by the second blind reconstruction of the third pass. The first combines lemmas of version~1 that were checked, and is marked~\flagged; the second combines the transport argument of Lemma~\ref{lem:morandich}, which the blind reconstruction gave under the assumption of boundedness but which does not use it, with the reconstructed proof that $B<\infty$ is impossible."),
]

OPTIONAL = [
    ('S1 Theorem G, Step 2 (optional)',
     r"In Lemma~\ref{lem:touchlivsic}(c), the blocks of the past, read from its far end, form a Markov chain, and each is special with probability at least $p_*$ given the earlier ones.",
     r"In Lemma~\ref{lem:touchlivsic}(c), by the Markov property each aligned block of the past is special with probability at least $p_*$ given the edges at all deeper levels; so the tail bound for $s_0$ holds under the stationary measure, and, conditionally on the vertex at time $0$, after division by $\min_v\pi_v$. Accordingly, $S_0$ in Lemma~\ref{lem:touchlivsic}(d) is chosen with $\eps(S_0)<\min_v\pi_v/2$."),
    ('S2 mark for Theorem E divergence (optional)',
     r"In particular, if $B=\infty$ then $T^*_k1=\infty$ $\mu_\omega$-almost everywhere.",
     r"In particular, if $B=\infty$ then $T^*_k1=\infty$ $\mu_\omega$-almost everywhere~\flagged."),
    ('S3 state the admissible-kernel strengthening (optional)',
     r"we prove Theorem~\ref{thm:E} separately, since its proof is simpler and was checked more thoroughly.",
     r"we prove Theorem~\ref{thm:E} separately, since its proof is simpler and was checked more thoroughly. Both proofs give $T^*_k1=\infty$ almost everywhere for every admissible twisted kernel $k$ (Section~\ref{sec:moran}); so when all linear parts $L^a_j$ are $\pm\mathrm{id}$, the conclusions hold for every $k\in\cK\setminus\{0\}$."),
    ('S4 qualify the first sentence of the abstract (optional)',
     r"We show that self-similar sets and Moran sets of finitely many patterns give no such example.",
     r"We show that self-similar sets with the open set condition and Moran sets of finitely many patterns, under the separation conditions below, give no such example."),
]


def md5(path):
    return hashlib.md5(open(path, 'rb').read()).hexdigest()


def main():
    tex = open(SRC, encoding='utf-8').read()
    lines = [f'source: {os.path.abspath(SRC)}  md5 {md5(SRC)}']
    ok = True
    for name, old, new in FIXES + OPTIONAL:
        c = tex.count(old)
        lines.append(f'{name}: OLD occurs {c} time(s); NEW occurs {tex.count(new)} time(s) before patching')
        ok &= (c == 1)
    lines.append('all OLD texts unique: ' + str(ok))

    patched = tex
    for name, old, new in FIXES:
        patched = patched.replace(old, new, 1)
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    with open(os.path.join(TMP, 'main.tex'), 'w', encoding='utf-8') as f:
        f.write(patched)
    codes = []
    for _ in range(3):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=TMP, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        codes.append(r.returncode)
    log = open(os.path.join(TMP, 'main.log'), encoding='latin-1').read()
    undefined = re.findall(r'(?:Reference|Citation) `[^\']+\' .*undefined', log)
    overfull = re.findall(r'Overfull \\[hv]box \([^)]*\)[^\n]*', log)
    info = subprocess.run(['pdfinfo', os.path.join(TMP, 'main.pdf')], stdout=subprocess.PIPE,
                          text=True).stdout
    pages = re.search(r'Pages:\s+(\d+)', info)
    lines.append(f'patched build (required fixes R1-R4 applied) in {TMP}: pdflatex exit codes {codes}')
    lines.append(f'undefined references/citations: {len(undefined)} {undefined[:5]}')
    lines.append(f'overfull boxes: {len(overfull)}')
    lines.extend('  ' + o for o in overfull)
    lines.append(f'pages: {pages.group(1) if pages else "?"}')
    lines.append(f'main.tex unchanged after run: md5 {md5(SRC)}')
    open(OUT, 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
