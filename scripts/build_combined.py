#!/usr/bin/env python3
"""Build paper.pdf: a cover page with a table of contents, followed by every final paper (paper/<slug>/STATUS.md contains FINAL).

Usage: build_combined.py [output.pdf]   (default: paper.pdf at the repository root)
"""
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("build_index", os.path.join(ROOT, "scripts", "build_index.py"))
bi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bi)


def pages(pdf):
    out = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def tex_escape(s):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}")):
        s = s.replace(a, b)
    s = re.sub(r"\^\(([^()]*)\)", r"\\textsuperscript{\1}", s)
    s = re.sub(r"\^([0-9]+|\S)", r"\\textsuperscript{\1}", s)
    return s.replace("z\u0304", r"$\bar z$").replace("<", "$<$").replace(">", "$>$").replace("|", "$|$")


def pfb_segments(path):
    """The three parts of a Type 1 font file (clear text, encrypted part, trailer), or None."""
    b, out, i = open(path, "rb").read(), [], 0
    while i < len(b) and b[i] == 0x80 and b[i + 1] in (1, 2):
        n = int.from_bytes(b[i + 2:i + 6], "little")
        if out and out[-1][0] == b[i + 1]:
            out[-1] = (b[i + 1], out[-1][1] + b[i + 6:i + 6 + n])
        else:
            out.append((b[i + 1], b[i + 6:i + 6 + n]))
        i += 6 + n
    return [d for _, d in out] if [k for k, _ in out] == [1, 2, 1] else None


def share_fonts(src, dst):
    """Replace every embedded subset of a Type 1 font of the TeX distribution by one common copy of the complete font, and set the metadata."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, NumberObject, StreamObject
    writer = PdfWriter(clone_from=PdfReader(src))
    shared = {}
    for obj in list(writer._objects):
        if not isinstance(obj, dict) or obj.get("/Type") != "/FontDescriptor" or "/FontFile" not in obj:
            continue
        base = str(obj["/FontName"])[1:].split("+")[-1]
        if base not in shared:
            path = subprocess.run(["kpsewhich", base.lower() + ".pfb"], capture_output=True, text=True).stdout.strip()
            seg = pfb_segments(path) if path else None
            if seg and ("/FontName /" + base).encode() in seg[0]:
                st = StreamObject()
                st._data = b"".join(seg)
                st = st.flate_encode()
                for k, d in zip(("/Length1", "/Length2", "/Length3"), seg):
                    st[NameObject(k)] = NumberObject(len(d))
                shared[base] = writer._add_object(st)
            else:
                shared[base] = None
        if shared[base] is not None:
            obj[NameObject("/FontFile")] = shared[base]
            obj[NameObject("/FontName")] = NameObject("/" + base)
            obj.pop("/CharSet", None)
    for obj in writer._objects:
        if isinstance(obj, dict) and obj.get("/Type") == "/Font" and "/BaseFont" in obj:
            base = str(obj["/BaseFont"])[1:].split("+")[-1]
            if shared.get(base) is not None:
                obj[NameObject("/BaseFont")] = NameObject("/" + base)
    writer.compress_identical_objects()
    writer.add_metadata({"/Title": "Open problems from the papers of F. L. Nazarov: collected papers",
                         "/Author": "Curated by Paata Ivanisvili", "/Creator": "", "/Producer": ""})
    with open(dst, "wb") as fh:
        writer.write(fh)


def main():
    out_pdf = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, "paper.pdf")
    data = yaml.safe_load(open(os.path.join(ROOT, "problems.yaml")))
    probs = data["problems"] if isinstance(data, dict) else data
    entries = []
    for slug in sorted(os.listdir(os.path.join(ROOT, "paper"))):
        d = os.path.join(ROOT, "paper", slug)
        st, pdf = os.path.join(d, "STATUS.md"), os.path.join(d, "main.pdf")
        if not (os.path.isdir(d) and os.path.exists(st) and os.path.exists(pdf) and "FINAL" in open(st).read()):
            continue
        ids = sorted(p["id"] for p in probs if slug == p.get("target") or slug in bi.paper_slugs(p))
        entries.append((ids[0] if ids else "N999", slug, bi.paper_title(slug) or slug, ids, pdf, pages(pdf)))
    entries.sort()

    with tempfile.TemporaryDirectory() as tmp:
        # Two cover passes: the first fixes the cover length, the second prints the starting pages.
        cover_pages = 1
        for _ in range(2):
            start = cover_pages + 1
            rows = []
            for _, slug, title, ids, pdf, n in entries:
                rows.append(f"{tex_escape(', '.join(ids))} & {tex_escape(title)} & {start} \\\\")
                start += n
            tex = r"""\documentclass[10pt]{article}
\usepackage[utf8]{inputenc}\usepackage{longtable,array}
\usepackage[margin=2cm]{geometry}
\usepackage[pdfauthor={Curated by Paata Ivanisvili},pdftitle={Open problems from the papers of F. L. Nazarov: collected papers}]{hyperref}
\DeclareUnicodeCharacter{2013}{--}\DeclareUnicodeCharacter{2014}{---}
\DeclareUnicodeCharacter{03B3}{\ensuremath{\gamma}}\DeclareUnicodeCharacter{2113}{\ensuremath{\ell}}\DeclareUnicodeCharacter{221E}{\ensuremath{\infty}}
\DeclareUnicodeCharacter{03C6}{\ensuremath{\varphi}}\DeclareUnicodeCharacter{03B5}{\ensuremath{\varepsilon}}\DeclareUnicodeCharacter{00D7}{\ensuremath{\times}}
\DeclareUnicodeCharacter{2264}{\ensuremath{\le}}\DeclareUnicodeCharacter{211D}{\ensuremath{\mathbf R}}\DeclareUnicodeCharacter{03B1}{\ensuremath{\alpha}}\DeclareUnicodeCharacter{03BB}{\ensuremath{\lambda}}
\begin{document}
\begin{center}{\LARGE Open problems from the papers of F.\,L. Nazarov}\\[4pt]{\Large Collected papers}\\[10pt]
Curated by Paata Ivanisvili\\[4pt] December 2026\end{center}
\noindent This volume collects the %d papers of the project that passed two separate paper audits. These audits, and all other
checks mentioned in the papers, were made by automated readers (Grok Bot using Grok Build), not by human referees; no paper has
been refereed. Each paper is reproduced
as it stands in the repository (\texttt{paper/<slug>/main.pdf}); page numbers below refer to this volume.
\begin{longtable}{p{2.2cm}p{12.3cm}r}
Problems & Title & Page\\ \hline\endhead
%s
\end{longtable}
\noindent The proofs in this paper were generated using Grok Bot using Grok Build.
\end{document}
""" % (len(entries), "\n".join(rows))
            open(os.path.join(tmp, "cover.tex"), "w").write(tex)
            for _ in range(2):
                r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "cover.tex"], cwd=tmp,
                                   capture_output=True, text=True)
                if r.returncode:
                    sys.exit("cover.tex failed to compile:\n" + "\n".join(r.stdout.splitlines()[-25:]))
            cover_pages = pages(os.path.join(tmp, "cover.pdf"))
        joined, packed = os.path.join(tmp, "joined.pdf"), os.path.join(tmp, "packed.pdf")
        subprocess.run(["pdfunite", os.path.join(tmp, "cover.pdf")] + [e[4] for e in entries] + [joined], check=True)
        # Every paper brings its own subsets of the TeX fonts; one common copy of each font makes the volume about three times smaller.
        share_fonts(joined, packed)
        subprocess.run(["qpdf", "--object-streams=generate", "--recompress-flate", "--compression-level=9", packed, out_pdf], check=True)
    print(f"{out_pdf}: cover ({cover_pages} pp.) + {len(entries)} papers, {pages(out_pdf)} pages, {os.path.getsize(out_pdf)} bytes")


if __name__ == "__main__":
    main()
