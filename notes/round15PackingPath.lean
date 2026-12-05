import round13Packing
namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]

omit [DecidableEq Q] in
theorem tracked_reset (step : Q → A → Q) (S : List Q) (u v : List A) :
    reset step (track step S u) v ↔ reset step S (u++v) := by
  constructor
  · intro h x hx y hy
    simpa [List.foldl_append] using h _ (List.mem_map_of_mem hx) _ (List.mem_map_of_mem hy)
  · intro h x hx y hy
    obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hx
    obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hy
    simpa [List.foldl_append] using h p hp q hq

theorem rigid_shortest (step : Q → A → Q) (states : List Q) (hs : states.Nodup)
    (full : ∀ x, x ∈ states) (S : List Q) (simple : S.Nodup)
    (rig : rigid step S) (w : List A) (hw : reset step S w)
    (best : ∀ v, reset step S v → w.length ≤ v.length) :
    w.length*(S.length*(S.length-1)) ≤ states.length*(states.length-1) := by
  let words := (List.range w.length).map (fun i => w.take i)
  have pack := orbit_packing step states hs full S simple rig words
  have alive : ∀ u ∈ words, ¬reset step S u := by
    intro u hu hit
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hu
    have less := List.mem_range.mp hi
    have := best _ hit
    simp at this
    omega
  have sep : words.Pairwise (fun u v => ¬∀ t,
      reset step (track step S u) t ↔ reset step (track step S v) t) := by
    apply List.pairwise_map.mpr
    apply (List.pairwise_lt_range).imp_of_mem
    intro i j hi hj lt agree
    have hj' := List.mem_range.mp hj
    have hitj : reset step (track step S (w.take j)) (w.drop j) :=
      (tracked_reset ..).2 (by simpa using hw)
    have hiti := (tracked_reset ..).1 ((agree _).2 hitj)
    have bd := best _ hiti
    simp at bd
    omega
  simpa [words] using pack alive sep
#print axioms rigid_shortest
end Cerny.Packing

namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]

omit [DecidableEq Q] in
theorem shortest_from_witness (step : Q → A → Q) (S : List Q)
    (u : List A) (hu : reset step S u) :
    ∃ w, reset step S w ∧ ∀ v, reset step S v → w.length ≤ v.length := by
  classical
  generalize h : u.length = k
  induction k using Nat.strongRecOn generalizing u with
  | ind k ih =>
    by_cases best : ∀ v, reset step S v → u.length ≤ v.length
    · exact ⟨u,hu,best⟩
    · simp only [Classical.not_forall,Nat.not_le] at best
      obtain ⟨v,hv,lt⟩ := best
      exact ih v.length (by omega) v hv rfl

theorem prefix_reset (step : Q → A → Q) (states : List Q) (nd : states.Nodup)
    (full : ∀ x, x ∈ states) (S : List Q) (ss : S.Nodup) (rig : rigid step S)
    (u : List A) (into : ∀ q, u.foldl step q ∈ S)
    (sync : ∃ v, reset step states v) :
    ∃ v, reset step states (u++v) ∧
      v.length*(S.length*(S.length-1)) ≤ states.length*(states.length-1) := by
  obtain ⟨w,hw⟩ := sync
  obtain ⟨v,hv,minimal⟩ := shortest_from_witness step S w
    (fun x _ y _ => hw x (full x) y (full y))
  refine ⟨v,?_,rigid_shortest step states nd full S ss rig v hv minimal⟩
  intro x _ y _
  simpa [List.foldl_append] using hv _ (into x) _ (into y)
#print axioms prefix_reset
end Cerny.Packing

namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]
-- Points indistinguishable by every word that collapses the reference set.
def forced (step : Q → A → Q) (S : List Q) (x y : Q) :=
  ∀ v, reset step S v → v.foldl step x = v.foldl step y

inductive linked (step : Q → A → Q) (S : List Q) : Q → Q → Prop where
| same (x) : linked step S x x
| extend {x y z} (path : linked step S x y) (edge : List Q)
    (hy : y ∈ edge) (hz : z ∈ edge)
    (dominated : ∀ v, reset step S v → reset step edge v) : linked step S x z

omit [DecidableEq Q] in
theorem linked_forced {step : Q → A → Q} {S : List Q} {x y : Q}
    (h : linked step S x y) : forced step S x y := by
  intro v hv
  induction h with
  | same => rfl
  | extend path edge hy hz dominated ih => exact ih.trans (dominated v hv _ hy _ hz)

theorem forced_prefix_reset (step : Q → A → Q) (states : List Q) (nd : states.Nodup)
    (full : ∀ x, x ∈ states) (S : List Q) (ss : S.Nodup) (rig : rigid step S)
    (u : List A) (into : ∀ p q, forced step S (u.foldl step p) (u.foldl step q))
    (sync : ∃ v, reset step states v) :
    ∃ v, reset step states (u++v) ∧
      v.length*(S.length*(S.length-1)) ≤ states.length*(states.length-1) := by
  obtain ⟨w,hw⟩ := sync
  obtain ⟨v,hv,minimal⟩ := shortest_from_witness step S w
    (fun x _ y _ => hw x (full x) y (full y))
  refine ⟨v,?_,rigid_shortest step states nd full S ss rig v hv minimal⟩
  intro x _ y _
  simpa [List.foldl_append] using into x y v hv
#print axioms linked_forced
#print axioms forced_prefix_reset
end Cerny.Packing
