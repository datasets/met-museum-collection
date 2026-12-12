"""Build the summary tables in data/ from the Met's Open Access CSV.

MetObjects.csv (341 MB) is too big to keep in this repo; its URL, commit and
SHA-256 are in archive/PROVENANCE.md. Run:
  python3 scripts/build.py path/to/MetObjects.csv
"""
import csv
import collections
import hashlib
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC = sys.argv[1]
EXPECTED_SHA256 = "39e4ce0db5b4d8f4ac6200b58eb1291c8697bfde76f252aea2a9abbc56ff2f71"
LAST_YEAR = 2026  # snapshot year; later accession years are data-entry errors

h = hashlib.sha256()
with open(SRC, "rb") as f:
    for chunk in iter(lambda: f.read(1 << 20), b""):
        h.update(chunk)
assert h.hexdigest() == EXPECTED_SHA256, "MetObjects.csv is not the archived version"


def year_of(s):
    s = s.strip()[:4]
    return int(s) if s.isdigit() and 1870 <= int(s) <= LAST_YEAR else None


# Roles on a record that are not its makers: people shown or addressed, owners,
# sellers, publishers and former attributions. Everything else (artist, designer,
# maker, engraver, photographer ...) counts as a maker.
NOT_MAKERS = {
    "Sitter", "Subject", "Person in Photograph", "Dedicatee", "Patron", "Former Attribution",
    "Subject of book", "Correspondent", "Collector", "Culture", "Source", "Photo Source",
    "Department Store", "Retailer", "Purveyor", "Publisher", "Editor", "Translator",
    "Factory owner", "Restorer/Conservator",
}


def makers(d):
    """(named makers, of whom marked female) for one record; names, genders and roles are pipe-aligned."""
    names, genders, roles = (d[k].split("|") for k in ("Artist Display Name", "Artist Gender", "Artist Role"))
    assert len(names) == len(genders) == len(roles) or not d["Artist Display Name"]
    named = women = 0
    for n, g, r in zip(names, genders, roles):
        n = n.strip()
        if not n or n.lower().startswith(("unknown", "anonymous")) or r.strip() in NOT_MAKERS:
            continue
        named += 1
        women += g.strip() == "Female"
    return named, women


def new():
    return collections.Counter()


by_year = collections.defaultdict(new)
by_dept_year = collections.defaultdict(new)
by_dept = collections.defaultdict(new)
dept_first = {}
total = new()

with open(SRC, encoding="utf-8-sig", newline="") as f:
    for d in csv.DictReader(f):
        y = year_of(d["AccessionYear"])
        dept = d["Department"].strip()
        named, female = makers(d)
        artist, women = named > 0, female > 0
        pd = d["Is Public Domain"] == "True"
        c = {"objects": 1, "with_artist": int(artist), "by_women": int(women), "public_domain": int(pd),
             "highlights": int(d["Is Highlight"] == "True"), "no_year": int(y is None)}
        for k, v in c.items():
            total[k] += v
            by_dept[dept][k] += v
            if y is not None:
                by_year[y][k] += v
        if y is not None:
            by_dept_year[(dept, y)]["objects"] += 1
            dept_first[dept] = min(dept_first.get(dept, y), y)


def pct(a, b):
    return f"{100 * a / b:.1f}" if b else ""


def write(name, header, rows):
    with open(os.path.join(ROOT, "data", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows))


write("acquisitions-by-year.csv",
      ["year", "objects", "public_domain", "with_artist", "by_women", "by_women_pct"],
      [[y, c["objects"], c["public_domain"], c["with_artist"], c["by_women"], pct(c["by_women"], c["with_artist"])]
       for y, c in sorted(by_year.items())])

decades = collections.defaultdict(new)
for y, c in by_year.items():
    decades[y // 10 * 10].update(c)
write("acquisitions-by-decade.csv",
      ["decade", "objects", "public_domain", "with_artist", "by_women", "by_women_pct"],
      [[f"{d}s", c["objects"], c["public_domain"], c["with_artist"], c["by_women"], pct(c["by_women"], c["with_artist"])]
       for d, c in sorted(decades.items())])

write("acquisitions-by-department.csv", ["department", "year", "objects"],
      [[d, y, c["objects"]] for (d, y), c in sorted(by_dept_year.items())])

write("departments.csv",
      ["department", "objects", "public_domain", "public_domain_pct", "with_artist", "by_women", "by_women_pct", "highlights", "first_accession_year", "no_accession_year"],
      [[d, c["objects"], c["public_domain"], pct(c["public_domain"], c["objects"]), c["with_artist"], c["by_women"],
        pct(c["by_women"], c["with_artist"]), c["highlights"], dept_first.get(d, ""), c["no_year"]]
       for d, c in sorted(by_dept.items(), key=lambda kv: -kv[1]["objects"])])

print("total", dict(total))
