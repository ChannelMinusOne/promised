"""Recompute every percentage from papers.csv. No packages needed.

usage: python recompute.py papers.csv
"""
import csv, math, sys

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))

def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n
    m = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return m - h, m + h

def newcombe(k1, n1, k2, n2):
    p1, p2 = k1 / n1, k2 / n2; l1, u1 = wilson(k1, n1); l2, u2 = wilson(k2, n2)
    return p1 - p2, p1 - p2 - math.hypot(p1 - l1, u2 - p2), p1 - p2 + math.hypot(u1 - p1, p2 - l2)

def count(rs, files=("1-2", "3+")):
    return sum(r["code_files"] in files for r in rs), len(rs)

def line(name, rs, files=("1-2", "3+")):
    a = count([r for r in rs if r["published"] == "yes"], files); b = count([r for r in rs if r["published"] == "no"], files)
    if not a[1] or not b[1]: return
    d = newcombe(*a, *b)
    print("%-34s published %3d of %3d = %2.0f%%   not found published %3d of %3d = %2.0f%%   gap %2.0f (%2.0f to %2.0f)" % (
        name, *a, 100 * a[0] / a[1], *b, 100 * b[0] / b[1], *(100 * x for x in d)))

no = [r for r in rows if r["repo_link_in_abstract"] == "no"]
yes = [r for r in rows if r["repo_link_in_abstract"] == "yes"]
print(len(rows), "papers with a clear result\n")
line("no repository link (main)", no)
line("  at least 3 code files", no, ("3+",))
for m in sorted({r["month"] for r in no}): line("  " + m, [r for r in no if r["month"] == m])
line("  said 'upon acceptance/publication'", [r for r in no if r["wording"] in ("upon acceptance", "upon publication")])
line("  no such condition", [r for r in no if r["wording"] in ("plain", "soon")])
line("repository link in the abstract", yes)
line("all", rows)
# later we looked up every "no publication found" paper again, in OpenReview and Crossref
line("no link, after a second look-up", [dict(r, published=r["published_second_check"]) for r in no])
a, b = count(yes), count(no)
print("\nlink %d of %d = %.0f%%, no link %d of %d = %.0f%%, gap %.0f (%.0f to %.0f)" % (
    *a, 100 * a[0] / a[1], *b, 100 * b[0] / b[1], *(100 * x for x in newcombe(*a, *b))))
