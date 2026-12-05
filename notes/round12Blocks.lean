import Std

namespace Cerny.Block
variable {Q A : Type} (step : Q → A → Q)

def run (x : Q) (w : List A) : Q := w.foldl step x
def Image (S : Q → Prop) (u : List A) (x : Q) : Prop :=
  ∃ s, S s ∧ run step s u = x
def Resets (S : Q → Prop) (u : List A) : Prop :=
  ∀ x y, S x → S y → run step x u = run step y u
def InjectiveOn (S : Q → Prop) (u : List A) : Prop :=
  ∀ x y, S x → S y → run step x u = run step y u → x = y
def Uniform (S : Q → Prop) : Prop :=
  ∀ u, InjectiveOn step S u ∨ Resets step S u

theorem append_run (x : Q) (u v : List A) :
    run step x (u ++ v) = run step (run step x u) v := by
  simp [run,List.foldl_append]

theorem pair_language {S : Q → Prop} (hs : Uniform step S)
    {x y : Q} (hx : S x) (hy : S y) (ne : x ≠ y) (w : List A) :
    Resets step S w ↔ run step x w = run step y w := by
  constructor
  · exact fun r => r x y hx hy
  · intro eq
    rcases hs w with inj | reset
    · exact False.elim (ne (inj x y hx hy eq))
    · exact reset

theorem shared_pair {S T : Q → Prop} (hs : Uniform step S) (ht : Uniform step T)
    {x y : Q} (sx : S x) (sy : S y) (tx : T x) (ty : T y) (ne : x ≠ y) (w : List A) :
    Resets step S w ↔ Resets step T w :=
  (pair_language step hs sx sy ne w).trans (pair_language step ht tx ty ne w).symm

theorem derivative (S : Q → Prop) (u v : List A) :
    Resets step (Image step S u) v ↔ Resets step S (u ++ v) := by
  constructor
  · intro reset x y hx hy
    simpa only [append_run] using reset _ _ ⟨x,hx,rfl⟩ ⟨y,hy,rfl⟩
  · intro reset x y hx hy
    obtain ⟨p,hp,rfl⟩ := hx
    obtain ⟨q,hq,rfl⟩ := hy
    simpa only [append_run] using reset p q hp hq

theorem uniform_image {S : Q → Prop} (hs : Uniform step S) (u : List A) :
    Uniform step (Image step S u) := by
  intro v
  rcases hs (u ++ v) with hi | hr
  · left
    intro x y hx hy eq
    obtain ⟨p,hp,rfl⟩ := hx
    obtain ⟨q,hq,rfl⟩ := hy
    have := hi p q hp hq (by simpa only [append_run] using eq)
    rw [this]
  · exact Or.inr ((derivative step S u v).mpr hr)

theorem transported_language {S T : Q → Prop}
    (eq : ∀ w, Resets step S w ↔ Resets step T w) (u v : List A) :
    Resets step (Image step S u) v ↔ Resets step (Image step T u) v :=
  (derivative step S u v).trans ((eq (u ++ v)).trans (derivative step T u v).symm)

#print axioms shared_pair
#print axioms uniform_image
#print axioms transported_language
end Cerny.Block
namespace Cerny.Block
variable {Q A : Type} (step : Q → A → Q)

private theorem cut_count (xs : List Q) (p : Q → Bool) :
    (xs.filter p).length + (xs.filter (fun x => !p x)).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih => cases h : p a <;> simp [h] <;> omega

-- carrier is the current image, not the original state set.
-- target enumerates its actual distinct images after this very word.
theorem kill_cardinality (carrier block target : List Q)
    (bu : block ⊆ carrier) (nb : block.Nodup) (nt : target.Nodup)
    (x : Q) (hx : x ∈ block) (u : List A)
    (kills : Resets step (fun y => y ∈ block) u)
    (actual : ∀ y ∈ target, ∃ q ∈ carrier, run step q u = y) :
    target.length + block.length ≤ carrier.length + 1 := by
  classical
  let inside := carrier.filter (fun a => decide (a ∈ block))
  let out := carrier.filter (fun a => !decide (a ∈ block))
  have sub : block ⊆ inside := by
    intro a ha
    exact List.mem_filter.mpr ⟨bu ha,by simp [ha]⟩
  have size := nb.length_le_of_subset sub
  have imsub : target ⊆ run step x u :: out.map (fun a => run step a u) := by
    intro y hy
    obtain ⟨q,hq,rfl⟩ := actual y hy
    by_cases hm : q ∈ block
    · exact List.mem_cons.mpr (Or.inl (kills q x hm hx))
    · exact List.mem_cons.mpr (Or.inr (List.mem_map.mpr
        ⟨q,List.mem_filter.mpr ⟨hq,by simp [hm]⟩,rfl⟩))
  have ts := nt.length_le_of_subset imsub
  have partition : inside.length + out.length = carrier.length :=
    cut_count carrier (fun a => decide (a ∈ block))
  simp only [List.length_map,List.length_cons] at ts
  omega

inductive HyperPath {I : Type} (H : I → Q → Prop) : Q → Q → Prop
  | refl (x) : HyperPath H x x
  | edge (i : I) (x y : Q) (hx : H i x) (hy : H i y) : HyperPath H x y
  | join {x y z} : HyperPath H x y → HyperPath H y z → HyperPath H x z

theorem connected_kill {I : Type} (H : I → Q → Prop) (p : Q) (K : Q → Prop)
    (conn : ∀ x, K x → HyperPath H p x) (u : List A)
    (dead : ∀ i, Resets step (H i) u) :
    ∀ x, K x → run step p u = run step x u := by
  have along {x y} (path : HyperPath H x y) : run step x u = run step y u := by
    induction path with
    | refl _ => rfl
    | edge i x y hx hy => exact dead i x y hx hy
    | join _ _ h₁ h₂ => exact h₁.trans h₂
  exact fun x hx => along (conn x hx)

theorem connected_after_prefix {I : Type} (H : I → Q → Prop) (u : List A)
    {x y : Q} (h : HyperPath H x y) :
    HyperPath (fun i => Image step (H i) u) (run step x u) (run step y u) := by
  induction h with
  | refl _ => exact .refl _
  | edge i x y hx hy => exact .edge i _ _ ⟨x,hx,rfl⟩ ⟨y,hy,rfl⟩
  | join _ _ h₁ h₂ => exact .join h₁ h₂

#print axioms kill_cardinality
#print axioms connected_kill
#print axioms connected_after_prefix
end Cerny.Block

