# Curated by Paata Ivanisvili
# the fixes of n110_AUDIT_paper_2.md in old/new form; usage: python3 apply_fixes.py main.tex problem.tex out_main.tex out_problem.tex
import sys,hashlib
P=[("1a",r"has nontrivial almost periodic solutions.",r"has nontrivial solutions with almost periodic gradients."),
("1b",r"this equation has real-analytic almost periodic solutions that are not affine.",r"this equation has real-analytic solutions that are not affine and have almost periodic gradients."),
("2a",r"If $c_1=c_2$, then $K$ is a ball \cite[remark after Question~10]{RYZ12}.",r"If $c_1=c_2$, then $K$ is a ball \cite[remark after Question~10]{RYZ12}; for $d=3$ this is already in a paper of Bonnesen \cite[p.~271]{Bon26}."),
("3a",r"part~(ii) is Bonnesen's question \cite[Section~4]{GRYZ12}.",r"part~(ii) is Bonnesen's question \cite[Section~4]{GRYZ12}. Part~(i), which is also attributed to Bonnesen \cite[p.~2]{NRZ13}, asks whether $M_K$ and $P_K$ determine $K$ up to congruence. The answer is negative: see \cite[Theorem~2]{NRZ13} for even $d\ge4$, and \cite[Theorem~1]{BQ} for all $d\ne4$, where the two bodies are smooth and arbitrarily close to the ball."),
("2b,3b",r"\bibitem[BRS08]{BRS08}",r"""\bibitem[Bon26]{Bon26}
T.~Bonnesen, \emph{Beweis f\"ur die Maximaleigenschaft der Kugel nebst einem Beitrag zur Theorie der konvexen K\"orper}, Math. Ann. \textbf{95} (1926), 267--276.

\bibitem[BQ]{BQ}
Curated by Paata Ivanisvili, \emph{A negative answer to Bonnesen's uniqueness question for maximal sections and projections}, companion paper, 2026.

\bibitem[BRS08]{BRS08}"""),
("4",r"We put $\mu_i=\max(\mu_{o_i},\mu_{e_i})$ and denote by $N_i$",r"We put $\mu_i=\max(\mu_{o_i},\mu_{e_i})$, with $\mu_0=0$, and denote by $N_i$")]
S=[("5",r"such that $\nabla g$ is almost periodic with mean value $0$ and such that for every unit",r"such that $\nabla g$ is almost periodic with mean value $0$, all derivatives of $g$ of order at least $1$ are bounded, and for every unit"),
("6a",r"(These two statements on the plane were checked line by line by one reader only.)",r"(These two statements on the plane were checked line by line by one reader, and again in the two paper audits.)"),
("6b",r"19~pp.; draft of 29~December 2026, paper audit pending)",r"19~pp.; paper final, passed two independent paper audits)")]
for F,i,o,h in ((P,1,3,'35d3a49bfc82dd3e3813aefd41149b2a'),(S,2,4,'3869a9b5b99775b026c708ad4d85e086')):
    t=open(sys.argv[i]).read(); print(sys.argv[i],'md5 as audited:',hashlib.md5(t.encode()).hexdigest()==h)
    for k,a,b in F: assert t.count(a)==1,(k,t.count(a)); print('  fix',k,'line',t[:t.index(a)].count('\n')+1)
    for k,a,b in F: t=t.replace(a,b)
    open(sys.argv[o],'w').write(t)
