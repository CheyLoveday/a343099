"""Replay the classical counts and prime-square predictions in the companion."""
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod
import subprocess
from typing import NamedTuple


SEEDS = range(3, 1000, 8)
PRIMES = (3, 5, 7, 11, 13)


def same(actual, expected, where):
    if actual != expected:
        raise ValueError(f"{where}: got {actual!r}, expected {expected!r}")


def triples(n):
    for x in range(1, isqrt(n//3) + 1, 2):
        for y in range(x, isqrt((n-x*x)//2) + 1, 2):
            rem = n-x*x-y*y
            z = isqrt(rem)
            if z*z == rem and z % 2 == 1:
                yield x, y, z  # Bounds imply x <= y <= z.


class Counts(NamedTuple):
    total_distinct: int
    primitive_distinct: int
    primitive_repeated: int


@cache
def counts(n):
    total = primitive = repeated = 0
    for x, y, z in triples(n):
        distinct = x < y < z
        total += distinct
        if gcd(x, y, z) == 1:
            primitive += distinct
            repeated += (x < z and not distinct)
    return Counts(total, primitive, repeated)


def factor(n):
    powers = {}
    for p in range(3, isqrt(n) + 1, 2):
        while n % p == 0:
            powers[p] = powers.get(p, 0) + 1
            n //= p
    if n > 1:
        powers[n] = 1
    return powers


def chi(d, p):
    value = pow(-d, (p-1)//2, p)
    return -1 if value == p-1 else value


def class_numbers(panel):
    numbers = sorted(panel)
    commands = [f"print(qfbclassno(-{n}))" for n in numbers]
    gp = subprocess.run(["gp", "-q", "-f"], input="\n".join(commands) + "\n",
                        capture_output=True, text=True, check=True)
    if gp.stderr.strip():
        raise RuntimeError(gp.stderr)
    return dict(zip(numbers, map(int, gp.stdout.splitlines()), strict=True))


def check_orientations():
    rows = []
    for e, f in product((1, -1), repeat=2):
        x, y = 1, 1  # 1+sqrt(-2) above 3
        for u, v in [(3, e), (1, 3*f)]:  # primes above 11 and 19
            x, y = x*u-2*y*v, x*v+y*u
        a, b = abs(x), abs(y)
        same(a*a+2*b*b, 627, "norm of orientation")
        r = a * pow(b, -1, 627) % 627
        rows.append((a, b, min(r, 627-r)))
    roots = {min(r, 627-r) for r in range(627) if (r*r+2) % 627 == 0}
    same({r for _, _, r in rows}, roots, "roots modulo sign")
    same(rows, [(23, 7, 272), (25, 1, 25), (7, 17, 184), (17, 13, 146)], "orientations")
    print("627 orientations (singleton, repeated root, least root modulo sign):", rows)


def check_lifts():
    tested = 0
    for n in SEEDS:
        for b in range(1, isqrt(n//2) + 1, 2):
            a = isqrt(n-2*b*b)
            if a*a+2*b*b != n or gcd(a, b) != 1:
                continue
            out = (a, abs(3*b-2*a), 3*b+2*a)
            same(sum(t*t for t in out), 9*n, (n, "lift norm"))
            same(len(set(out)) == 3, n not in (3, 11), (n, "lift distinctness"))
            same(gcd(*out) == 1, a % 3 != 0, (n, "lift primitivity"))
            tested += 1
    print(f"Square-lift norm, distinctness and primitivity checked on {tested} primitive pairs.")


def state(n):
    if counts(n).total_distinct:
        return "C"
    return "A" if n in (3, 11) else "B"


def check_transitions(h):
    for n in SEEDS:
        factors = factor(n)
        d = prod(q for q, e in factors.items() if e % 2)
        boundary = counts(n).primitive_repeated
        for p in PRIMES:
            child = p*p*n
            compatible = int(p % 8 in (1, 3))
            if n == 3:
                predicted_h = (p-chi(3, p))//3
                predicted_b = 1 if p == 3 else 2*compatible
                same((p-chi(3, p)) % 3, 0, (n, p, "unit index"))
            elif p in factors:
                predicted_h, predicted_b = p*h[n], boundary
            else:
                predicted_h = (p-chi(d, p))*h[n]
                predicted_b = 2*compatible*boundary
            observed = counts(child)
            same((predicted_h, predicted_b, predicted_h-predicted_b),
                 (h[child], observed.primitive_repeated, 2*observed.primitive_distinct),
                 (n, p, "quantitative transition"))
            predicted_state = "B" if state(n) == "A" and p == 3 else "C"
            same(state(child), predicted_state, (n, p, "binary transition"))
    print(f"{len(SEEDS)*len(PRIMES)} binary and quantitative transitions agree for "
          f"{len(SEEDS)} starts and p = {PRIMES}.")


def check_separation():
    pairs = list(combinations(SEEDS, 2))
    remaining = [(a, b) for a, b in pairs if counts(a).primitive_distinct == counts(b).primitive_distinct]
    print(f"Starting pairs: {len(pairs)}; tied at the present count: {len(remaining)}.")
    for p in (*PRIMES, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if not remaining:
            break
        remaining = [(a, b) for a, b in remaining
                     if counts(p*p*a).primitive_distinct == counts(p*p*b).primitive_distinct]
        print(f"  T_{p}: {len(remaining)} pairs still tied after including this label.")
    same(remaining, [], "one-step signatures on the finite panel")
    same([counts(n).primitive_distinct for n in (3, 27, 243)], [0, 0, 1], "unit control")
    print("Unit control P(3), P(27), P(243): 0, 0, 1.")


def main():
    small = range(3, 10000, 8)
    panel = set(small) | {p*p*n for n in SEEDS for p in PRIMES}
    h = class_numbers(panel)
    for n in sorted(panel):
        if n == 3:
            same((h[n], list(triples(n))), (1, [(1, 1, 1)]), n)
            continue
        factors = factor(n)
        g = 2**(len(factors)-1)
        boundary = g if all(p % 8 in (1, 3) for p in factors) else 0
        c = counts(n)
        same((h[n], boundary), (2*c.primitive_distinct+c.primitive_repeated, c.primitive_repeated), n)
        if h[n] < g or (h[n]-g) % 2:
            raise ValueError(f"genus defect at {n}")
        same(c.total_distinct == 0, c.primitive_distinct == 0, (n, "zero counts"))
    print(f"Primitive orbit and boundary identities: {len(panel)-1} n > 3; unit case 3 checked separately.")
    failures = [n for n in small if max(factor(n).values()) > 1 and counts(n).total_distinct == 0]
    same(failures, [27, 99], "nonsquarefree zeros through 9995")
    for n in failures:
        print(f"All positive triples at {n}: {list(triples(n))}")
    for n in (35, 59, 155, 627, 1419):
        c = counts(n)
        print(f"n={n}: h={h[n]}, g={2**(len(factor(n))-1)}, B={c.primitive_repeated}, P={c.primitive_distinct}")
    check_orientations()
    check_lifts()
    check_transitions(h)
    check_separation()


if __name__ == "__main__":
    main()
