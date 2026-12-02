"""Replay the finite coefficient-menu census in the SPROUT companion."""
import argparse
from collections import Counter
from math import gcd, isqrt


ROWS = {
    10**6: (47101, 1152, 118, 15, 10),
    10**7: (437052, 5654, 365, 19, 10),
    10**8: (4094446, 31844, 1264, 23, 10),
}
PAIRS = {10**6: 90724, 10**7: 907264, 10**8: 9073525}
SURVIVORS = (11, 19, 43, 51, 67, 123, 163, 187, 267, 627)
# One representative per simultaneous sign, in increasing height.
DIRECTIONS = sorted(
    (max(abs(u), abs(v)), u, v)
    for u in range(5) for v in range(-4, 5)
    if gcd(u, v) == 1 and (u > 0 or v > 0)
)


def least_factors(limit):
    factors = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for k in range(p*p, limit + 1, p):
                if factors[k] == k:
                    factors[k] = p
    return factors


def first_witness(d, a, b, factors):
    for height, u, v in DIRECTIONS:
        value = abs(u*a + v*b)
        while value > 1:  # Zero is excluded and units contribute no prime.
            p = factors[value]
            if p > 2 and 4*p*p < d and pow(-d, (p-1)//2, p) == 1:
                if pow(-(v*v + 2*u*u), (p-1)//2, p) != 1:
                    raise ValueError(f"character transfer failed at {(d, a, b, u, v, p)}")
                return height, u, v, p
            while value % p == 0:
                value //= p
    return None


def boundary_pairs(d):
    for b in range(1, isqrt(d//2) + 1, 2):
        a = isqrt(d - 2*b*b)
        if a > 0 and a*a + 2*b*b == d and gcd(a, b) == 1:
            yield a, b


def literal_height(d):
    """Small cross-check: trial squarefreeness, direct roots and both signs."""
    if any(d % (k*k) == 0 for k in range(2, isqrt(d) + 1)):
        return 0
    pairs = list(boundary_pairs(d))
    if not pairs:
        return 0
    primes = [p for p in range(3, isqrt((d-1)//4) + 1, 2)
              if all(p % k for k in range(2, isqrt(p) + 1))
              and any((r*r + d) % p == 0 for r in range(1, p))]
    best = 5
    for a, b in pairs:
        for u in range(-4, 5):
            for v in range(-4, 5):
                value = u*a + v*b
                if value and gcd(u, v) == 1 and any(value % p == 0 for p in primes):
                    best = min(best, max(abs(u), abs(v)))
    return best


def census(limit):
    # Each form is at most 4(a+b); the sieve also supplies primes to sqrt(limit).
    factors = least_factors(4*(isqrt(limit) + isqrt(limit//2)))
    squarefree = bytearray(b"\1") * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if p == factors[p]:
            square = p*p
            squarefree[square::square] = bytes(limit//square)

    # 0 = unseen/ineligible, 1..4 = least witness height, 5 = seen, no witness.
    best = bytearray((limit-3)//8 + 1)
    pair_count = 0
    for b in range(1, isqrt(limit//2) + 1, 2):
        twice_square = 2*b*b
        for a in range(1, isqrt(limit-twice_square) + 1, 2):
            d = a*a + twice_square
            if d == 3 or not squarefree[d]:
                continue
            pair_count += 1  # Squarefreeness implies gcd(a,b)=1.
            index = (d-3)//8
            previous = best[index] or 5
            if previous > 1:
                witness = first_witness(d, a, b, factors)
                best[index] = min(previous, witness[0]) if witness else previous
    if pair_count != PAIRS[limit]:
        raise ValueError(f"boundary pair count {pair_count} at {limit}")

    print("H = 1, 2, 3, 4: direction counts", [sum(h <= k for h, _, _ in DIRECTIONS) for k in range(1, 5)])
    print(f"Primitive boundary pairs through {limit}: {pair_count}")
    print("limit | eligible | after H=1 | H=2 | H=3 | H=4")
    for bound, expected in ROWS.items():
        if bound <= limit:
            part = best[:(bound-3)//8 + 1]
            counts = Counter(part)
            row = tuple(sum(counts[h] for h in range(k+1, 6)) for k in range(5))
            survivors = tuple(8*i+3 for i, h in enumerate(part) if h == 5)
            if row != expected or survivors != SURVIVORS:
                raise ValueError(f"wrong census at {bound}: {row}, {survivors}")
            print(bound, *row, sep=" | ")
    print("Height-four survivors at each displayed bound:", *SURVIVORS)

    for d in range(11, 5001, 8):
        if best[(d-3)//8] != literal_height(d):
            raise ValueError(f"literal residue search disagrees at {d}")
    print("All 624 admissible d from 11 through 4995 agree with literal residue search.")
    examples = [(547, 23, 3, 3, 2, 3, 11), (175723, 419, 9, 4, 3, -4, 37),
                (36651283, 3119, 3669, 4, 3, -4, 197),
                (69634987, 8203, 1083, 4, 3, -4, 751)]
    print("d | a | b | least H | u | v | witness prime")
    for d, a, b, h, u, v, p in examples:
        if d <= limit:
            if (a, b) not in set(boundary_pairs(d)) or best[(d-3)//8] != h:
                raise ValueError(f"wrong boundary or minimum height at {d}")
            if first_witness(d, a, b, factors) != (h, u, v, p):
                raise ValueError(f"wrong selected witness at {d}")
            print(d, a, b, h, u, v, p, sep=" | ")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, choices=tuple(ROWS), default=10**8)
    census(parser.parse_args().limit)
