import Std
namespace ForestCuts

-- Numerical step of the early-cut bound when q < n.
theorem earlySmall (n q : Nat) (hn : 6 ≤ n) (hq : q < n) :
    q*(q+1) ≤ 2*(q*(n-3)) := by
  have h := Nat.mul_le_mul_left q (show q+1 ≤ (n-3)*2 by omega)
  rw [← Nat.mul_assoc, Nat.mul_comm (q*(n-3)) 2] at h
  exact h

-- Full exterior span. The number of pair complements is at most n choose 2.
theorem earlyFull (n : Nat) (hn : 6 ≤ n) :
    n*(n-1) ≤ 2*(n*(n-3)) := by
  have h := Nat.mul_le_mul_left n (show n-1 ≤ (n-3)*2 by omega)
  rw [← Nat.mul_assoc, Nat.mul_comm (n*(n-3)) 2] at h
  exact h

-- Restriction to sum-zero vectors identifies columns. Zero diagonal
-- then kills every entry, with arbitrary state type and coefficient type.
theorem lift {Q K : Type} [Zero K] (M : Q → Q → K)
    (equalCols : ∀ x y z, M x y = M x z)
    (diag : ∀ x, M x x = 0) : ∀ x y, M x y = 0 := by
  intro x y
  exact (equalCols x y x).trans (diag x)

end ForestCuts
