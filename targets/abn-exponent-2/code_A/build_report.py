# Curated by Paata Ivanisvili
# Assembles constructor_A.md from parts_A/ and the three proof files; run in the folder targets/abn-exponent-2.
import re,sys
r=lambda f:open(f).read()
def body(f):
    s=r(f).split("\n",1)[1].strip()          # drop the first line
    return re.sub(r"(?m)^(#+) ",r"##\1 ",s)   # demote headings
head=r("parts_A/head.md").replace("@@TIME@@",sys.argv[1]).rstrip()
out=head+"\n\n# 3. Proofs\n\nThe three main proofs are self-contained up to the results quoted; they are also available as separate files. Names used there: Theorem M2 = Theorem 1; Theorems U, U′ and the Corollary in Section 4 of `section_U.md` = Theorem 2; Theorem G = Theorem 3.\n"
for t,f in (("3.1 Proof of Theorem 1","section_M2.md"),("3.2 Proof of Theorem 2","section_U.md"),("3.3 Proof of Theorem 3","section_G.md")):
    out+="\n## "+t+" (file `"+f+"`)\n\n"+body(f)+"\n"
rest=lambda f:r(f).split("\n",1)[1]          # drop the first line
out+=rest("parts_A/extra.md").rstrip()+"\n"+rest("parts_A/tail.md").rstrip()+"\n"
open(sys.argv[2] if len(sys.argv)>2 else "constructor_A.md","w").write(out)
