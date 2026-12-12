import Std
namespace ReflectionSpan

theorem direct (n : Nat) (hn : 1 ≤ n) : 1 + (n-1) = n := by omega

theorem split (n m t k : Nat) (ht : 1 ≤ t) (hm : t ≤ m) (hn : m < n)
    (hk : k ≤ m-t+1) :
    1 + (n-m-1) + k + (t-1) ≤ n := by omega

theorem quotient (n m r d : Nat) (hr : r ≤ m) (hm : 2*m ≤ n)
    (hd : 1 ≤ d) (hdr : d < r) :
    r-d + (r-1) ≤ n := by omega

theorem square (n : Nat) (hn : 2 ≤ n) :
    1 + (n-2)*n = (n-1)^2 := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hn
  simp [Nat.add_comm 2 r, Nat.pow_two, Nat.add_mul, Nat.mul_add]
  <;> omega
end ReflectionSpan
