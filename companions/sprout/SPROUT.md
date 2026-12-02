# Three distinct odd squares under prime-square lifts

*A SPROUT companion to A343099*

**Chey G. A. Loveday**\
Overdog.ai Ltd, Colchester, England · 2 December 2026

The integers 3 and 19 both fail to be sums of three distinct positive odd
squares. Multiplication by nine distinguishes them. The integer 27 still
fails, whereas $171=1^2+7^2+11^2$. What must one remember about a number
to predict the effect of the next square multiplication?

Robert Israel listed thirteen candidate exceptions in OEIS A343099.
Theorem 1 of the parent paper establishes his list for $n\equiv3\pmod8$.
[Sequence entry][oeis] · [Published paper][paper]

For the yes-or-no question, exactly three states suffice. For the number of
*primitive* distinct representations, every starting integer has a different
pattern of answers. We prove both statements and give a conductor argument
that singles out 27 and 99 among all nonsquarefree integers in this residue
class. None of these arguments needs the list of squarefree exceptions. A
separate finite computation tests a proposed way to find small split primes.
The universal assertion, S8, is open.

## The boundary of the representation problem

Throughout, $n$ is positive with $n\equiv3\pmod8$. Write $n=df^2$ with $d$
squarefree. Then $d\equiv3\pmod8$, $f$ is odd, and $-d$ is a fundamental
discriminant. Since squares are $0,1,4\bmod8$, every triple representing
$n$ has three odd coordinates.
After taking absolute values and sorting, let $R(n)$ count triples with
three distinct roots, $P(n)$ count those with three distinct roots and
$\gcd(x,y,z)=1$, and $B(n)$ count primitive triples with exactly two
equal roots. The gcd here is that of all three coordinates. We call
$n$ *exceptional* when $R(n)=0$.

**S1 (Reconstructing a repeated root).** Put $g(n)=2^{\omega(n)-1}$,
where $\omega$ counts distinct prime divisors. The positive primitive
pairs $a^2+2b^2=n$ are in bijection with the roots of $r^2=-2\bmod n$ up
to sign. There are $g(n)$ pairs if every prime divisor is $1$ or $3\bmod8$,
and zero otherwise. For $n>3$ this counts $B(n)$, with $a$ the singleton
and $b$ the repeated root. At $3$ the one pair gives the all-equal triple.

*Proof.* The ring $\mathbb Z[\sqrt{-2}]$ is norm-Euclidean (round both
coefficients, giving norm at most $3/4$ for the error). An odd prime
$p$ splits exactly when $\bigl(\frac{-2}{p}\bigr)=1$, or equivalently
$p\equiv1,3\pmod8$. An inert odd
prime dividing $a^2+2b^2$ divides both coordinates. At each split
$p^e\parallel n$ primitivity puts the full exponent on exactly one of the
two conjugate primes above $p$. Conversely every such choice gives a
primitive generator. The units $\pm1$ and simultaneous conjugation account
for the coordinate signs. Both coordinates are odd and nonzero, so the
$2^{\omega(n)}$ choices give $g(n)$ positive pairs.

The root is $r=ab^{-1}\bmod n$, since a common prime divisor of $b,n$
would divide $a$. Conversely the map $\sqrt{-2}\mapsto-r$ onto
$\mathbb Z/n\mathbb Z$ has kernel $(n,r+\sqrt{-2})$. A generator has
norm $n$ and primitive coefficients, since no rational prime divides
the coefficient $1$ in $r+\sqrt{-2}$. Conjugation exchanges $r$ and $-r$.
This supplies the inverse construction.

\newpage

## Counting distinct triples and escaping a repeated root

**S2 (Two contributions to the primitive count).** Let $h=h(-n)$ be the
proper class number of primitive positive definite binary forms of
discriminant $-n$. Let $I(n)$ count unordered inverse pairs of classes
which are not self-inverse. For every admissible $n>3$,
$$
                 P(n)=I(n)+\frac{g(n)-B(n)}{2}.
$$
Indeed Gauss's primitive three-square formula gives $24h$ signed,
ordered triples. A distinct positive triple contributes 48 and a triple
with exactly two equal roots contributes 24. Primitivity excludes an
all-equal triple except at $3$, where its orbit has size eight. Thus
$h=2P+B$. Genus theory gives $|G/G^2|=g(n)$ for the proper class group
$G$ of this odd discriminant. The squaring map has kernel of that same
size, so inversion fixes $g(n)$ classes and $h=g(n)+2I(n)$. Subtraction
proves the identity. Schinzel's Theorem 2 and Halter–Koch's Satz 1(b)
give the corresponding primitive existence criterion. [Schinzel][schinzel] ·
[Halter–Koch, pp. 11–13][hk] · [Kani, (2.2)–(2.3)][kani]

| $n$ | $h(-n)$ | $g(n)$ | $B(n)$ | $I(n)$ | $P(n)$ |
|----:|--------:|-------:|-------:|-------:|-------:|
| 35 | 2 | 2 | 0 | 0 | 1 |
| 59 | 3 | 1 | 1 | 1 | 1 |
| 155 | 4 | 2 | 0 | 1 | 2 |
| 627 | 4 | 4 | 4 | 0 | 0 |
| 1419 | 12 | 4 | 4 | 4 | 4 |

At $627=3\cdot11\cdot19$, take $1+\sqrt{-2},3+\sqrt{-2},1+3\sqrt{-2}$
above $3,11,19$. The four orientations give $(23,7),(25,1),(7,17),(17,13)$.
Both 627 and $1419=3\cdot11\cdot43$
have four boundary pairs. The four inverse pairs of non-self-inverse
classes at $-1419$ account for the difference in $P$.

**S3 (Explicit square lift).** For every positive primitive pair
$n=a^2+2b^2$,
$$
             9n=a^2+(3b-2a)^2+(3b+2a)^2 .
$$
In fact $M=3I_3-2J$, with $J$ the all-ones matrix, sends $(a,b,-b)$ to
$(a,3b-2a,-3b-2a)$. Since $J^2=3J$, we have $M^\top M=9I_3$.
The largest absolute root is $3b+2a$. The root $3b-2a$ is odd and hence
nonzero. Equality $|3b-2a|=a$ forces $a=b$ or $a=3b$, hence $(a,b)$
is $(1,1)$ or $(3,1)$. These give $n=3,11$. The output gcd is
$\gcd(a,3b)=\gcd(a,3)$, which explains exactly when the lift is primitive.

**S3.1.** $R(9n)=0$ exactly for $n=3,11$. A distinct triple at $n$
scales to one at $9n$. If $R(n)=0$, there is a primitive triple by the
positive Gauss count (at $3$ use $(1,1,1)$), so S3 applies. For the
converse, the complete sorted triples at 27 are $(1,1,5),(3,3,3)$.
At 99 they are $(1,7,7),(3,3,9),(5,5,7)$. These lists follow by testing
odd $x\le\sqrt{n/3}$ and $x\le y\le\sqrt{(n-x^2)/2}$.

\newpage

## Why only two nonsquarefree exceptions survive

**S4 (Nonsquarefree classification).** For $f>1$ we have
$$
          P(df^2)=0\quad\Longleftrightarrow\quad R(df^2)=0
          \quad\Longleftrightarrow\quad df^2\in\{27,99\}.
$$
Consequently $P(n)=0$ if and only if $R(n)=0$ on the whole admissible
domain. The nonsquarefree conclusion also follows from Halter–Koch's
Korollar 1(a). The proof below derives it from the class-number formula
and the explicit lift. [Halter–Koch, p. 13][hk]

Write $\chi_d(p)=\bigl(\frac{-d}{p}\bigr)$ at odd primes,
$\kappa(n)=h(-n)/g(n)$ and $u=[\mathcal O_K^\times:\mathcal O_f^\times]$
for the unit index of the order of conductor $f$ in
$K=\mathbb Q(\sqrt{-d})$. This index is 3 when $d=3$ and $f>1$, and 1
otherwise. The ring class-number formula reads
$$
 h(-df^2)=\frac{h(-d)f}{u}\prod_{p\mid f}\left(1-\frac{\chi_d(p)}p\right).
 \tag{1}
$$
Only a prime outside $d$ doubles the genus number on first entering
the support. Dividing (1) by $g(df^2)$ therefore gives
$$
 \kappa(df^2)=\frac{\kappa(d)}{u}\prod_{p^e\parallel f} L_d(p,e),
 \qquad
 L_d(p,e)=
 \begin{cases}
 p^e & p\mid d,\\
 p^{e-1}(p-\chi_d(p))/2 & p\nmid d.
 \end{cases}
$$
Here every factor is at least one. Equality in a conductor factor occurs
only for $p=3$, $e=1$, $\chi_d(3)=1$. [Clark, §2.3, (2)][clark] ·
[Kani, (2.1)][kani]

*Proof.* Suppose $P(n)=0$. By S1–S2, $\kappa(n)=1$ and every prime
dividing $n$ is $1$ or $3\bmod8$. If $d>3$, the unit index is one, so
each factor and $\kappa(d)$ must equal one. It follows that $f=3$.
The squarefree core $d$ inherits compatible prime support, so
$B(d)=g(d)=h(-d)$ and $P(d)=R(d)=0$. Any imprimitive distinct triple
at $9d$ would have gcd 3, since its square divides $9d$. Dividing the
triple by 3 would give a distinct triple at $d$. Thus $R(9d)=0$,
and S3.1 forces $d=11$. This gives $99$.

If $d=3$, the sole reduced form of discriminant $-3$ is $x^2+xy+y^2$,
so $\kappa(3)=1$. A compatible conductor prime other than
3 is at least 11 and contributes at least $(11-1)/2=5$. Such a factor
cannot occur in a product equal to the unit index 3. Hence $f=3^e$
and $\kappa(3f^2)=3^{e-1}$. Equality forces $e=1$, giving 27.
The lists in S3.1 prove the converse for both values. Finally, when
$f=1$ every triple is primitive, since the square of its gcd divides
the squarefree integer $d$. This includes $d=3$.

\newpage

## Two observables under the same prime-square actions

For every odd prime $p$ the labelled action $T_p$ sends $n$ to $p^2n$.
Two starts are *predictively equivalent* for an observable if their
observations agree after every finite sequence of the same labels, including
the empty sequence. A predictive state must preserve all those answers.
This is the SPROUT question in this example.

**S5 (The binary prediction).** For $E(n)=\mathbf1_{\{R(n)=0\}}$ there
are exactly three predictive equivalence classes.

| State | Starting integers | $E$ | $T_3$ | $T_p$, $p\ge5$ |
|:-----:|:------------------|:---:|:-----:|:---------------:|
| $A$ | $3,11$ | 1 | $B$ | $C$ |
| $B$ | Other exceptional integers | 1 | $C$ | $C$ |
| $C$ | Integers with a distinct triple | 0 | $C$ | $C$ |

*Proof.* Scaling a distinct triple preserves distinctness. S3.1 says
that only $3,11$ give exceptional outputs under $T_3$, namely 27 and
99. By S4 every exceptional output of any action must be 27 or 99,
and neither is divisible by $p^2$ for $p\ge5$. This proves all the
transitions and hence sufficiency for every word of labels. The empty
word distinguishes $C$ from $A,B$, and the label 3 distinguishes $A$
from $B$. All states occur, for instance at 3, 27 and 35, respectively.
This proves minimality.

**S5-Q (Predicting primitive multiplicity).** For $n>3$ abbreviate
$h=h(-n)$, $B=B(n)$, $P=P(n)$ and put $\sigma_p=1$ for
$p\equiv1,3\pmod8$, zero otherwise. Write $h',B',P'$ for the values at
$p^2n$. If $p\nmid n$, put $\mu=p-\chi_d(p)$.

| Action | $h'$ | $B'$ | $P'$ |
|:-------|:-----|:-----|:-----|
| $p\mid n$ | $ph$ | $B$ | $pP+(p-1)B/2$ |
| $p\nmid n$ | $\mu h$ | $2\sigma_p B$ | $\mu P+(\mu-2\sigma_p)B/2$ |

*Proof.* In (1) multiplying $f$ by $p$ either increases an existing
prime power, introduces a ramified prime with $\chi_d(p)=0$, or introduces
a prime outside $n$ with factor $p-\chi_d(p)$. For $n>3$ the unit index
does not change. S1 gives both boundary updates, and $2P'=h'-B'$ gives
the last column.

At $n=3$, $h=1$, $B=P=0$ and the primitive triple is all equal.
The first multiplication changes the unit index. Here
$h'=(p-\chi_3(p))/3$, while $B'=1$ at $p=3$ and $B'=2\sigma_p$ at
$p\ne3$. Again $2P'=h'-B'$. Thus $P(3)=P(27)=0$ but $P(243)=1$.
The state $(d,\operatorname{rad}(n),h(-n),\mathbf1_{\{n=3\}})$
suffices for every update. Its radical is the product of the distinct
prime divisors, and a move simply adjoins $p$ to this support.

\newpage

## Exact counts distinguish the starting integer

**S5-Q.1 (Quantitative separation).** If $m\ne n$ are admissible, either
$P(m)\ne P(n)$ or there is an odd prime $p$ with
$P(p^2m)\ne P(p^2n)$. In particular the full quantitative predictive
equivalence classes are singletons. One step is sharp, since
$3$ and $27$ have the same present count. The prime may depend on
the pair of starting integers.

*Proof.* Assume equality of the present counts and of all labelled
one-step counts for two starts $n_i=d_if_i^2$. Write $h_i=h(-n_i)$,
$B_i=B(n_i)$. We recover the two integers in four steps.

1. **The class number and the unit case.** As primes $q$ outside both
   supports tend to infinity, the recurrence gives
   $$
      \lim_{q\to\infty}\frac{2P(q^2n_i)}q=
      \begin{cases} 1/3 & n_i=3,\\ h_i & n_i>3.\end{cases}
   $$
   The character and the boundary terms are bounded for each fixed
   start. Equality distinguishes $1/3$ from any positive integer.
   If one start is 3, both are 3. Otherwise $h_1=h_2=h$ and equality
   of present counts gives $B_1=B_2=B$.

2. **The squarefree core.** At every odd prime $q$ outside both
   supports, the terms $qh$ and $2\sigma_qB$ agree on the two sides.
   The recurrence then gives $\chi_{d_1}(q)=\chi_{d_2}(q)$. For odd
   positive $t$ coprime to $d_i$, quadratic reciprocity identifies
   $\chi_{d_i}(t)$ with the Jacobi symbol $(t/d_i)$. If a prime $r$
   divided exactly one core, choose by the Chinese remainder theorem
   a positive odd $t$ that is a nonzero nonsquare modulo $r$ and 1
   modulo every other prime in the two supports. The two Jacobi symbols
   at $t$ would differ, although all prime factors of $t$ lie outside
   both supports and give equal symbols. Thus $d_1=d_2=d$.

3. **The prime support.** First suppose $P>0$, so $h>B$. If $p$ divides
   only the first start, then $p\nmid d$ and $\chi_d(p)=\pm1$. The
   difference of the doubled successor counts, first minus second, is
   $\chi_d(p)h+(2\sigma_p-1)B$, which cannot vanish since $h>B$.
   Interchanging the two starts gives equal radicals. If $P=0$, S4
   already restricts the possibilities for a fixed $d$ to the squarefree
   value $d$ and to 27 or 99 with that core. With $n_i>3$, the only
   possible pair of different starts is $11,99$, and these have class
   numbers 1 and 2 by S1–S2 and S3.1. Hence in this case the starts
   already agree.

4. **The conductor.** In (1), primes of $f_i$ dividing $d$ contribute
   Euler factor 1. All other Euler factors are determined by $d$ and
   the common radical. The unit index is known from $d$ and the unit
   case in step 1. Thus the right side of (1) is the same positive
   constant times $f_i$ for both starts. Equal class numbers give
   $f_1=f_2$ and hence $n_1=n_2$.

There is also a two-step argument independent of S4. After a prime in
just one support, the child class numbers are $ph$ and
$(p-\chi_d(p))h$. A further fresh prime distinguishes them by the limit
in step 1. S4 removes the need for that second move in the zero-count case.

\newpage

## Finding a small split prime from boundary coordinates

Let $d>3$ be squarefree, $d\equiv3\pmod8$, and $d=a^2+2b^2$ with
$a,b>0$ coprime. The original paper proves that for exceptional $d$,
every odd prime $\ell$ with $\bigl(\frac{-d}{\ell}\bigr)=1$ satisfies
$4\ell^2\ge d$. A smaller such prime therefore rules out exceptionality.
[Published paper, “From squarefree cores to the theorem”][paper]

**S6 (Character transfer).** If $\gcd(u,v)=1$ and an odd prime $\ell$
divides $ua+vb$, then
$$
              \left(\frac{-d}{\ell}\right)
              =\left(\frac{-(v^2+2u^2)}{\ell}\right).
$$
Both vectors are nonzero modulo $\ell$. The kernel of $(x,y)\mapsto ux+vy$
is spanned by $(v,-u)$, so $(a,b)=t(v,-u)\bmod\ell$ for some nonzero
$t$. Taking $a^2+2b^2$ gives the identity, including the case that both
characters vanish. Only character value $+1$ supplies a split prime.

**S7 (Reconstructing a known prime).** For any odd prime $\ell$ there
is a primitive nonzero $(u,v)$ with $\ell\mid ua+vb$ and
$\max(|u|,|v|)\le\lfloor\sqrt{\ell}\rfloor$. Indeed, put
$k=\lfloor\sqrt{\ell}\rfloor$. The $(k+1)^2>\ell$ residues $ia+jb$
with $0\le i,j\le k$ have a collision. Divide the nonzero difference
vector by its gcd, which is smaller than $\ell$ and invertible modulo
it. If $4\ell^2<d$, this linear combination is nonzero over the
integers. If it vanished, primitivity would give $(u,v)=\pm(b,-a)$, implying
$d=a^2+2b^2\le3k^2\le3\ell$, a contradiction. Thus S7 recovers an
existing small split prime using coefficients of height at most
$\lfloor\sqrt{\ell}\rfloor$. This bound depends on the prime.

### S8 remains open

**Conjecture S8 (Uniform height four).** For every squarefree
$d>627$ with $d\equiv3\pmod8$ and all prime divisors $1$ or $3\bmod8$,
there exist a positive primitive pair $a^2+2b^2=d$, coprime integers
$u,v$ of height $\max(|u|,|v|)\le4$, and an odd prime $\ell$ such that
$$
   ua+vb\ne0,\qquad \ell\mid ua+vb,\qquad 4\ell^2<d,\qquad
   \left(\frac{-(v^2+2u^2)}{\ell}\right)=1 .
$$
Any one orientation and direction with such a factor suffices. S6
validates a proposed witness. S7 assumes a prime is available and gives
a variable height. The missing step is to produce a witness at height
four for every eligible $d>627$. A proof would reduce the squarefree
part of A343099 to a finite check through 627. S3–S5-Q.1 use no such
assumption.

\newpage

## Finite replay and sources

For each squarefree $3<d\le10^8$ in the stated residue class with
compatible prime support, the replay enumerates positive pairs
$a^2+2b^2=d$. By S1 this visits every eligible core. For every pair,
it suffices to inspect the nonzero values $ua+vb$ for primitive
directions modulo simultaneous sign. The nested menus at heights 1, 2,
3 and 4 have 4, 8, 16 and 24 directions. The counts below are numbers
of distinct cores left after allowing any orientation and all directions
up to the indicated height.

| Upper bound | Eligible cores | $H=1$ | $H=2$ | $H=3$ | $H=4$ |
|------------:|---------------:|------:|------:|------:|------:|
| $10^6$ | 47,101 | 1,152 | 118 | 15 | 10 |
| $10^7$ | 437,052 | 5,654 | 365 | 19 | 10 |
| $10^8$ | 4,094,446 | 31,844 | 1,264 | 23 | 10 |

At the largest bound the replay visits 9,073,525 primitive pairs. The
ten survivors at each bound are $11,19,43,51,67,123,163,187,267,627$.
For $547=23^2+2\cdot3^2$, the first witness occurs at height three, since
$2\cdot23+3\cdot3=55$ has the split factor 11 and $4\cdot11^2<547$.
Thirteen cores need height four through $10^8$. One is
$175723=419^2+2\cdot9^2$, where $3\cdot419-4\cdot9=1221=33\cdot37$.
These are finite results for S8.

A separate replay enumerates sorted positive triples and compares the
primitive orbit counts with PARI/GP class numbers. It checks 625 updates
from all 125 admissible starts below 1,000 and $p=3,5,7,11,13$.
Of the 7,750 pairs of starts, 1,622 tie on the present count and nine
still tie after those five labels. Including 17, 19 and 23 distinguishes
every remaining pair by a single move. Each label is applied to the
original starts. The separation theorem supplies the general argument.

The companion directory contains `replay_counts.py` and `replay_menus.py`,
their exact outputs and replay commands. The original six-checker odProof record applies to
Theorem 1 in the frozen A343099 project. The proofs in this companion
are classical arguments. The numerical results have the bounds above,
and S8 has no proof here. OpenAI Codex assisted with the arguments,
manuscript and computational replay. [Version 1.0.1][paper] ·
[Formal assurance record][assurance]

### References

- A. Schinzel, *Sur les sommes de trois carrés*, Bull. Acad. Polon. Sci. 7
  (1959), 307–310, Theorem 2 and Corollary 5. [Selecta I, pp. 18–21][schinzel]
- F. Halter–Koch, *Darstellung natürlicher Zahlen als Summe von Quadraten*,
  Acta Arith. 42 (1982), 11–20, especially Satz 1 and Korollar 1(a). [Article][hk]
- E. Kani, *Idoneal numbers and some generalizations*, Ann. Sci. Math.
  Québec 35 (2011), 197–227, §2. [Journal PDF][kani]
- P. L. Clark, *CM elliptic curves: volcanoes, reality and applications*,
  §2.3, equation (2) and Corollary 2.1. [Author's text][clark]
- C. G. A. Loveday, *Three distinct odd squares through a single-circle
  prime bound*, v1.0.1. [Version DOI 10.5281/zenodo.24733464][paper]

[oeis]: https://oeis.org/A343099
[schinzel]: https://ems.press/books/hem/32/683
[hk]: https://doi.org/10.4064/aa-42-1-11-20
[kani]: https://www.labmath.uqam.ca/~annales/volumes/35-2/PDF/197-227.pdf
[clark]: https://math.mit.edu/~drew/vantage/ClarkPaper.pdf
[paper]: https://doi.org/10.5281/zenodo.24733464
[assurance]: https://github.com/CheyLoveday/a343099/blob/d08b6888bade85b67c11fae8ef2fe8913338a747/paper/ASSURANCE.md
