# What height four adds to the A343099 witness menu

Through $10^8$, exactly 13 cores require height four. They have 61
distinct witness tuples across the eight new directions. The direction
$(3,-4)$ is indispensable at $175723$ and covers eight of the 13 cores.
Three new directions suffice alongside the height-three menu, and there
are exactly eight minimum choices. The uniform conjecture S8 remains
open. [Original companion and census](../README.md)

## Start here

- [Thirteen cores](evidence/residual.tsv), [complete witness ledger](evidence/witnesses.tsv)
  and [two-method comparison receipt](evidence/comparison.json).
- [Direction incidence](evidence/incidence.tsv) and
  [minimum menus and removal losses](evidence/menus.json).
- [Proof of the prime filter](#the-prime-filter), [next existence lemma](#next-existence-lemma)
  and [replay command](#replay).

## Predicate and coverage

Take squarefree $d>627$ with $d\equiv3\pmod 8$ and prime divisors all
$1$ or $3\bmod 8$. The original census uses $d>3$ to retain the ten
historical exceptions as controls. For each eligible $d$ we consider
every positive pair $(a,b)$ with $a^2+2b^2=d$ and $\gcd(a,b)=1$.
By S1 in the companion, such pairs exist exactly on the eligible
squarefree cores. Both coordinates are odd by reduction modulo eight.
The replay counts every pair and takes the least witness height across
the pairs. [Pinned companion, S1 and S8](https://github.com/CheyLoveday/a343099/blob/2a5c97f81616d8127ba3480dd0a4132df6fc62eb/companions/sprout/SPROUT.md)

A direction $(u,v)$ is primitive and chosen with $u>0$ or $u=0<v$.
This removes simultaneous sign duplicates. $(u,v)$ and $(u,-v)$ are
separate directions when $uv\ne0$. Its height is $\max(|u|,|v|)$.
With $L=ua+vb$, a witness is the complete tuple $(d,a,b,u,v,\ell)$
with $L\ne0$, $\ell$ an odd prime divisor of $L$, $4\ell^2<d$, and
$-d$ a nonzero square modulo $\ell$. The ledger also gives $L$ with
its sign and the height. A direction enters the incidence table only
after its complete tuple is established. [Source-preserving joins](https://github.com/CheyLoveday/sprout/blob/4d70d54360c7697573fad1849470373d37dc3145/maths/composition/source-joins.md)

The pinned census has 4,094,446 eligible cores and 9,073,525 primitive
boundary pairs through $10^8$. Its least-height array gives 13 entries
with value 4 and ten with value 5. Value 0 denotes unseen or ineligible
inputs. The second pass compares complete canonical tuple sets on
those 23 cores and the height-three control 547. The first method
scans $b$ and factors every form. The second scans $a$, sieves eligible
primes, tests literal modular roots and checks forms with both signs
before canonicalizing. The two methods also agree on all 31 boundary
pairs in that panel. All 13 residual cores are prime and have one
boundary pair. Whether a composite core can need height four above the
replay bound remains open. [Pinned census](https://github.com/CheyLoveday/a343099/blob/2a5c97f81616d8127ba3480dd0a4132df6fc62eb/companions/sprout/menu-results.txt) · [Comparison receipt](evidence/comparison.json)

## Directions and minimum menus

A check mark means the ledger contains at least one tuple for that core and direction.

| $d$ | $(1,-4)$ | $(1,4)$ | $(3,-4)$ | $(3,4)$ | $(4,-3)$ | $(4,-1)$ | $(4,1)$ | $(4,3)$ |
| ---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2347 | ✓ | | | ✓ | | ✓ | ✓ | |
| 5107 | ✓ | | | ✓ | | | | ✓ |
| 142123 | ✓ | | | | | ✓ | | ✓ |
| 161947 | | ✓ | | ✓ | ✓ | | | ✓ |
| 175723 | | | ✓ | | | | | |
| 6868843 | ✓ | | | ✓ | | ✓ | ✓ | |
| 7292707 | | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 7410187 | | | ✓ | ✓ | ✓ | | | ✓ |
| 9853603 | | ✓ | ✓ | | ✓ | | | ✓ |
| 36651283 | | | ✓ | | ✓ | | | ✓ |
| 38609803 | ✓ | | ✓ | ✓ | ✓ | | ✓ | ✓ |
| 58876603 | ✓ | | ✓ | ✓ | | ✓ | | ✓ |
| 69634987 | | | ✓ | ✓ | ✓ | | | |

The unique tuple for $175723$ uses $(419,9)$, $(3,-4)$ and $\ell=37$.
Its form is $1221=3\cdot11\cdot37$, $4\cdot37^2=5476<175723$, and
$-175723\equiv8^2\bmod37$. Removing $(3,-4)$ loses this core alone.
Removing any other single direction from the full menu loses no core.
Once $(3,-4)$ is fixed, a single additional direction would have to
cover $2347$, $142123$ and $161947$ together. The first two share only
$(1,-4)$ and $(4,-1)$, and the third admits neither. This proves the
lower bound of three.

The following are all eight pairs that complete a minimum menu beside
$(3,-4)$. Exhausting all 256 subsets gives 96 covering menus of all
sizes. [Machine-readable enumeration](evidence/menus.json)

| Additional direction | Additional direction |
| --- | --- |
| $(1,-4)$ | $(1,4)$ |
| $(1,-4)$ | $(3,4)$ |
| $(1,-4)$ | $(4,-3)$ |
| $(1,-4)$ | $(4,3)$ |
| $(3,4)$ | $(4,-1)$ |
| $(3,4)$ | $(4,3)$ |
| $(4,-1)$ | $(4,3)$ |
| $(4,1)$ | $(4,3)$ |

## The prime filter

**Character-transfer lemma.** Let $\ell$ be an odd prime. Suppose
$\gcd(a,b)=\gcd(u,v)=1$, $d=a^2+2b^2$ and $\ell\mid L=ua+vb$. Put
$N=v^2+2u^2$. Then $d\equiv\lambda^2N\bmod\ell$ for some nonzero
$\lambda\bmod\ell$. Thus $\ell\mid d$ if and only if $\ell\mid N$,
and the Legendre symbols $\bigl(\frac{-d}{\ell}\bigr)$ and
$\bigl(\frac{-N}{\ell}\bigr)$ agree, including value zero.

**Proof.** The primitive pairs remain nonzero vectors over
$\mathbb F_\ell$. The kernel of the row $(u,v)$ is the line spanned
by $(v,-u)$, so $(a,b)=\lambda(v,-u)$ with $\lambda\ne0$. When
$\ell\nmid u$, $\lambda=-b/u$. When $\ell\mid u$, we have
$v\ne0\bmod\ell$ and $b=0\bmod\ell$, so $\lambda=a/v$. The same line
formula covers $\ell\mid v$, in which case $a=0\bmod\ell$ and
$d\equiv2b^2\bmod\ell$. Substitution proves the identity.
Multiplication by a nonzero square preserves the Legendre symbol.
When $\ell\mid N$ the symbol is zero, which rules out the prime as a
witness. $\square$

Write $\chi_m(x)=\bigl(\frac{x}{m}\bigr)$ for prime $m$ and
$\epsilon(p)=(-1)^{(p-1)/2}$ for odd prime $p$. The splitting filter
applies to both signs shown. The linear form depends on the sign.
The table follows by applying quadratic reciprocity to $-N$.

| Directions | $N$ | Exclude | Exact filter for the remaining odd primes |
| --- | ---: | --- | --- |
| $(1,\pm4)$ | 18 | $p=3$ | $p\equiv1,3\bmod8$ |
| $(3,\pm4)$ | 34 | $p=17$ | $\chi_{17}(p)=1$ when $p\equiv1,3\bmod8$, and $\chi_{17}(p)=-1$ when $p\equiv5,7\bmod8$ |
| $(4,\pm1)$ | 33 | $p=3,11$ | $\epsilon(p)\chi_3(p)\chi_{11}(p)=1$ |
| $(4,\pm3)$ | 41 | $p=41$ | $\epsilon(p)\chi_{41}(p)=1$ |

The norm-18 directions use the same character as the height-one
direction $(1,0)$ apart from excluding 3. Height four adds divisibility
opportunities for that character and the characters of norms 34, 33
and 41. At $d=2347$ the pair is $(13,33)$ and $3a-4b=-93=-3\cdot31$.
The prime 3 fails the character filter. The prime 31 passes the filter
but fails $4\cdot31^2<2347$. This is a counterexample to the claim that
$(3,-4)$ rescues every height-three failure. For a norm-zero control,
$(a,b)=(75,1)$ and $(u,v)=(3,-4)$ give $d=5627=17\cdot331$ and
$L=221=13\cdot17$. The prime 17 meets the size bound and divides both
$L$ and $N$. The symbol vanishes.

The size test has an exact form in the same witness variables. Let
$M=va-2ub$ and $k=|L|/\ell$ for $\ell\mid L\ne0$. Expansion gives
$2L^2+M^2=Nd$, so $4\ell^2<d$ is equivalent to
$M^2>(4N-2k^2)\ell^2$. In particular $k^2>2N$ suffices.

## Next existence lemma

**Candidate three-direction cover.** For every squarefree $d>627$
with $d\equiv3\pmod8$ and prime divisors all $1$ or $3\bmod8$, suppose
there is no height-three witness for any positive primitive boundary
pair. Then there exist a positive primitive pair $a^2+2b^2=d$, a
direction in $\{(1,-4),(3,-4),(3,4)\}$ and an odd prime $\ell$ dividing
the nonzero form $ua+vb$ with $4\ell^2<d$ that passes the prime filter
in the table.

This minimum menu uses only the characters at norms 18 and 34. The
13-core replay tests the implication for all height-three failures in
the S8 domain through $10^8$. It gives no counterexample there. The
existence obligation is to produce a small qualifying prime divisor
of $a-4b$, $3a-4b$ or $3a+4b$ from at least one boundary pair.
Proving this implication would prove S8. Both remain open.

## Replay

From the repository root, run with Python 3.12.3 to reproduce the
retained bytes. The script pins the original census file and transcript
by SHA-256, adds a return of the least-height array in memory, and runs
the original checks once. The 24-core independent replay checks zero-form
rejection, nonsplit rejection and the strict size boundary. Each
published control tuple must belong to both complete sets. The script
uses the standard library and expects a fresh output directory.

~~~sh
output=$(mktemp -d)
python3 companions/sprout/height-four/replay_height_four.py --output "$output"
diff -r companions/sprout/height-four/evidence "$output"
~~~

The bounded results use exact integer arithmetic. The character lemma
and size test are classical proofs. [Assurance scope of the published A343099 paper](../../../paper/ASSURANCE.md)
