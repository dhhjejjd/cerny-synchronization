import Std
namespace TwoTests

theorem cell_gain (k x : Nat) (hk : 2 ≤ k) (hx : k ∣ x) :
    ¬ k ∣ x + 1 := by
  intro h
  have h1 : k ∣ 1 := (Nat.dvd_add_right hx).mp h
  have := Nat.le_of_dvd (by decide : 0 < 1) h1
  omega

theorem split_budget (n D m l g t u : Nat)
    (hl : g < l) (ht : 1 ≤ t) (htm : t ≤ m)
    (hd : D = m+l-g) (hn : D < n) (hu : u ≤ m-t+1) :
    1 + (l-g-1) + u + (t-1) ≤ D ∧
    1 + (n-D-1) + (1 + (l-g-1) + u + (t-1)) ≤ n := by omega

theorem initial_budget (n D : Nat) (hd : 1 ≤ D) (hn : D < n) :
    1 + (n-D-1) + (1 + (D-1)) = n := by omega

theorem hist_loss (A x : Nat) (ha : 3 ≤ A) (hx : A ∣ x) :
    ¬ A ∣ x + 2 := by
  intro h
  have h2 : A ∣ 2 := (Nat.dvd_add_right hx).mp h
  have := Nat.le_of_dvd (by decide : 0 < 2) h2
  omega
end TwoTests
