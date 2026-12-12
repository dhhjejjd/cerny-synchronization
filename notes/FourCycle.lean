import Std
namespace FourCycle

-- Gluing the two outside contexts along disjoint dependency sets.
theorem glue {I X : Type} (A B : I → Prop) [DecidablePred A]
    (disjoint : ∀ i, A i → B i → False)
    (L R : (I → X) → Prop)
    (localL : ∀ x y, (∀ i, A i → x i = y i) → L x → L y)
    (localR : ∀ x y, (∀ i, B i → x i = y i) → R x → R y)
    (left : ∃ x, L x) (right : ∃ y, R y) :
    ∃ z, L z ∧ R z := by
  obtain ⟨x,hx⟩ := left
  obtain ⟨y,hy⟩ := right
  let z := fun i => if A i then x i else y i
  refine ⟨z, localL x z ?_ hx, localR y z ?_ hy⟩
  · intro i h
    simp [z,h]
  · intro i h
    have ha : ¬ A i := fun a => disjoint i a h
    simp [z,ha]

-- On the selected two levels of each coordinate, absent edges
-- make the first difference depend only on b and the last only on c.
theorem incompatible (F : Bool → Bool → Bool → Bool → Int)
    (L R : Bool → Int)
    (rangeF : ∀ a b c d, 0 ≤ F a b c d ∧ F a b c d ≤ 1)
    (left : ∀ b c d, F true b c d - F false b c d = L b)
    (right : ∀ a b c, F a b c true - F a b c false = R c)
    (ab : L true ≠ L false) (cd : R true ≠ R false) : False := by
  have hl : ∃ b, L b ≠ 0 := by
    by_cases h : L true = 0
    · exact ⟨false,by omega⟩
    · exact ⟨true,h⟩
  have hr : ∃ c, R c ≠ 0 := by
    by_cases h : R true = 0
    · exact ⟨false,by omega⟩
    · exact ⟨true,h⟩
  obtain ⟨b,hb⟩ := hl
  obtain ⟨c,hc⟩ := hr
  have := left b c false
  have ll := left b c true
  have rr := right false b c
  have a0 := rangeF false b c false
  have a1 := rangeF false b c true
  have a2 := rangeF true b c false
  have a3 := rangeF true b c true
  omega
end FourCycle
