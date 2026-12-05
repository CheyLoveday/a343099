# SPROUT companion to A343099

Multiplication by an odd prime square has just three possible predictive states
when the question is whether a distinct triple exists. For the exact number of
primitive distinct triples, every admissible integer has a different pattern of
answers. This companion gives both proofs and derives the two nonsquarefree
exceptions, 27 and 99. The height-four witness conjecture S8 remains open.

## Start here

- [Read the companion (PDF)](SPROUT.pdf). The nonsquarefree proof is on page 3,
  the two prediction theorems on pages 4–5, and S8 and the finite census on
  pages 6–7.
- [Read the height-four witness analysis](height-four/README.md). It gives the
  complete witnesses for all 13 bounded residual cores and the eight minimum
  menus of new directions. S8 remains open.
- [Edit the publication source (Pandoc Markdown)](SPROUT.md). The PDF is
  generated. Its document properties identify the source path, SHA-256 and
  build command.
- [Read the published A343099 paper, v1.0.1](https://doi.org/10.5281/zenodo.24733464).
  The archived six-checker odProof evidence covers Theorem 1 of that paper.
  The arguments in this companion are classical. [Original assurance record](../../paper/ASSURANCE.md)

## Replay the arithmetic

Run these commands from the repository root with Python 3.10 or newer and
PARI/GP on the path as `gp`. The retained outputs were produced with
Python 3.12.3 and PARI/GP 2.17.3.

```sh
cd companions/sprout
replay_dir=$(mktemp -d)
python3 replay_counts.py > "$replay_dir/count-results.txt"
diff -u count-results.txt "$replay_dir/count-results.txt"
python3 replay_menus.py --limit 100000000 > "$replay_dir/menu-results.txt"
diff -u menu-results.txt "$replay_dir/menu-results.txt"
```

**Counts and prediction.** Sorted triples and their gcds give the observations
directly. PARI/GP computes proper class numbers with `qfbclassno`. The replay
checks the Gauss and boundary identities for 1,649 inputs greater than 3 and
handles the all-equal orbit at 3 separately. It tests every admissible integer
through 9,995 for the nonsquarefree exception claim, enumerates the four
orientations at 627, checks 112 explicit lifts, and compares the binary and
quantitative predictions with 625 one-step observations. A further check compares
all 7,750 pairs of starts below 1,000. The present count and the individual
prime labels through 23 separate every pair in that panel.
[Count script](replay_counts.py) · [Retained counts](count-results.txt)

**Height-four census.** The replay enumerates odd positive pairs with squarefree
norm and counts each core once per height. It factors nonzero linear
combinations, checks both quadratic characters and requires the strict
inequality in S8. Once a core has a height-one witness, later orientations can
only tie that minimum and still contribute to the pair count. A second method
uses trial squarefreeness, literal roots modulo primes and both signs of the
coefficients for all 624 inputs from 11 through 4,995 in the residue class.
The full run gives all three census rows in the paper. The smaller
`--limit 1000000` and `--limit 10000000` settings reproduce their respective
prefixes. [Menu script](replay_menus.py) · [Retained census and witnesses](menu-results.txt)

## Rebuild the PDF

From the repository root, with Pandoc 3.9.0.2, Tectonic 0.16.9 and the cached
TeX bundle (including the Latin Modern text and math fonts), run the commands
below. The script sets the source-date epoch to 2 December 2026 at midnight
UTC. The checksum list covers the files in this companion directory.

```sh
build_dir=$(mktemp -d)
sh companions/sprout/build.sh "$build_dir/SPROUT.pdf"
cmp companions/sprout/SPROUT.pdf "$build_dir/SPROUT.pdf"
(cd companions/sprout && shasum -a 256 -c SHA256SUMS)
```

To regenerate the copy beside the source after an edit, run
`sh companions/sprout/build.sh`. Original text and replay code follow the
project's component licences. [Build script](build.sh) ·
[Companion checksums](SHA256SUMS) · [Licence terms](../../LICENSE)
