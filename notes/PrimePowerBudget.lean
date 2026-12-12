import Std
namespace PrimePowerBudget

theorem pair_cost (n cheap dear G H : Nat)
    (count : H ≤ G) (one : cheap ≤ n) (two : cheap + dear ≤ 2*n) :
    G*cheap + H*dear ≤ (G+H)*n := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le count
  have a := Nat.mul_le_mul_left H two
  have b := Nat.mul_le_mul_left r one
  rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm H 2, Nat.mul_assoc] at a
  simp only [Nat.add_mul]
  omega

theorem inactive (n q : Nat) (h : 2*q ≤ n) :
    q ≤ n ∧ q + (n+q-1) ≤ 2*n := by omega

theorem mixed (n m r : Nat) (h : 2*r ≤ m) (hm : m ≤ n) :
    n-m+r ≤ n ∧ (n-m+r) + (n+r-1) ≤ 2*n := by omega

theorem split (n m t : Nat) (ht : 1 ≤ t) (hm : t ≤ m) (hn : m < n) :
    1 + (n-m-1) + (m-t+1) + (t-1) = n := by omega

theorem slots (n q : Nat) (h : 2*q ≤ n) (hq : 1 ≤ q) :
    q-1 ≤ n-q-1 ∧ (n-q-1)+(q-1) = n-2 := by omega

theorem square (n : Nat) (h : 2 ≤ n) :
    1 + (n-2)*n = (n-1)^2 := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le h
  simp [Nat.add_comm 2 r, Nat.pow_two, Nat.add_mul, Nat.mul_add]
  <;> omega
end PrimePowerBudget

