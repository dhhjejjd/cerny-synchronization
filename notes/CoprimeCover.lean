import Std
namespace CoprimeCover

theorem no_switch (a b m l : Nat) (ha : 0 < a) (ham : a < m)
    (cop : Nat.gcd m l = 1) (eq : a*l = b*m) : False := by
  have h : m ∣ Nat.gcd (a*m) (a*l) := by
    apply Nat.dvd_gcd
    · exact Nat.dvd_mul_left m a
    · rw [eq]
      exact Nat.dvd_mul_left m b
  rw [Nat.gcd_mul_left, cop, Nat.mul_one] at h
  have := Nat.le_of_dvd ha h
  omega

theorem split (n D m t k : Nat) (ht : 1 ≤ t) (hm : t ≤ m)
    (hD : m ≤ D) (hn : D < n) (hk : k ≤ m-t+1) :
    1 + (n-D-1) + k + (t-1) ≤ n-D+m ∧ n-D+m ≤ n := by omega

theorem quotient (n m r : Nat) (hr : r ≤ m) (hm : 2*m ≤ n) :
    2*r-2 ≤ 2*m-2 ∧ 2*m-2 ≤ n := by omega
end CoprimeCover
