import round13Prepend
namespace Cerny.Shore
open Cerny.EdgeBudget
variable {Q A E : Type}
def hits (step : Q → A → Q) (shore : E → Q → Prop) (e : E) (w : List A) :=
  ∀ q, shore e (w.foldl step q)

theorem linear_to_shore (step : Q → A → Q) (shore : E → Q → Prop) (all : List E)
    (full : ∀ e, e ∈ all) (proper : ∀ e, ∃ q, shore e q)
    (closure : ∀ e a, (∀ q, shore e (step q a)) ∨ (∀ q, ¬shore e (step q a)) ∨
      ∃ f, ∀ q, shore f q ↔ shore e (step q a))
    (reset : List A) (z : Q) (hr : ∀ q, reset.foldl step q=z)
    (reach : ∀ p q, ∃ u : List A, u.foldl step p=q) (target : E) :
    ∃ w : List A, w.length ≤ all.length ∧ hits step shore target w := by
  classical
  have raw (e : E) : ∃ w : List A, hits step shore e w := by
    obtain ⟨q,hq⟩ := proper e
    obtain ⟨u,hu⟩ := reach z q
    exact ⟨reset++u,fun p => by simpa [List.foldl_append,hr,hu] using hq⟩
  have best (e : E) : ∃ w : List A, hits step shore e w ∧
      ∀ v, hits step shore e v → w.length ≤ v.length := by
    obtain ⟨w,hw⟩ := raw e
    exact least_in_family (hits step shore e) List.length w hw
  let d (e:E) := (best e).choose.length
  have down (e:E) (long : 1<d e) : ∃ f,d f+1=d e := by
    let w := (best e).choose
    have h := (best e).choose_spec
    change hits step shore e w ∧ _ at h
    have len : w.length=d e := rfl
    cases rev : w.reverse with
    | nil =>
      have eq := congrArg List.reverse rev
      simp at eq
      simp [eq] at len
      omega
    | cons a t =>
      have eq := congrArg List.reverse rev
      simp at eq
      rw [eq] at len
      simp at len
      rcases closure e a with one | zero | ⟨f,hf⟩
      · have short := h.2 [a] (fun q => one q)
        change d e ≤ 1 at short
        omega
      · have bad := h.1 z
        simp [eq,List.foldl_append] at bad
        exact False.elim (zero _ bad)
      · have ht : hits step shore f t.reverse := by
          intro p
          apply (hf _).mpr
          simpa [eq,List.foldl_append] using h.1 p
        have le := (best f).choose_spec.2 _ ht
        change d f ≤ _ at le
        have alt := h.2 ((best f).choose++[a]) (fun q => by
          simp only [List.foldl_append,List.foldl_cons,List.foldl_nil]
          exact (hf _).mp ((best f).choose_spec.1 q))
        change d e ≤ _ at alt
        simp only [List.length_append,List.length_cons,List.length_nil] at alt
        simp only [List.length_reverse] at le
        exact ⟨f,by unfold d at *; omega⟩
  have sub : List.range (d target) ⊆ all.map (fun e => d e-1) := by
    intro i hi
    obtain ⟨f,hf⟩ := intermediate d down i target (by have := List.mem_range.mp hi; omega)
    exact List.mem_map.mpr ⟨f,full _,by omega⟩
  have count := (List.nodup_range (n:=d target)).length_le_of_subset sub
  simp only [List.length_range,List.length_map] at count
  exact ⟨_,count,(best target).choose_spec.1⟩

#print axioms linear_to_shore
end Cerny.Shore

namespace Cerny.Shore
open Cerny.EdgeBudget Cerny.Pullback Cerny.Splits
variable {Q E A : Type}

theorem singleton_side (cut : E → Q → Bool) (root : Q) (start : E) (states : List Q)
    (nd : states.Nodup) (full : ∀ p,p ∈ states)
    (proper : ∀ e,∃ z,cutEdge cut e root z)
    (separating : ∀ x y, x ≠ y → ∃ e, cutEdge cut e x y)
    (lam : Lam (fun s => ∃ e, cutEdge cut e root=s)) :
    ∃ e t, ∀ p, cutEdge cut e root p ↔ p=t := by
  classical
  let shore (e:E) := cutEdge cut e root
  let elems (e:E) := states.filter (fun p => decide (shore e p))
  have mem (e:E) (p:Q) : p ∈ elems e ↔ shore e p := by simp [elems,full]
  obtain ⟨e,_,minimum⟩ := least_in_family (fun _ : E => True) (fun e => (elems e).length) start trivial
  obtain ⟨t,ht⟩ := proper e
  refine ⟨e,t,fun p => ⟨fun hp => ?_, fun eq => eq ▸ ht⟩⟩
  apply Classical.byContradiction
  intro ne
  obtain ⟨f,hf⟩ := separating p t ne
  have sides : (shore f p ∧ ¬ shore f t) ∨ (shore f t ∧ ¬ shore f p) := by
    unfold shore cutEdge at *
    cases h : cut f root <;> cases i : cut f p <;> cases j : cut f t <;> simp_all
  have L := lam (shore f) (shore e) ⟨f,rfl⟩ ⟨e,rfl⟩
  change shore e t at ht
  change shore e p at hp
  have shrink (a b : Q) (ha : shore f a) (bae : shore e a) (hb : ¬shore f b) (be : shore e b) : False := by
    have inside : Nested (shore f) (shore e) := by
      rcases L with h | h | h
      · exact h
      · exact False.elim (hb (h b be))
      · exact False.elim (h a ha bae)
    have sub : b :: elems f ⊆ elems e := by
      intro q hq
      rcases List.mem_cons.mp hq with eq | h
      · exact eq ▸ (mem _ _).mpr be
      · exact (mem _ _).mpr (inside q ((mem _ _).mp h))
    have fresh := List.nodup_cons.mpr ⟨fun h => hb ((mem _ _).mp h),List.Pairwise.filter _ nd⟩
    have h := fresh.length_le_of_subset sub
    have m := minimum f trivial
    simp at h
    omega
  rcases sides with s | s
  · exact shrink p t s.1 hp s.2 ht
  · exact shrink t p s.1 ht s.2 hp

#print axioms singleton_side
end Cerny.Shore

namespace Cerny.Shore
open Cerny.Pullback
variable {Q E A : Type}
theorem compatible_linear (step : Q → A → Q) (cut : E → Q → Bool)
    (distinct : ∀ e f, (∀ p q, cutEdge cut e p q ↔ cutEdge cut f p q) → e=f)
    (proper : ∀ e, ∃ p q, cutEdge cut e p q)
    (compatible : ∀ e f, ∃ a b : Bool, ∀ q, ¬(cut e q=a ∧ cut f q=b))
    (closed : ∀ e a, ∃ o : Option E, ∀ p q, sep (cutEdge cut) o p q ↔
        cutEdge cut e (step p a) (step q a))
    (all : List E) (full : ∀ e, e ∈ all) (states : List Q) (nd : states.Nodup) (sf : ∀ x,x∈states)
    (root other : Q) (hne : root ≠ other) (separating : ∀ x y, x ≠ y → ∃ e, cutEdge cut e x y)
    (reset : List A) (z : Q) (hr : ∀ x, reset.foldl step x=z)
    (reach : ∀ p q, ∃ u : List A, u.foldl step p=q) :
    ∃ w : List A, w.length ≤ 2*all.length ∧ ∃ t, ∀ q, w.foldl step q=t := by
  classical
  obtain ⟨_,hl,hp⟩ := root_side_data cut distinct proper compatible root
  obtain ⟨start,_⟩ := separating _ _ hne
  obtain ⟨e,t,ht⟩ := singleton_side cut root start states nd sf hp separating hl
  let sh (i : E×Bool) (q : Q) := cut i.1 q=i.2
  let pool := (all.map (fun e => (e,true))) ++ (all.map (fun e => (e,false)))
  have fill (i:E×Bool) : i∈pool := by obtain ⟨j,b⟩ := i; cases b <;> simp [pool,full]
  have inhabited (i:E×Bool) : ∃ p, sh i p := by
    obtain ⟨a,b,diff⟩ := proper i.1
    by_cases h : cut i.1 a=i.2
    · exact ⟨a,h⟩
    · refine ⟨b,?_⟩
      unfold cutEdge at diff
      unfold sh
      have bo : ∀ x y b : Bool, x ≠ y → x ≠ b → y=b := by decide
      exact bo _ _ _ diff h
  have cl (i:E×Bool) (a:A) : (∀ q, sh i (step q a)) ∨ (∀ q, ¬sh i (step q a)) ∨
      ∃ j, ∀ q, sh j q ↔ sh i (step q a) := by
    by_cases h1 : ∀ q, sh i (step q a)
    · exact Or.inl h1
    by_cases h0 : ∀ q, ¬sh i (step q a)
    · exact Or.inr (Or.inl h0)
    have pos : ∃ p, sh i (step p a) := by simpa using h0
    obtain ⟨p,hp⟩ := pos
    obtain ⟨o,ho⟩ := closed i.1 a
    cases o with
    | none =>
      exact False.elim (h1 (by intro q; have h := ho p q; unfold sh at *; simp [sep,cutEdge] at h; grind))
    | some f =>
      refine Or.inr (Or.inr ⟨(f,cut f p),fun q => ?_⟩)
      have h := ho p q
      unfold sh at *
      simp only [sep,cutEdge,hp] at h
      grind
  obtain ⟨w,lw,hw⟩ := linear_to_shore step sh pool fill inhabited cl reset z hr reach (e,cut e t)
  refine ⟨w,by simpa [pool,Nat.two_mul] using lw,t,fun q => (ht _).mp ?_⟩
  have h := hw q
  have ne := (ht t).mpr rfl
  unfold cutEdge at *
  unfold sh at h
  simpa [h] using ne

#print axioms compatible_linear
end Cerny.Shore

