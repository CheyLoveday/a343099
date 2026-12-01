# Three distinct odd squares through a single-circle prime bound

Chey G. A. Loveday, Overdog.ai Ltd, Colchester, England. Version 1.0.1.

Every natural number congruent to 3 modulo 8 is a sum of three distinct
positive odd squares apart from thirteen explicitly listed exceptions.
The result is the A343099 classification. The manuscript also derives the
equivalent statement for distinct nonnegative triangular numbers.

## Start here

- Read the [article PDF](paper/A343099.pdf) or its [editable Markdown source](paper/A343099.md).
- Reconstruct the argument with the [Lamport-Plus companion](paper/LAMPORT_PLUS.md) and the [theorem-to-Lean crosswalk](specification/CROSSWALK.md).
- Follow the [classical explanation](paper/A343099.md#a-classical-explanation-of-the-exceptions) and run its [Python and PARI/GP replay](certificates/structural-audit/README.md).
- Check the [v1.0.0 assurance record](paper/ASSURANCE.md) and [replay the retained odProof evidence](verification/README.md).
- Review the [finite audit](certificates/independent-audit/README.md), [ODskills findings](REVIEW.md), [citation](CITATION.cff), [licence](LICENSE), and [notices](NOTICE).

The verified proof directory includes the complete selected Lean project and
its transitive project-owned imports. The reference project contains the
independently frozen proposition and shares mathematical proof support.
The C++ finite audit is a separate exact necessary-condition computation.
Claim Closure and independent human review are outside the retained run.

Check `shasum -a 256 -c SHA256SUMS` from this directory. The [file inventory](INVENTORY.json)
lists payload names, lengths and hashes. The [provenance and dependency manifest](PROVENANCE.json)
records both source identities, the full verification selection and exact dependency pins.

## Releases and citation

Version 1.0.1 adds the classical explanation and its bounded replay. The
carried-forward Lean assurance remains scoped to Theorem 1 and the frozen
source. [v1.0.1 DOI `10.5281/zenodo.24733464`](https://doi.org/10.5281/zenodo.24733464) ·
[v1.0.1 GitHub release](https://github.com/CheyLoveday/a343099/releases/tag/v1.0.1) ·
[Citation file](CITATION.cff) · [Build the PDF](paper/BUILD.md)

The published v1.0.0 archive contains the original manuscript and proof
evidence. [v1.0.0 DOI `10.5281/zenodo.24732696`](https://doi.org/10.5281/zenodo.24732696) ·
[v1.0.0 GitHub release](https://github.com/CheyLoveday/a343099/releases/tag/v1.0.0)

[Component notices](NOTICE) identify the terms and redistribution scope of
the included upstream material.
