"""Recover the height-four residual and check every witness two ways."""

import argparse
import ast
import csv
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
import platform
import sys
from typing import NamedTuple

COMPANION = Path(__file__).resolve().parents[1]
PIN = "2a5c97f81616d8127ba3480dd0a4132df6fc62eb"
BASELINE_SHA = "015c8c695016a51c567aa1d082432969eaf520292ffe3520d7bf7d89271112b5"
TRANSCRIPT_SHA = "e5a3f01e3ded0602abf20db44fb5a5c7a26000b8f495637fd9a059458c277a9e"
LIMIT = 10**8
SURVIVORS = (11, 19, 43, 51, 67, 123, 163, 187, 267, 627)
KNOWN = (
    (547, 23, 3, 2, 3, 11),
    (175723, 419, 9, 3, -4, 37),
    (36651283, 3119, 3669, 3, -4, 197),
    (69634987, 8203, 1083, 3, -4, 751),
)


class Witness(NamedTuple):
    d: int
    a: int
    b: int
    u: int
    v: int
    prime: int
    value: int
    height: int


def require(condition, message):
    if not condition:
        raise ValueError(message)


def standard_census():
    """Add a return to the pinned function in memory, then run its own checks."""
    path = COMPANION / "replay_menus.py"
    source = path.read_bytes()
    expected = (COMPANION / "menu-results.txt").read_bytes()
    require(sha256(source).hexdigest() == BASELINE_SHA, "Baseline source differs from pin")
    require(sha256(expected).hexdigest() == TRANSCRIPT_SHA, "Census transcript differs from pin")
    module = ast.parse(source, filename=str(path))
    census, = [node for node in module.body if isinstance(node, ast.FunctionDef) and node.name == "census"]
    census.body.append(ast.Return(value=ast.Name(id="best", ctx=ast.Load())))
    namespace = {"__name__": "_a343099_pinned_census"}
    exec(compile(ast.fix_missing_locations(module), str(path), "exec"), namespace)
    transcript = StringIO()
    with redirect_stdout(transcript):
        best = namespace["census"](LIMIT)
    require(transcript.getvalue().encode() == expected, "Baseline replay differs from retained transcript")
    rescued = tuple(8 * i + 3 for i, height in enumerate(best) if height == 4)
    survivors = tuple(8 * i + 3 for i, height in enumerate(best) if height == 5)
    require(len(rescued) == 13 and survivors == SURVIVORS, "Wrong residual or survivor count")
    return best, rescued, survivors, namespace["DIRECTIONS"], transcript.getvalue()


def factorization(n):
    n = abs(n)
    p = 2
    while p * p <= n:
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            yield p, exponent
        p = 3 if p == 2 else p + 2
    if n > 1:
        yield n, 1


def boundary_by_b(d):
    pairs = []
    for b in range(1, isqrt(d // 2) + 1):
        a = isqrt(d - 2 * b * b)
        if a and a * a + 2 * b * b == d and gcd(a, b) == 1:
            pairs.append((a, b))
    return set(pairs)


def allowed_size(d, prime):
    return 4 * prime * prime < d


def splitting(d, prime):
    return pow(-d, (prime - 1) // 2, prime) == 1


def form_test(d, value, prime):
    return (
        value != 0 and prime > 2 and value % prime == 0
        and allowed_size(d, prime) and splitting(d, prime)
    )


def factor_first(d, pairs, directions):
    rows = set()
    for a, b in pairs:
        for height, u, v in directions:
            value = u * a + v * b
            for prime, _ in factorization(value):
                if form_test(d, value, prime):
                    rows.add(Witness(d, a, b, u, v, prime, value, height))
    return rows


def boundary_by_a(d):
    pairs = set()
    for a in range(1, isqrt(d - 2) + 1):
        square, parity = divmod(d - a * a, 2)
        b = isqrt(square)
        if parity == 0 and b > 0 and b * b == square and gcd(a, b) == 1:
            pairs.add((a, b))
    return pairs


def odd_primes_through(limit):
    prime = bytearray(b"\1") * (limit + 1)
    prime[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(3, limit + 1, 2) if prime[p]]


def signed_primitive_directions():
    return [
        (u, v) for u in range(-4, 5) for v in range(-4, 5)
        if gcd(u, v) == 1
    ]


def prime_first(d, pairs, signed, primes):
    """Test literal roots and signed linear congruences without factoring forms."""
    rows = set()
    for prime in primes:
        if prime > isqrt((d - 1) // 4):
            break
        if not any((x * x + d) % prime == 0 for x in range(1, (prime + 1) // 2)):
            continue
        for a, b in pairs:
            for u, v in signed:
                value = u * a + v * b
                if not value or value % prime:
                    continue
                if u < 0 or (u == 0 and v < 0):
                    u, v, value = -u, -v, -value
                rows.add(Witness(d, a, b, u, v, prime, value, max(abs(u), abs(v))))
    return rows


def local_character_checks(rows):
    for d, a, b, u, v, prime, _, _ in rows:
        scale = b * pow(-u, -1, prime) if u % prime else a * pow(v, -1, prime)
        norm = v * v + 2 * u * u
        require(
            scale % prime != 0 and (d - scale * scale * norm) % prime == 0
            and splitting(d, prime) == splitting(norm, prime),
            f"Character transfer fails at {(d, a, b, u, v, prime)}",
        )


def indexed_menus(incidence, directions):
    full = set(directions)
    removed = {
        direction: sorted(d for d, active in incidence.items() if not active & (full - {direction}))
        for direction in directions
    }
    by_size = Counter()
    minima = []
    for size in range(len(directions) + 1):
        for menu in combinations(directions, size):
            if all(set(menu) & active for active in incidence.values()):
                by_size[size] += 1
                if not minima or len(minima[0]) == size:
                    minima.append(menu)
    require(bool(minima), "No menu covers the residual")
    return {
        "subsets_tested": 1 << len(directions),
        "minimum_size": len(minima[0]),
        "minimum_menus": minima,
        "covering_menus_by_size": dict(sorted(by_size.items())),
        "losses_on_removal": [
            {"direction": direction, "cores": removed[direction]} for direction in directions
        ],
        "cores_covered_by_3_minus_4": sorted(d for d, active in incidence.items() if (3, -4) in active),
    }


def controls():
    # A valid prime for the pair (23,3) still cannot witness a zero form.
    require(form_test(547, 2 * 23 + 3 * 3, 11), "Positive control failed")
    require(not form_test(547, 3 * 23 - 23 * 3, 11), "Zero form was accepted")
    # d = 1² + 2·9², and 5 divides 1+9 with 4·5²<d, but -d is nonsplit.
    require(not form_test(163, 1 + 9, 5), "Nonsplit prime was accepted")
    require(not allowed_size(4 * 3 * 3, 3) and allowed_size(4 * 3 * 3 + 1, 3),
            "The strict size boundary was lost")


def table(columns, rows):
    buffer = StringIO(newline="")
    writer = csv.writer(buffer, delimiter="\t", lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
    return buffer.getvalue()


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=True) + "\n"


def replay(directory):
    controls()
    best, rescued, survivors, directions, transcript = standard_census()
    signed = signed_primitive_directions()
    require(len(directions) == 24 and len(signed) == 48, "Wrong signed direction inventory")
    canonical = {(u, v) for _, u, v in directions}
    require(canonical == {(u, v) if u > 0 or (u == 0 and v > 0) else (-u, -v) for u, v in signed},
            "Prime and form enumerators disagree on the canonical directions")
    exact_height_four = tuple((u, v) for h, u, v in directions if h == 4)
    cases = sorted(set(rescued + survivors + (547,)))
    primes = odd_primes_through(isqrt((max(cases) - 1) // 4))
    incidence = {}
    ledger = []
    roster = []
    for d in cases:
        factors = tuple(factorization(d))
        require(d % 8 == 3 and all(e == 1 and p % 8 in (1, 3) for p, e in factors),
                f"Core {d} is not admissible")
        pairs = boundary_by_b(d)
        alternate = boundary_by_a(d)
        require(pairs and pairs == alternate, f"Boundary pair mismatch at {d}")
        actual = factor_first(d, pairs, directions)
        independent = prime_first(d, alternate, signed, primes)
        require(actual == independent, f"Tuple symmetric difference at {d}: {actual ^ independent}")
        local_character_checks(actual)
        height = min((row.height for row in actual), default=5)
        require(height == best[(d - 3) // 8], f"Wrong minimum at {d}")
        roster.append({
            "core": d, "prime_factors": [p for p, _ in factors],
            "boundary_pairs": sorted(pairs), "complete_tuple_count": len(actual),
            "minimum_height": height if height <= 4 else None,
        })
        for control in KNOWN:
            if control[0] == d:
                require(any(row[:6] == control for row in actual), f"Baseline tuple omitted: {control}")
        if d in rescued:
            require(d > 627 and all(row.height == 4 for row in actual), f"Not an S8 residual at {d}")
            incidence[d] = {(row.u, row.v) for row in actual}
            ledger.extend(actual)
    menu = indexed_menus(incidence, exact_height_four)
    files = {
        "residual.tsv": table(("d", "min_height"), ((d, 4) for d in rescued)),
        "witnesses.tsv": table(Witness._fields, sorted(ledger)),
        "incidence.tsv": table(("d", *(f"({u},{v})" for u, v in exact_height_four)),
                               ((d, *(int(pair in incidence[d]) for pair in exact_height_four)) for d in rescued)),
        "menus.json": json_text(menu),
    }
    receipt = {
        "baseline_commit": PIN,
        "baseline_script_sha256": BASELINE_SHA,
        "baseline_transcript_sha256": sha256(transcript.encode()).hexdigest(),
        "baseline_assertions_and_transcript": "PASS",
        "limit": LIMIT,
        "python_version": platform.python_version(),
        "core_residual_count": len(rescued),
        "residual_tuple_count": len(ledger),
        "height_four_unwitnessed": survivors,
        "prime_first_vs_factor_first_complete_sets": "PASS",
        "compared_core_count": len(cases),
        "known_witness_membership": "PASS",
        "adverse_controls": ["zero form", "nonsplit prime", "strict size equality"],
        "core_roster": roster,
        "output_sha256": {name: sha256(data.encode()).hexdigest() for name, data in files.items()},
    }
    files["comparison.json"] = json_text(receipt)
    directory.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        with (directory / name).open("xb") as stream:
            stream.write(data.encode())
    print(transcript, end="")
    print(f"Compared complete canonical tuple sets at {len(cases)} cores.", file=sys.stderr)
    print(f"Recovered {len(rescued)} height-four cores and {len(ledger)} residual tuples.", file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="directory for newly produced files")
    replay(parser.parse_args().output)
