import PrimeMassTarget

namespace A343099PrimeMassRegistration

def IsSumThreeDistinctOddSquares (n : ℕ) : Prop :=
  ∃ a b c : ℕ, a < b ∧ b < c ∧ n = (2 * a + 1) ^ 2 + (2 * b + 1) ^ 2 + (2 * c + 1) ^ 2

/-- The numbers `≡ 3 (mod 8)` conjectured not to be sums of three distinct odd squares. -/
def exceptions : Finset ℕ := {3, 11, 19, 27, 43, 51, 67, 99, 123, 163, 187, 267, 627}

def Target : Prop :=
  ∀ n : ℕ, n % 8 = 3 → (IsSumThreeDistinctOddSquares n ↔ n ∉ exceptions)

theorem «matches» : Target := A343099.solution

#print axioms «matches»

end A343099PrimeMassRegistration
