import Std

namespace BoundedReplacements

-- The automaton argument supplies one of these numerical cases.
theorem budget (H i j d u t p L : Nat)
    (casesH :
      (j = H + p ∧ H + p ≤ i + d) ∨
      (j ≤ L ∧ L ≤ i + d) ∨
      (j = H + p ∧ H ≤ i ∧ p ≤ d) ∨
      (i = H + u*H + t ∧ j = H + u*H + p ∧ p ≤ t + d) ∨
      (i = H + u*H + t ∧ j ≤ H + (u+1)*H + p ∧ H + p ≤ d + t)) :
    j ≤ i + d := by
  rw [Nat.add_mul u 1 H, Nat.one_mul] at casesH
  omega

theorem jump (H b r : Nat) (hb : 1 ≤ b) (hr : 0 < r) :
    H < b*H + r := by
  have h := Nat.mul_le_mul_right H hb
  rw [Nat.one_mul] at h
  omega

def cap (k : Nat) := (2*k+1)*(k+1)

theorem deficient (k : Nat) (hk : 9 ≤ k) : cap k < 2^(k-1) := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hk
  clear hk
  induction m with
  | zero => decide
  | succ m ih =>
    let k := 9 + m
    have hk : 9 ≤ k := by unfold k; omega
    change cap (k+1) < 2^(k+1-1)
    change cap k < 2^(k-1) at ih
    have h : cap (k+1) ≤ cap k + cap k := by
      unfold cap
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
      have h' := Nat.mul_le_mul_left (2*k) hk
      rw [Nat.mul_assoc 2 k k] at *
      omega
    rw [show k+1-1 = k-1+1 by omega, Nat.pow_succ]
    omega

end BoundedReplacements


