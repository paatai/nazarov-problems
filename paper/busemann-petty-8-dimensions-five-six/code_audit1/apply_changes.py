# Curated by Paata Ivanisvili
# usage: python3 apply_changes.py ../main.tex /tmp/new/main.tex ; reads changes.md, checks that every old text occurs exactly once, and writes the changed copy
import re, sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__)); t = src = open(sys.argv[1]).read()
L = re.findall(r"^## (\S+)\. .*?^```old\n(.*?)\n```$.*?^```new\n(.*?)\n```$", open(os.path.join(here, "changes.md")).read(), re.S | re.M)
for tag, old, new in L:
    assert src.count(old) == 1 and t.count(old) == 1, (tag, src.count(old), t.count(old)); t = t.replace(old, new)
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True); assert os.path.abspath(sys.argv[1]) != os.path.abspath(sys.argv[2]); open(sys.argv[2], "w").write(t)
print(len(L), "changes; md5 before", hashlib.md5(src.encode()).hexdigest(), "after", hashlib.md5(t.encode()).hexdigest())
