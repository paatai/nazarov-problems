import sys, hashlib

FIXES = [
("F1",
 r"The second paragraph of that proof uses neither \eqref{eq:star} nor $\mu\ne0$, and $\nu_\star^{(n)}\ne0$ for $n\ge1$; so it gives (a).",
 r"Except for its statement on the limit $T$, the second paragraph of that proof uses neither \eqref{eq:star} nor $\mu\ne0$: for $T_n$ it uses only (i), (ii) and the first statement of (iii) of Theorem~\ref{thm:ND}, which hold for every minimizer of the energy of a nonzero reference measure; and $\nu_\star^{(n)}\ne0$ for $n\ge1$. So it gives (a)."),
("F2",
 r"By Corollary~\ref{cor:H1locperiodic}, the same holds for every periodic $k$-reflectionless measure.",
 r"By Corollary~\ref{cor:H1locperiodic}, every periodic $k$-reflectionless measure satisfies \eqref{eq:H1}, and its non-atomic part is absolutely continuous, with a bounded density, so that $|S|>0$ if this part is nonzero."),
("F3",
 r"by Theorem~\ref{thm:gaplawall}(a) for consecutive atoms and since $2g_a<1$",
 r"by Theorem~\ref{thm:gaplawall}(a) for any two atoms $a<b<a+1$, which gives $b-a\ge g_a+g_b$, and since $2g_a<1$"),
("F4a",
 r"continuously differentiable on $(-1,1)$. \newinpaper\ The derivative",
 r"continuously differentiable on $(-1,1)$. The derivative"),
("F4b",
 r"=G(y)-G(x)$. \newinpaper\ If $|m|\ge N+R_1$",
 r"=G(y)-G(x)$. If $|m|\ge N+R_1$"),
("F4c",
 r"it rechecked the two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit},",
 r"it rechecked the periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit},"),
("F4d",
 r"It used no marked statement as a black box:",
 r"It used no statement or step marked in the tenth version as a black box:"),
("F4e",
 r"The two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} keep their markers, which record that the checks of the pass in which they were added did not see them; both checks of the thirteenth pass checked them.",
 r"The periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}, added in writing the eighth version, carried the marker \newinpaper\ in versions 8 to 10, since neither check of the tenth pass saw them; both checks of the thirteenth pass checked them, so they no longer carry a marker."),
("F4f",
 r"\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw;",
 r"\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw, unless both checks of a later pass checked it, as recorded above;"),
("F4g",
 r"none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use.",
 r"none of these carries a marker, except the consequence of Theorem~\ref{thm:IPs} in $\R^d$, marked \newinpaper, which we do not use."),
("F4h",
 r"none of these carries a marker, but, as in Section~\ref{sec:LG}, the proofs of Lemma~\ref{lem:potential}, which gives the periodicity of $\cV$ used in Theorem~\ref{thm:stretch}, and of Lemma~\ref{lem:periodiccrit}, on which Proposition~\ref{prop:minrefl} rests, each contain one step marked \newinpaper.",
 r"none of these carries a marker."),
("F4i",
 r"none of these carries a marker, but, as in Sections~\ref{sec:LG} and~\ref{sec:gaplaw}, the proofs of Lemma~\ref{lem:potential} and of Lemma~\ref{lem:periodiccrit}, on which Propositions~\ref{prop:minrefl} and~\ref{prop:straddlechar} rest, each contain one step marked \newinpaper; the audit and the blind reconstruction of the thirteenth pass both checked these two steps.",
 r"none of these carries a marker; the audit and the blind reconstruction of the thirteenth pass both checked the periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit} (\S\ref{subsec:verification})."),
]

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
ok = True
for name, old, new in FIXES:
    n = s.count(old)
    print(f"{name}: old occurs {n} time(s)")
    ok &= (n == 1)
for name, old, new in FIXES:
    s = s.replace(old, new, 1)
for name, old, new in FIXES:
    print(f"{name}: new occurs {s.count(new)} time(s) after applying")
open(dst, "w").write(s)
print("all old strings unique:", ok, "| newinpaper count after:", s.count("\\newinpaper"))
print("patched md5:", hashlib.md5(s.encode()).hexdigest())
