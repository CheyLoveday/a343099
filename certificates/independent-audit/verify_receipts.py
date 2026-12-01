from pathlib import Path
from fractions import Fraction
from math import prod, isqrt
import csv
ROOT=Path(__file__).resolve().parent

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def roster(name):
    return sorted(int(s.split('=')[1]) for s in (ROOT/name).read_text().splitlines() if s.startswith('survivor='))

A=roster('residue_audit_23.log'); B=roster('residue_audit_independent.log')
assert A==B and len(A)==len(set(A))==38
with (ROOT/'residual_witnesses.csv').open() as f:
    rows=list(csv.DictReader(f))
assert sorted(int(row['d']) for row in rows)==A
for row in rows:
    d,p,r=map(int,(row['d'],row['p'],row['r']))
    assert 10**8<=d<10**12 and d%8==3
    # Verify each roster member satisfies all previous tests.
    for q in range(3,132,2):
        if prime(q):
            assert not any((u*u+d)%q==0 for u in range(1,q))
            assert d%q!=0 or q%8 in (1,3)
    assert prime(p) and 131<p<=163 and 0<r<p and (r*r+d)%p==0 and 4*p*p<d
# An intentionally wrong witness must fail its congruence.
d,p,r=map(int,(rows[0]['d'],rows[0]['p'],rows[0]['r']))
assert (d+(r+1)**2)%p!=0
# Known positive/adverse controls: 11 has root witness at p=3 but the size guard fails;
# 59 has root witness at p=3 and the size guard holds.
assert (1+11)%3==0 and not 4*3**2<11
assert (1+59)%3==0 and 4*3**2<59
F=Fraction
s=sum((F(1,j*j) for j in range(1,21)),F(0))+F(1,21)-F(1,1001)
assert s>F(41,25)
assert F('1.612')-F('.47')-F('2.854196')*F(2,5)==F(201,625000)
assert prod([3,11,17,19,41,43,59,67,73])==5422735839873
v=4-F('.288')-F(1,11)-F(11,5)-F(29,60)
assert v==F(15473,16500) and 24*v-F('13.288')==F(507,55)
print('PASS: matching 38-member rosters; every witness, size and sieve condition; adverse controls and exact scalar budgets.')
