import sys, hashlib
src = open(sys.argv[1], encoding='utf-8').read()
fixes = [
 (r"Every $k$-reflectionless measure $\nu$ satisfies \eqref{eq:H1}. By Theorem~\ref{thm:A}, the second factor of every reflectionless product measure $m_{d-1}\otimes\nu$ satisfies \eqref{eq:H1}.",
  r"Every $k$-reflectionless measure $\nu$ satisfies \eqref{eq:H1}. \onepass\ By Theorem~\ref{thm:A}, the second factor of every reflectionless product measure $m_{d-1}\otimes\nu$ satisfies \eqref{eq:H1}."),
 (r"Theorem~\ref{thm:H1edge} and Corollaries~\ref{cor:H1all} and~\ref{cor:selfsimH1} were confirmed by both checks.",
  r"Theorem~\ref{thm:H1edge} and Corollaries~\ref{cor:H1all} and~\ref{cor:selfsimH1} were confirmed by both checks, except the statement on product measures in Corollary~\ref{cor:H1all}, which the reconstruction was not given and which was checked by the audit only."),
 (r"Hence every $k$-reflectionless measure satisfies \eqref{eq:H1}, and so does the second factor of every reflectionless product measure (Corollary~\ref{cor:H1all}).",
  r"Hence every $k$-reflectionless measure satisfies \eqref{eq:H1}, and, \onepass\ by Theorem~\ref{thm:A}, so does the second factor of every reflectionless product measure (Corollary~\ref{cor:H1all})."),
]
out = src
for i,(o,n) in enumerate(fixes,1):
    print(f"R{i}: old count = {src.count(o)}, new already present = {src.count(n)}")
    assert src.count(o) == 1
    out = out.replace(o, n)
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print("patched md5", hashlib.md5(out.encode()).hexdigest())
