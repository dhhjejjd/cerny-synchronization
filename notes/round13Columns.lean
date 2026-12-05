import Std
namespace Cerny.TripleColumns
variable {Q : Type}
theorem distinguish_three (root : Q) (a b c : Q → Bool)
    (ra : a root=b root) (rb : b root=c root)
    (ab : a ≠ b) (bc : b ≠ c) (ac : a ≠ c) :
    ∃ x y : Q, x ≠ root ∧ y ≠ root ∧
      (a x,a y) ≠ (b x,b y) ∧ (a x,a y) ≠ (c x,c y) ∧ (b x,b y) ≠ (c x,c y) := by
  classical
  have sep (f g : Q → Bool) (diff : f ≠ g) : ∃ x, f x ≠ g x := by
    apply Classical.byContradiction
    intro no
    exact diff (funext (fun x => Classical.byContradiction (fun h => no ⟨x,h⟩)))
  obtain ⟨x,hx⟩ := sep a b ab
  have xr : x ≠ root := fun e => hx (e ▸ ra)
  by_cases ax : a x=c x
  · obtain ⟨y,hy⟩ := sep a c ac
    refine ⟨x,y,xr,fun e => hy (e ▸ ra.trans rb),?_,?_,?_⟩ <;> grind
  · obtain ⟨y,hy⟩ := sep b c bc
    refine ⟨x,y,xr,fun e => hy (e ▸ rb),?_,?_,?_⟩ <;> grind

#print axioms distinguish_three
end Cerny.TripleColumns
