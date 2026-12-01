import Assembly
import Mathlib.Tactic.NormNum

namespace A343099.RegisteredSpec

def IsSumThreeDistinctOddSquares (n : ℕ) : Prop :=
  ∃ a b c : ℕ, a < b ∧ b < c ∧ n = (2 * a + 1) ^ 2 + (2 * b + 1) ^ 2 + (2 * c + 1) ^ 2

def exceptions : Finset ℕ := {3, 11, 19, 27, 43, 51, 67, 99, 123, 163, 187, 267, 627}

def MainType : Prop :=
  ∀ n : ℕ, n % 8 = 3 → (IsSumThreeDistinctOddSquares n ↔ n ∉ exceptions)

end A343099.RegisteredSpec
