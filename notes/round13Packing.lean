import Std
namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]
def pairs (s : List Q) := s.flatMap fun x => (s.erase x).map (Prod.mk x)

theorem count_flat (l : List α) (f : α → List β) (k : Nat)
    (h : ∀ x ∈ l, (f x).length = k) : (l.flatMap f).length = l.length*k := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.flatMap_cons,List.length_append,List.length_cons,Nat.succ_mul]
    rw [h a (by simp),ih (fun x hx => h x (by simp [hx]))]
    omega

theorem count_pairs (s : List Q) : (pairs s).length = s.length*(s.length-1) := by
  apply count_flat
  intro a ha
  simp [ha]

theorem mem_pairs (s : List Q) (hs : s.Nodup) (x y : Q) :
    (x,y) ∈ pairs s ↔ x ∈ s ∧ y ∈ s ∧ x ≠ y := by
  simp [pairs,List.mem_flatMap,hs.erase_eq_filter,List.mem_filter,ne_comm]

theorem nodup_pairs (s : List Q) (h : s.Nodup) : (pairs s).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro a _
    apply List.pairwise_map.mpr
    exact (h.erase a).imp (fun hn e => hn (congrArg Prod.snd e))
  · apply h.imp
    intro a b hn x hx y hy eq
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hx
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp hy
    exact hn (congrArg Prod.fst eq)

def reset (step : Q → A → Q) (s : List Q) (w : List A) :=
  ∀ x ∈ s, ∀ y ∈ s, w.foldl step x = w.foldl step y

def rigid (step : Q → A → Q) (s : List Q) :=
  ∀ w : List A, (∀ x ∈ s, ∀ y ∈ s, w.foldl step x = w.foldl step y → x = y) ∨ reset step s w

theorem packing (step : Q → A → Q) (states : List Q) (hs : states.Nodup)
    (full : ∀ x, x ∈ states) (reps : List (List Q)) (r : Nat)
    (size : ∀ S ∈ reps, S.length = r) (simple : ∀ S ∈ reps, S.Nodup)
    (unif : ∀ S ∈ reps, rigid step S)
    (sep : reps.Pairwise (fun S T => ¬∀ w, reset step S w ↔ reset step T w)) :
    reps.length * (r*(r-1)) ≤ states.length*(states.length-1) := by
  have neqs : (reps.flatMap pairs).Nodup := by
    apply List.pairwise_flatMap.mpr
    refine ⟨fun S h => nodup_pairs S (simple S h), ?_⟩
    apply sep.imp_of_mem
    intro S T hS hT diff p hp q hq eq
    subst q
    obtain ⟨x,y⟩ := p
    obtain ⟨xs,ys,ne⟩ := (mem_pairs S (simple S hS) x y).mp hp
    obtain ⟨xt,yt,_⟩ := (mem_pairs T (simple T hT) x y).mp hq
    apply diff
    intro w
    constructor
    · intro hr
      rcases unif T hT w with inj | h
      · exact False.elim (ne (inj x xt y yt (hr x xs y ys)))
      · exact h
    · intro hr
      rcases unif S hS w with inj | h
      · exact False.elim (ne (inj x xs y ys (hr x xt y yt)))
      · exact h
  have sub : reps.flatMap pairs ⊆ pairs states := by
    intro p hp
    obtain ⟨S,hS,mem⟩ := List.mem_flatMap.mp hp
    obtain ⟨x,y⟩ := p
    exact (mem_pairs states hs x y).mpr ⟨full x,full y,((mem_pairs S (simple S hS) x y).mp mem).2.2⟩
  have bound := neqs.length_le_of_subset sub
  rw [count_pairs, count_flat reps pairs (r*(r-1)) (by
    intro S hS
    rw [count_pairs,size S hS])] at bound
  exact bound

#print axioms packing
end Cerny.Packing

namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]
def track (step : Q → A → Q) (s : List Q) (u : List A) := s.map (u.foldl step)

theorem orbit_packing (step : Q → A → Q) (states : List Q) (hs : states.Nodup)
    (full : ∀ x, x ∈ states) (s : List Q) (simple : s.Nodup) (rig : rigid step s)
    (words : List (List A)) (alive : ∀ u ∈ words, ¬ reset step s u)
    (sep : words.Pairwise (fun u v => ¬∀ w,
      reset step (track step s u) w ↔ reset step (track step s v) w)) :
    words.length*(s.length*(s.length-1)) ≤ states.length*(states.length-1) := by
  have h := packing step states hs full (words.map (track step s)) s.length
  simp only [List.length_map] at h
  apply h
  · intro S hS
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hS
    simp [track]
  · intro S hS
    obtain ⟨u,hu,rfl⟩ := List.mem_map.mp hS
    apply List.pairwise_map.mpr
    rcases rig u with inj | hr
    · exact simple.imp_of_mem (fun hx hy hn eq => hn (inj _ hx _ hy eq))
    · exact False.elim (alive u hu hr)
  · intro S hS v
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hS
    rcases rig (u++v) with inj | hr
    · left
      intro x hx y hy eq
      obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hx
      obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hy
      have id := inj p hp q hq (by simpa [List.foldl_append] using eq)
      rw [id]
    · right
      intro x hx y hy
      obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hx
      obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hy
      simpa [List.foldl_append] using hr p hp q hq
  · exact List.pairwise_map.mpr sep

#print axioms orbit_packing
end Cerny.Packing


namespace Cerny.Packing
variable {Q A : Type} [DecidableEq Q]

/-- Pointwise packing bound, before rounding down to obtain the Johnson bound. -/
theorem anchored (step : Q → A → Q) (states : List Q)
    (full : ∀ x, x ∈ states) (x : Q) (reps : List (List Q)) (r : Nat)
    (size : ∀ S ∈ reps, S.length = r) (simple : ∀ S ∈ reps, S.Nodup)
    (anchor : ∀ S ∈ reps, x ∈ S) (unif : ∀ S ∈ reps, rigid step S)
    (sep : reps.Pairwise (fun S T => ¬∀ w, reset step S w ↔ reset step T w)) :
    reps.length*(r-1) ≤ states.length-1 := by
  have mem {S : List Q} (nd : S.Nodup) {p : Q} (hp : p ∈ S.erase x) : p ∈ S ∧ p ≠ x := by
    rw [nd.erase_eq_filter] at hp
    simpa using List.mem_filter.mp hp
  have nd : (reps.flatMap (fun S => S.erase x)).Nodup := by
    apply List.pairwise_flatMap.mpr
    refine ⟨fun S hS => (simple S hS).erase _, ?_⟩
    apply sep.imp_of_mem
    intro S T hS hT diff p hp q hq eq
    subst q
    obtain ⟨ps,ne⟩ := mem (simple S hS) hp
    obtain ⟨pt,_⟩ := mem (simple T hT) hq
    have eqv (S : List Q) (ur : rigid step S) (xs : x ∈ S) (ps : p ∈ S) (w : List A) :
        reset step S w ↔ w.foldl step p = w.foldl step x := by
      refine ⟨fun hrs => hrs p ps x xs, fun e => ?_⟩
      rcases ur w with inj | hr
      · exact False.elim (ne (inj p ps x xs e))
      · exact hr
    exact diff (fun w => (eqv S (unif S hS) (anchor S hS) ps w).trans
      (eqv T (unif T hT) (anchor T hT) pt w).symm)
  have sub : reps.flatMap (fun S => S.erase x) ⊆ states.erase x := by
    intro p hp
    obtain ⟨S,hS,hp⟩ := List.mem_flatMap.mp hp
    exact (List.mem_erase_of_ne (mem (simple S hS) hp).2).mpr (full p)
  have h := nd.length_le_of_subset sub
  rw [List.length_erase_of_mem (full x),count_flat _ _ (r-1) (by
    intro S hS
    simp [anchor S hS,size S hS])] at h
  exact h

#print axioms anchored
end Cerny.Packing

