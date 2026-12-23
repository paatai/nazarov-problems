# Curated by Paata Ivanisvili
# Paper audit 1: applies the replacements of changes.md to a copy of main.tex and writes fixes.diff.   Usage: python3 apply_changes.py MAIN_TEX WORK_DIRECTORY
import re, sys, os, difflib
m = open(sys.argv[1]).read(); W = sys.argv[2]; t = m; k = 0
for o, n in re.findall(r"OLD\n```\n(.*?)\n```\nNEW\n```\n(.*?)\n```", open('changes.md').read(), re.S):
    k += 1; assert m.count(o) == 1 and t.count(o) == 1, o; t = t.replace(o, n)
os.makedirs(W, exist_ok=True); open(W + '/main.tex', 'w').write(t); open('fixes.diff', 'w').writelines(difflib.unified_diff(m.splitlines(True), t.splitlines(True), 'a/main.tex', 'b/main.tex')); print(k, 'replacements, every old text occurs exactly once')
