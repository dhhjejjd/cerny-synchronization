import Std
namespace CycleObstruction

-- In an additive grid, a clean row and a clean column suffice.
theorem clean_cross {R C : Type} (v : R → C → Int)
    (rect : ∀ i j k l, v i j + v k l = v i l + v k j)
    (r : R) (c : C) (row : ∀ j, v r j = 0) (col : ∀ i, v i c = 0) :
    ∀ i j, v i j = 0 := by
  intro i j
  have h := rect i j r c
  rw [row c, col i, row j] at h
  omega

-- Surjectivity on the invariant space forces equality at collisions.
theorem collapse {X K : Type} (f : X → X) (E : (X → K) → Prop)
    (onto : ∀ v, E v → ∃ u, E u ∧ ∀ x, v x = u (f x))
    (a b : X) (eq : f a = f b) : ∀ v, E v → v a = v b := by
  intro v hv
  obtain ⟨u, _, h⟩ := onto v hv
  rw [h a, h b, eq]

theorem constants :
    2^4 * 9^15 < (11:Nat)^15 ∧ 110^3 < (1155:Nat)^2 ∧
    2^2 * 10^30 < (9:Nat)^30 * 3^5 := by decide

theorem four_primes (p q r s : Nat) (hp : 3 ≤ p)
    (hq : p + 2 ≤ q) (hr : q + 2 ≤ r) (hs : 11 ≤ s) :
    1155 ≤ p*q*r*s := by
  have hq' : 5 ≤ q := by omega
  have hr' : 7 ≤ r := by omega

  exact Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul hp hq') hr') hs
end CycleObstruction

