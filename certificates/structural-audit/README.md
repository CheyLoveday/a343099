# Replay the classical structural examples

This check accompanies the [classical section of the paper](../../paper/A343099.md#a-classical-explanation-of-the-exceptions).
Python exhausts sorted positive odd triples for every $n\equiv3\pmod8$
through 627. The replay confirms the thirteen exceptions in that interval
and checks the genus and repeated-coordinate identities for all 62 eligible
squarefree values greater than 3.

The script enumerates all reduced primitive positive-definite forms with
discriminant $-n$, using $a\le\sqrt{n/3}$. It compares these class numbers
with PARI/GP `qfbclassno` for the thirteen exceptions and the two controls
35 and 59. It uses `qfbcomp` and `qfbred` to confirm the class orders at
$-627$ and $-59$. The output records positive triples and separates total
and primitive signed counts at the two conductor-three values.

From the repository root, with Python 3.10 or newer and `gp` on `PATH`:

```sh
replay_output=$(mktemp)
python3 certificates/structural-audit/check.py > "$replay_output"
diff -u certificates/structural-audit/results.txt "$replay_output"
```

The retained run used Python 3.12.3 and PARI/GP 2.17.3. A successful replay
prints matching bounded checks. The general identity is justified in the
paper. Formal assurance for Theorem 1 is documented separately in the
[v1.0.0 assurance record](../../paper/ASSURANCE.md).
