# A343099 finite complement: exact computational audit

Date: 2026-12-01. Research baseline: `CheyLoveday/formal-conjectures@177f0f9b26554526ea2d5ddfee21f6393fcf6cef` (`codex/a343099-completion`). These files were created during the chat audit; they are not yet committed to the research repository or Lean-certified.

## Exact scope

No integer d in [100000000,1000000000000) satisfies all of these necessary conditions for a squarefree bad core:

* d mod 8 = 3;
* for every tested odd prime p <= 131, no nonzero r mod p has r^2+d = 0 mod p;
* if a tested prime p divides d, then p mod 8 is 1 or 3;
* the final 38 candidates have explicit nonzero split roots at primes <= 163, which contradict the same no-small-split condition.

No squarefreeness test is used, and no restriction on divisors outside the tested prime list is assumed. The enumeration covers a superset of the actual LargeBad population. For all tested primes, 4*p*p < 10^8 <= d. The native quaternion theorem supplies both necessary conditions on squarefree bad cores. This computational result is not an unconditional proof for d >= 10^12.

## Coverage and distinct checks

The first C++ program constructs allowed residues by removing explicit nonzero squares modulo each prime. Starting with {3} modulo 8, for each new prime p it tests the p possible lifts a+kM, k=0,...,p-1 of each old residue. Coprimality and CRT imply this exhausts the new allowed residue classes exactly once. For the resulting wheel M=892371480, every d in the interval satisfying the wheel conditions has one unique residue a in [0,M) and d=a+kM. The integer clipping enumerates exactly the interval. All arithmetic uses unsigned 64-bit integers with values far below overflow. Remaining prime filters use exact integer remainders. The output has 38 survivors.

The second program independently constructs allowed masks using Euler's criterion, builds a different wheel using explicit CRT inverses (omitting 19 and including 29), and enumerates block-first with binary-search clipping. It returns the same 38-member sorted roster. Neither program uses floating point for arithmetic tests.

`residual_witnesses.csv` gives a split prime and a nonzero root for each survivor; all 38 are excluded. `verify_receipts.py` checks roster equality, all antecedent residue tests for the survivors, all witness equations and size guards, a deliberately false witness, positive/adverse guards, and the exact rational budgets from the associated analytic audit. It does not itself prove the enumerators' completeness; the CRT argument above is needed and will have to be formalized for kernel certification.

## Reproduce

```sh
g++ -O3 -std=c++17 -Wall -Wextra residue_audit.cpp -o residue_audit
./residue_audit 23 1 > residue_audit_23.log
g++ -O3 -std=c++17 -Wall -Wextra residue_audit_independent.cpp -o residue_audit_independent
./residue_audit_independent > residue_audit_independent.log
python3 verify_receipts.py
```

Original elapsed times are in the logs; they are not performance guarantees. The receipt verifier uses only Python's standard library. The source, two full run outputs, witness table and verifier are preserved here. No Lean execution occurred. For production intake, preserve these bytes and run the project-approved Modal/odProof path; require an exact finite coverage theorem rather than treating the 38-row witness list as a proof of exhaustive coverage.

## Relation to closure

This pays the finite complement only. The proposed large-core contradiction uses normalized quaternion split-prime packing and an explicit inert-prime mass estimate. The general proof and external source qualification remain open in the native Lean tree. The existing upstream A004432 proof contains corresponding packing, determinant, prime-mass and factor-sieve suppliers; distinguish a source-qualified hybrid from independent reconstruction. Neither the upstream classification nor a conditional wrapper may be used circularly to discharge LargeBad.
