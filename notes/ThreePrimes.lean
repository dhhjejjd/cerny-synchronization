import Std
namespace ThreePrimes

-- A downward closed relation between levels on the two other chains.
def Down (E : Nat → Nat → Prop) :=
  ∀ {i j a b}, E i j → a ≤ i → b ≤ j → E a b

-- x has neighbours through u on chain Y and v on Z.
-- y has neighbours through s on X and w on Z.
theorem top_choice (XZ YZ : Nat → Nat → Prop)
    (dx : Down XZ) (dy : Down YZ)
    (x y u v s w : Nat) (hu : u ≤ y) (hs : s ≤ x)
    (hx : XZ x v) (hy : YZ y w) :
    YZ u v ∨ XZ s w := by
  rcases Nat.le_total v w with h | h
  · exact Or.inl (dy hy hu h)
  · exact Or.inr (dx hx hs h)

theorem interior (H B : Nat) (pos : 0 < H) (bound : 3*H ≤ B) :
    0 < H+1 ∧ H+1 < B := by omega

theorem increment (p c d : Nat) (hc : c ≤ d) :
    d + (p-1)*c = d + (p*c-c) ∧ c ≤ d := by
  rw [Nat.sub_mul,Nat.one_mul]
  exact ⟨rfl,hc⟩

theorem forbidden (p : Nat) (hp : 3 ≤ p) : ¬p ∣ 1 := by
  intro h
  have := Nat.le_of_dvd (by decide : 0 < 1) h
  omega
end ThreePrimes

