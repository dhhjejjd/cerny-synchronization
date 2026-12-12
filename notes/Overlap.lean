import Std
namespace Overlap

theorem hist_loss (A before after : Nat) (ha : 3 ≤ A)
    (hb : A ∣ before) (eq : before = after + 2) : ¬ A ∣ after := by
  intro h
  rw [eq] at hb
  have d : A ∣ 2 := (Nat.dvd_add_right h).mp hb
  have := Nat.le_of_dvd (by decide : 0 < 2) d
  omega

theorem sparse (side count : Nat) (hs : 3 ≤ side)
    (hc : 2 ≤ count) : 4 < side * count := by
  have := Nat.mul_le_mul hs hc
  omega

theorem mixed_budget (n D : Nat) (hd : 1 ≤ D) (hn : D < n) :
    1 + (n-D-1) + 1 + (D-1) = n := by omega

theorem row_budget (n D m l g : Nat) (hg : g < l) (hm : 1 ≤ m)
    (hd : D = m + l - g) (hn : D < n) :
    1 + (n-D-1) + (2 + (l-g-1)) + (m-1) = n := by omega

theorem quotient_budget (n m : Nat) (h : 2*m ≤ n) :
    2*m-2 ≤ n := by omega
end Overlap
