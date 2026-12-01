"""Reproduce the finite A343099 structural checks with Python and PARI/GP."""
from ast import literal_eval
from math import gcd, isqrt, prod
import re
import subprocess

EXCEPTIONS = {3, 11, 19, 27, 43, 51, 67, 99, 123, 163, 187, 267, 627}


def positive_triples(n):
    triples = []
    for x in range(1, isqrt(n // 3) + 1, 2):
        for y in range(x, isqrt((n - x*x) // 2) + 1, 2):
            remainder = n - x*x - y*y
            z = isqrt(remainder)
            if z >= y and z % 2 == 1 and z*z == remainder:
                triples.append((x, y, z))
    return triples


def reduced_forms(discriminant):
    forms = []
    for a in range(1, isqrt(-discriminant // 3) + 1):
        for b in range(-a, a + 1):
            c, remainder = divmod(b*b - discriminant, 4*a)
            if remainder or a > c or gcd(a, b, c) != 1:
                continue
            if b < 0 and (abs(b) == a or a == c):
                continue
            forms.append((a, b, c))
    return forms


def prime_factors(n):
    factors = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            factors.append(p)
        while n % p == 0:
            n //= p
    return factors + ([n] if n > 1 else [])


def run_gp(commands):
    output = subprocess.run(['gp', '-q', '-f'], text=True, input='\n'.join(commands) + '\n',
                            check=True, capture_output=True)
    assert not output.stderr.strip(), output.stderr
    return output.stdout.splitlines()


def composition_orders(forms):
    commands = []
    for a, b, c in forms:
        commands.append(f'f=Qfb({a},{b},{c}); print(qfbred(qfbcomp(f,f))); print(qfbred(qfbcomp(qfbcomp(f,f),f)))')
    reduced = [tuple(map(int, re.fullmatch(r'Qfb\((-?\d+), (-?\d+), (-?\d+)\)', row).groups()))
               for row in run_gp(commands)]
    return [1 if form == forms[0] else 2 if square == forms[0] else 3 if cube == forms[0] else None
            for (form, square, cube) in zip(forms, reduced[::2], reduced[1::2], strict=True)]


def main():
    tested = sorted(EXCEPTIONS | {35, 59})
    forms = {n: reduced_forms(-n) for n in tested}
    class_numbers = literal_eval(run_gp([f'print(vector({len(tested)},i,qfbclassno(-{tested}[i])))'])[0])
    assert class_numbers == [len(forms[n]) for n in tested]
    assert composition_orders(forms[627]) == [1, 2, 2, 2]
    assert composition_orders(forms[59]) == [1, 3, 3]
    expected_examples = {627: (4, 4, 4, 0), 35: (2, 2, 0, 1), 59: (3, 1, 1, 1)}
    expected_signed_counts = {3: (8, 8), 27: (32, 24), 99: (72, 48)}
    print('n  h  g  B  R  all-equal  signed  primitive  positive triples')
    for n in tested:
        triples = positive_triples(n)
        pairs = sum(len(set(triple)) == 2 for triple in triples)
        distinct = sum(len(set(triple)) == 3 for triple in triples)
        constant = sum(len(set(triple)) == 1 for triple in triples)
        signed = 24*pairs + 48*distinct + 8*constant
        primitive = sum({1: 8, 2: 24, 3: 48}[len(set(triple))] for triple in triples if gcd(*triple) == 1)
        factors = prime_factors(n)
        squarefree = prod(factors) == n
        genus = 2**(len(factors)-1) if squarefree else '-'
        if n in expected_examples:
            assert (len(forms[n]), genus, pairs, distinct) == expected_examples[n]
        if n in expected_signed_counts:
            assert (signed, primitive) == expected_signed_counts[n]
        print(f'{n:3} {len(forms[n]):2} {genus:>2} {pairs:2} {distinct:2} {constant:9} {signed:7} {primitive:10}  {triples}')
    failures = set()
    checked = 0
    for n in range(3, 628, 8):
        types = [len(set(triple)) for triple in positive_triples(n)]
        distinct = types.count(3)
        if distinct == 0:
            failures.add(n)
        factors = prime_factors(n)
        if n > 3 and prod(factors) == n:
            h = len(reduced_forms(-n))
            genus = 2**(len(factors)-1)
            repeated = genus if all(p % 8 in (1, 3) for p in factors) else 0
            assert types.count(2) == repeated and h == 2*distinct + repeated
            assert (distinct == 0) == (h == genus and repeated == genus)
            checked += 1
    assert failures == EXCEPTIONS
    assert (5, 7, 13) in positive_triples(3*9**2)
    assert (1, 7, 29) in positive_triples(11*9**2)
    print(f'Checked every n ≡ 3 (mod 8) through 627, including {checked} squarefree n > 3.')
    print('All 15 PARI class numbers match. Composition orders at -627: [1,2,2,2]; at -59: [1,3,3].')


if __name__ == '__main__':
    main()
