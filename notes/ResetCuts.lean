import Std
namespace ResetCuts

-- Distinct adjacent difference signatures prevent monochromaticity
-- on a binary transversal, including the complementary case.
theorem separates {I : Type} (x y : I → Bool) (i j : I)
    (d : (x i ^^ x j) ≠ (y i ^^ y j)) :
    (x i ^^ y i) ≠ (x j ^^ y j) := by
  revert d
  generalize x i = a
  generalize y i = b
  generalize x j = c
  generalize y j = e
  cases a <;> cases b <;> cases c <;> cases e <;> decide

-- For a shortest reset, even a replacement shorter by one is impossible.
theorem no_shortcut (L i j k : Nat)
    (h : i < j) (hj : j ≤ L) (hk : k < j-i) :
    i+k+(L-j) < L := by omega

-- Arithmetic of the four-letter example at k=8.
theorem check16 :
    (8:Nat)*(2*8-1)-1 < 2^(8-1) ∧ 2^(8-1)+1 < (2*8-1)^2 := by decide

-- A trace-zero dimension budget for the internal cuts.
theorem budget (d L : Nat) (hl : 1 ≤ L) (hd : 1 ≤ d)
    (h : L-1 ≤ d*d-1) : L ≤ d^2 := by
  rw [Nat.pow_two]
  have := Nat.mul_le_mul hd hd
  omega
end ResetCuts
