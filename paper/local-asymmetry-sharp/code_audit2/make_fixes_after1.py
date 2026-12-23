"""Builds fixes_after1.diff: the fixes of paper audit 2 on top of main.tex + code_audit1/fixes.diff.  Works only in /tmp; checks unique anchors, compiles, and
tests the order of application (audit 1 inside the paper folder, then this patch at the repository root)."""
import hashlib, subprocess, pathlib, difflib, shutil, re
here = pathlib.Path(__file__).resolve().parent; paper = here.parent; rel = 'paper/local-asymmetry-sharp/main.tex'
md5 = lambda b: hashlib.md5(b).hexdigest()
assert md5((paper/'main.tex').read_bytes()) == '49ae6c610f3512c3ea1f46b71236440a'
p1 = (paper/'code_audit1'/'fixes.diff').read_bytes(); assert md5(p1) == '7f751f0928f465940e8196438271d4ac', md5(p1)
def fresh(name):
    r = pathlib.Path('/tmp/aud2')/name; shutil.rmtree(r, ignore_errors=True); (r/rel).parent.mkdir(parents=True); shutil.copy(paper/'main.tex', r/rel)
    subprocess.run(['patch', '-p1', '-s'], input=p1, cwd=(r/rel).parent, check=True); return r
base = fresh('after1_base'); t = (base/rel).read_text(); print('merged text md5', md5(t.encode()))
F = [
('m1', r'''Its order as a function of $c$ is not known.''',
       r'''Its order as a function of $c$ is not known. In particular, we do not answer the question in the title of \cite[\S7.2]{NPS}, at which scale quasi-symmetry breaks, that is, from which radii on the ratio is bounded from below by a positive constant. On the round sphere such a bound fails for certain radii $c_n/n$ with $c_n\to\infty$ \cite[Corollary~D]{Iv}.'''),
('m2', r'''Lecture abstracts of Logunov (for instance, ``Sign of Laplace eigenfunctions'', MIT PDE/Analysis Seminar, 16 April 2024) announce joint work with Nazarov and mention the question of the scale at which quasi-symmetry breaks down. We have not seen the work, and we do not know how it is related to Theorem~\ref{thm:C}.''',
       r'''Lecture abstracts of Logunov since 2022 (``Sign of eigenfunctions'', University of Zurich, 2 December 2022; ``Sign of Laplace eigenfunctions'', MIT PDE/Analysis Seminar, 16 April 2024) announce joint work in progress with Nazarov on the distribution of the sign, and the second one names the question of \cite{NPS} at which scale quasi-symmetry breaks down. We have not seen this work, and we do not know how it is related to Theorems~\ref{thm:A} and~\ref{thm:C}.'''),
('m3', r'''but it is not known whether such a factorization exists.''', r'''but, as far as we know, it is open whether such a factorization exists.'''),
('m3', r'''Our proofs avoid the question, and it remains open; its application''', r'''Our proofs avoid the question. As far as we know, it is open; its application'''),
('m4', r'''the half-plane $\{\Re G>0\}$ has to be replaced by a sector''', r'''the half-plane $\{\Re G>0\}$ is replaced by a sector'''),
('m6', r'''\osc_Eh=\sup_Eh-\inf_Eh$.''', r'''\osc_Eh=\sup_Eh-\inf_Eh$, and $\log^+t=\max\{\log t,0\}$ for $t\ge0$.'''),
('m7', r'''\item[(Q3)] Let $\Sigma\subset\C$ be open,''', r'''\item[(Q3)] \emph{Analytic properties} \cite[Ch.~II]{Ahl}. Let $\Sigma\subset\C$ be open,'''),
('m8', r'''companion paper, 2026, in this repository (\texttt{paper/quasisymmetry-scale}).''', r'''companion paper, 2026.'''),
('n1', r'''and bounded measurable coefficients, with a constant''', r'''and bounded measurable, uniformly elliptic coefficients, with a constant'''),
('n2', r'''Together with the examples of \cite{Iv}, this determines''', r'''Here and below $\log^2x=(\log x)^2$. Together with the examples of \cite{Iv}, this determines'''),
]
new = t
for i, o, n in F: assert t.count(o) == 1 and new.count(o) == 1, (i, t.count(o)); new = new.replace(o, n)
(here/'fixes_after1.diff').write_text(''.join(difflib.unified_diff(t.splitlines(True), new.splitlines(True), 'a/'+rel, 'b/'+rel)))
r = fresh('after1_test'); s = subprocess.run(['patch', '-p1', '--fuzz=0'], input=(here/'fixes_after1.diff').read_bytes(), cwd=r, capture_output=True); print(s.stdout.decode().strip(), '| exit', s.returncode)
assert (r/rel).read_text() == new
for _ in range(3): c = subprocess.run(['nice', '-n', '10', 'pdflatex', '-interaction=nonstopmode', 'main.tex'], cwd=(r/rel).parent, capture_output=True)
log = ((r/rel).parent/'main.log').read_text(errors='replace')
print(len(F), 'replacements; pdflatex exit', c.returncode, '| warnings/boxes/errors:', [l for l in log.splitlines() if re.search(r'Warning|Overfull|Underfull|undefined|^!', l)], '|', re.findall(r'Output written.*', log))
print('final main.tex md5', md5(new.encode()), '| fixes_after1.diff md5', md5((here/'fixes_after1.diff').read_bytes()))
