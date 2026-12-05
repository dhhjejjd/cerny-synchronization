import Std
namespace Cerny.Splits
variable {Q : Type}
abbrev Side (Q : Type) := Q → Prop
def Nested (s t : Side Q) := ∀ z, s z → t z
def Disj (s t : Side Q) := ∀ z, s z → ¬t z
def Lam (F : Side Q → Prop) := ∀ s t, F s → F t → Nested s t ∨ Nested t s ∨ Disj s t
def remove (x : Q) (s : Side Q) : Side Q := fun z => s z ∧ z ≠ x
def add (x : Q) (s : Side Q) : Side Q := fun z => s z ∨ z=x

theorem double_unique (F : Side Q → Prop) (L : Lam F) (x : Q) (u v : Side Q)
    (ux : ¬u x) (vx : ¬v x) (un : ∃ z, u z) (vn : ∃ z, v z)
    (hu : F u) (hv : F v) (hua : F (add x u)) (hva : F (add x v)) : u=v := by
  have hxU : add x u x := Or.inr rfl
  have hxV : add x v x := Or.inr rfl
  have order := L _ _ hua hva
  have U := L _ _ hu hva
  have V := L _ _ hv hua
  funext z
  apply propext
  unfold Nested Disj add at *
  grind

theorem same_trace (x : Q) (s t : Side Q) (h : remove x s = remove x t)
    (hx : s x ↔ t x) : s=t := by
  funext z
  apply propext
  by_cases e : z=x
  · simpa [e] using hx
  · have eq := congrFun h z
    simpa [remove,e] using eq

end Cerny.Splits

namespace Cerny.Splits
variable {Q : Type}
theorem deletion_bound (sides traces : List (Side Q)) (x : Q)
    (L : Lam (fun s => s ∈ sides)) (uniq : sides.Nodup)
    (nonempty : ∀ s ∈ sides, ∃ z, s z)
    (covers : ∀ s ∈ sides, (∃ z, remove x s z) → remove x s ∈ traces) :
    sides.length ≤ traces.length+2 := by
  classical
  let tag (s : Side Q) : Sum Bool (Side Q) :=
    if ∃ z, remove x s z then
    if s x ∧ remove x s ∈ sides then .inl true else .inr (remove x s) else .inl false
  have lower (s : Side Q) (h : ¬ s x) : remove x s = s := by
    funext z
    apply propext
    unfold remove
    grind
  have upper (s : Side Q) (h : s x) : add x (remove x s) = s := by
    funext z
    apply propext
    unfold remove add
    grind
  have inject (s t : Side Q) (hs : s ∈ sides) (ht : t ∈ sides) (eq : tag s=tag t) : s=t := by
    by_cases sn : ∃ z, remove x s z <;> by_cases tn : ∃ z, remove x t z
    · by_cases sa : s x ∧ remove x s ∈ sides <;> by_cases ta : t x ∧ remove x t ∈ sides
      · have tr := double_unique _ L x (remove x s) (remove x t)
          (by simp [remove]) (by simp [remove]) sn tn sa.2 ta.2
          (by simpa [upper s sa.1] using hs) (by simpa [upper t ta.1] using ht)
        exact same_trace _ _ _ tr (iff_of_true sa.1 ta.1)
      · simp [tag,sn,tn,sa,ta] at eq
      · simp [tag,sn,tn,sa,ta] at eq
      · have tr : remove x s = remove x t := by simpa [tag,sn,tn,sa,ta] using eq
        apply same_trace _ _ _ tr
        constructor
        · intro a
          apply Classical.byContradiction; intro b
          exact sa ⟨a,by simpa [tr,lower t b] using ht⟩
        · intro b
          apply Classical.byContradiction; intro a
          exact ta ⟨b,by simpa [←tr,lower s a] using hs⟩
    · by_cases sa : s x ∧ remove x s ∈ sides <;> simp [tag,sn,tn,sa] at eq
    · by_cases ta : t x ∧ remove x t ∈ sides <;> simp [tag,sn,tn,ta] at eq
    · obtain ⟨a,ha⟩ := nonempty s hs
      obtain ⟨b,hb⟩ := nonempty t ht
      funext z
      apply propext
      unfold remove at *
      grind
  have nd : (sides.map tag).Nodup := by
    exact List.pairwise_map.mpr (uniq.imp_of_mem (fun hs ht diff eq => diff (inject _ _ hs ht eq)))
  let pool : List (Sum Bool (Side Q)) := .inl false :: .inl true :: traces.map Sum.inr
  have sub : sides.map tag ⊆ pool := by
    intro p hp
    obtain ⟨s,hs,rfl⟩ := List.mem_map.mp hp
    by_cases sn : ∃ z, remove x s z
    · by_cases sa : s x ∧ remove x s ∈ sides
      · simp [pool,tag,sn,sa]
      · simp [pool,tag,sn,sa,covers s hs sn]
    · simp [pool,tag,sn]
  simpa [pool] using nd.length_le_of_subset sub

#print axioms deletion_bound
end Cerny.Splits


namespace Cerny.Splits
variable {Q : Type}
theorem laminar_after_delete (F : Side Q → Prop) (L : Lam F) (x : Q) :
    Lam (fun t => (∃ y, t y) ∧ ∃ s, F s ∧ remove x s = t) := by
  intro s t hs ht
  obtain ⟨_,u,hu,rfl⟩ := hs
  obtain ⟨_,v,hv,rfl⟩ := ht
  have h := L u v hu hv
  unfold Nested Disj remove at *
  grind

/-- The nonempty oriented sides of a compatible system, when all omit one root,
are laminar. Compatibility here means at least one of the four intersections is empty. -/
theorem laminar_from_root (F : Side Q → Prop) (root : Q)
    (rootOutside : ∀ s, F s → ¬s root)
    (compatible : ∀ s t, F s → F t →
      Disj s t ∨ Disj s (fun x => ¬t x) ∨ Disj (fun x => ¬s x) t ∨
        Disj (fun x => ¬s x) (fun x => ¬t x)) : Lam F := by
  intro s t hs ht
  have h := compatible s t hs ht
  have sr := rootOutside s hs
  have tr := rootOutside t ht
  unfold Nested Disj at *
  grind

#print axioms laminar_after_delete
#print axioms laminar_from_root
end Cerny.Splits

namespace Cerny.Splits
variable {Q : Type}
private theorem select_once {α : Type} (l : List α) :
    ∃ m : List α, m.Nodup ∧ ∀ a, a ∈ m ↔ a ∈ l := by
  classical
  induction l with
  | nil => exact ⟨[],by simp,by simp⟩
  | cons a l ih =>
    obtain ⟨m,nd,mem⟩ := ih
    by_cases ha : a ∈ m
    · exact ⟨m,nd,by intro b; simp only [List.mem_cons]; grind⟩
    · exact ⟨a::m,by simp [ha,nd],by simp [mem]⟩

def restrict (xs : List Q) (s : Side Q) : Side Q := fun z => s z ∧ z ∉ xs

theorem many_deletions (xs : List Q) (sides traces : List (Side Q))
    (L : Lam (fun s => s ∈ sides)) (uniq : sides.Nodup) (nonempty : ∀ s ∈ sides, ∃ z, s z)
    (covers : ∀ s ∈ sides, (∃ z, restrict xs s z) → restrict xs s ∈ traces) :
    sides.length ≤ traces.length+2*xs.length := by
  classical
  induction xs generalizing sides with
  | nil =>
    have sub : sides ⊆ traces := by
      intro s hs
      have e : restrict [] s = s := by funext z; simp [restrict]
      exact e ▸ covers s hs (e.symm ▸ nonempty s hs)
    simpa using uniq.length_le_of_subset sub
  | cons x xs ih =>
    let all := (sides.map (remove x)).filter (fun s => decide (∃ z, s z))
    obtain ⟨mid,nd,spec⟩ := select_once all
    have eqm (t : Side Q) : t ∈ mid ↔ (∃ z,t z) ∧ ∃ s, s ∈ sides ∧ remove x s=t := by
      simp [spec,all,List.mem_filter,List.mem_map,and_comm]
    have lmid : Lam (fun t => t ∈ mid) := by
      intro s t hs ht
      exact laminar_after_delete _ L x s t ((eqm s).mp hs) ((eqm t).mp ht)
    have drop := deletion_bound sides mid x L uniq nonempty (fun s hs hn =>
      (eqm _).mpr ⟨hn,s,hs,rfl⟩)
    have rest := ih mid lmid nd (fun s hs => ((eqm s).mp hs).1) (by
      intro t ht ne
      obtain ⟨_,s,hs,rfl⟩ := (eqm t).mp ht
      have commute : restrict xs (remove x s)=restrict (x::xs) s := by
        funext z
        simp [restrict,remove,and_assoc]
      rw [commute] at ne ⊢
      exact covers _ hs ne)
    simp only [List.length_cons] at *
    omega

#print axioms many_deletions
end Cerny.Splits

