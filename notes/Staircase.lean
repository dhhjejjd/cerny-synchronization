import Std
namespace Staircase

theorem growth (d D : Nat) (hle : d ≤ D) :
    D < d + (D-d+1) := by omega

theorem budget (n D d u : Nat) (hd : 1 ≤ d) (hle : d ≤ D)
    (hn : D < n) (hu : u ≤ D-d+1) :
    u + (d-1) ≤ D ∧ 1 + (n-D-1) + u + (d-1) ≤ n := by omega

theorem axis (p B i j : Nat) (cp : Nat.gcd p B = 1)
    (hp : 2 ≤ p) (hb : 1 ≤ B) (h : B = i*B + j*p) :
    i = 1 ∧ j = 0 := by
  have hpos : 0 < i := by
    apply Nat.pos_of_ne_zero
    intro hz
    have hi : i = 0 := by omega
    rw [hi, Nat.zero_mul, Nat.zero_add] at h
    have hd : p ∣ B := h.symm ▸ Nat.dvd_mul_left p j
    have he : Nat.gcd p B = p := Nat.gcd_eq_left hd
    omega
  have h1 := Nat.mul_le_mul_right B hpos
  rw [Nat.one_mul] at h1
  have hj : j*p = 0 := by omega
  have hj0 : j = 0 := by
    rcases Nat.mul_eq_zero.mp hj with h | h <;> omega
  have hi : i*B = 1*B := by omega
  exact ⟨Nat.mul_right_cancel hb hi,hj0⟩

theorem unique_two (p B : Nat) (hp : 3 ≤ p) (hb : 3 ≤ B) :
    0 < 2 ∧ 2 < B ∧ ¬ p ∣ 1 := by
  refine ⟨by decide, by omega, ?_⟩
  intro h
  have := Nat.le_of_dvd (by decide : 0 < 1) h
  omega
end Staircase

