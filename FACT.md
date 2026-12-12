# Fact check: met-museum-collection

Claims: description, README lede, "What stands out", Method, chart.

```sh
python3 scripts/build.py MetObjects.csv   # needs the source file, see archive/PROVENANCE.md
cat data/acquisitions-by-decade.csv data/departments.csv
sort -t, -k2 -nr data/acquisitions-by-year.csv | head -3
```
