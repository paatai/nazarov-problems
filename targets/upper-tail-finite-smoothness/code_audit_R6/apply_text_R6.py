# Curated by Paata Ivanisvili
# usage: python3 apply_text_R6.py <problem.tex> <output.tex>
# Applies the changes of n095_text_R6.tex to a copy of the sheet; every old text must occur exactly once. Never writes to the input file.
import os, re, sys
src, out = sys.argv[1:3]
assert os.path.realpath(src) != os.path.realpath(out)
sheet = open(src).read()
txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "n095_text_R6.tex")).read()
blocks = re.findall(r"^%%% OLD (\w+)\n(.*?)^%%% NEW \1\n(.*?)^%%% END\n", txt, re.S | re.M)
for name, old, new in blocks:
    old = "".join(l[3:] + "\n" for l in old.splitlines())
    n = sheet.count(old)
    print(f"{name:8s} occurrences of the old text: {n}")
    assert n == 1
    sheet = sheet.replace(old, new)
print("left over:", [m.group(0) for m in re.finditer(r"\\frac\{3m\}2|gamma>m", sheet)])
open(out, "w").write(sheet)
