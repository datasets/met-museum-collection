The Metropolitan Museum of Art in New York has published open data on its online collection, about 500,000 records, since 2017. This dataset counts what the Met acquired each year since its founding in 1870, which department holds it and how much is by women. Of the works with a named artist or maker that the Met acquired before 1970, about 3% were by women; of those acquired since 1980, about 11%.

## What stands out

- **Works by women: from 3% to 11%.** Of the works with a named artist or maker that the Met acquired before 1970, 3.0% have a woman among their makers; no decade before the 1970s reached 6%. Since 1980 it is 10.8%, from 7% to 15% a decade (rounded). Only 1.7% of the European paintings with a named artist are by women (45 of 2,646), against 27% of the Costume Institute's named pieces and 16% in Modern and Contemporary Art.
- **The 1960s were the busiest decade**, with 73,000 records. The busiest single year was 1963: 42,000 records have that accession year, nine in ten of them from Jefferson R. Burdick's collection of trading cards and other printed ephemera, which he gave over many years from 1947.
- **Drawings and prints are over a third of the records** (186,000 of 504,000). European paintings, the Met's best-known collection, are 2,650.
- **About half the records are public domain**: 261,000 works, whose images the Met offers free for any use where it has them. That ranges from 98% of ancient West Asian art to 6% of modern and contemporary art.

## Data

- `data/acquisitions-by-decade.csv` and `data/acquisitions-by-year.csv`: objects acquired each decade and year from 1870 to 2026, how many are public domain, how many have a named artist or maker, and how many of those include a woman.
- `data/acquisitions-by-department.csv`: objects acquired each year by the department that holds them today.
- `data/departments.csv`: the 19 departments in the data (curatorial departments plus The Libraries) with their size, public-domain share, share of works by women and number of highlights.

For object-level records (title, artist, date, medium, credit line and links), use the Met's own [MetObjects.csv](https://github.com/metmuseum/openaccess), which the Met updates weekly.

## Method

- **Counts are of records in MetObjects.csv**, the Met's open-access file of its online collection as of 7 December 2026 (503,588 records). The Met holds more than 1.5 million objects in all, so this is not every object it owns. Some records are sets or parts of one object (a pair of shoes, a 24-volume book), so "objects" means records.
- **Works by women.** The Met's `Artist Gender` field marks only women ("Female"), where it knows; men and unknown are left blank, so the share of women is a floor. Names, genders and roles are listed in step on each record. A maker is anyone listed in a making role (artist, designer, maker, engraver, photographer, manufacturer and so on); people shown or addressed (sitter, subject, person in photograph, dedicatee), owners and patrons, sellers, publishers, editors, translators, factory owners, restorers and former attributions are not makers, and nor are entries named only "Unknown" or "Anonymous". A work counts as by a woman if any of its makers is marked female, and the share is of the 256,000 records with at least one named maker. In Egyptian Art, most "works by women" are facsimile paintings of tomb walls made for the Met in the early 20th century, chiefly by Nina de Garis Davies.
- **Accession year** is the year the Met acquired the object (the first four characters where the field holds a full date). 4,373 records have no year or a year after 2026, and are left out of the yearly tables but counted in `departments.csv`. Those after 2026 are a run of 2027 to 2056 on a 2024 photography gift (the Pilara Family Foundation), apparently a data-entry error; two more records from the same run carry 2025 and 2026 and are counted in those years. 2026 runs only to early December.
- **Departments** are where the object sits today, not where it was first catalogued.
- The build (`scripts/build.py`) checks the SHA-256 of the source file before counting.

## Source and licence

The Metropolitan Museum of Art, [Open Access CSV](https://github.com/metmuseum/openaccess) (`MetObjects.csv`, commit of 7 December 2026), retrieved 12 December 2026; commit, URL and SHA-256 in `archive/PROVENANCE.md`.

Licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). "To the extent possible under law, The Metropolitan Museum of Art has waived all copyright and related or neighboring rights to this dataset using Creative Commons Zero." The Met asks users to cite it: The Metropolitan Museum of Art, Open Access data, github.com/metmuseum/openaccess.

This is a frozen snapshot of the 7 December 2026 file.
