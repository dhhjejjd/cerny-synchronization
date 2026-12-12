import Std
namespace Cycle105

theorem cutoff (a b c : Nat)
    (h : (a = 3 ∧ b = 7 ∧ c = 5) ∨
         (a = 7 ∧ b = 5 ∧ c = 3) ∨ (a = 3 ∧ b = 5 ∧ c = 7)) :
    15 + 5 < c*(a+b) ∧ c*(a+b) ≤ 15 + 41 := by
  rcases h with ⟨rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl⟩ | ⟨rfl,rfl,rfl⟩ <;> decide

theorem residue_coverage (L x : Nat) (h : 151 ≤ L) :
    46 + (x % 105) < L := by omega

theorem representative (L : Nat) (h : 151 ≤ L) :
    151 ≤ 151 + (L-151)%105 ∧ 151 + (L-151)%105 ≤ 255 ∧
    (151 + (L-151)%105)%105 = L%105 := by omega

theorem budget (n D d u : Nat) (hd : 1 ≤ d) (hle : d ≤ D)
    (hn : D < n) (hu : u ≤ D-d+1) :
    u + (d-1) ≤ D ∧ 1 + (n-D-1) + u + (d-1) ≤ n := by omega

theorem residue_sign (z K L : Int) (hz : 46 ≤ z) (hu : z < L)
    (hk : 0 ≤ K) (hh : K ≤ 45) (s : Int) :
    (z + s*L - K ≥ 0 ↔ s ≥ 0) := by
  have hl : L > 0 := by omega
  by_cases hs : 0 ≤ s
  · have := Int.mul_nonneg hs (Int.le_of_lt hl)
    omega
  · have hs' : s ≤ -1 := by omega
    have := Int.mul_le_mul_of_nonneg_right hs' (Int.le_of_lt hl)
    rw [Int.neg_mul, Int.one_mul] at this
    omega
end Cycle105
