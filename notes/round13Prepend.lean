import round12EdgeBudget
import round13Splits

namespace Cerny.Pullback
open Cerny.EdgeBudget
variable {Q A E : Type}

-- A split is encoded by its separation predicate, unchanged by swapping its sides.
def sep (edge : E → Q → Q → Prop) : Option E → Q → Q → Prop
  | none, _, _ => False
  | some e, x, y => edge e x y

def Active (step : Q → A → Q) (edge : E → Q → Q → Prop) (w : List A) (e : E) :=
  ∃ f, ∀ x y, edge e x y ↔ edge f (w.foldl step x) (w.foldl step y)

theorem action (step : Q → A → Q) (edge : E → Q → Q → Prop) (next : E → A → Option E)
    (law : ∀ e a x y, sep edge (next e a) x y ↔ edge e (step x a) (step y a))
    (z : Option E) (l : List A) (x y : Q) :
    sep edge (walk next z l) x y ↔ sep edge z (l.reverse.foldl step x) (l.reverse.foldl step y) := by
  induction l generalizing z x y with
  | nil => rfl
  | cons a l ih =>
    cases z with
    | none => simp [walk,gone,sep]
    | some e =>
      simp only [walk,Option.bind_some,List.reverse_cons,List.foldl_append,List.foldl_cons,List.foldl_nil]
      exact (ih _ _ _).trans (law _ _ _ _)

def im (step : Q → A → Q) (w : List A) (p : Q) := ∃ x, w.foldl step x = p

theorem prepend_drop (step : Q → A → Q) (edge : E → Q → Q → Prop) (next : E → A → Option E)
    (law : ∀ e a x y, sep edge (next e a) x y ↔ edge e (step x a) (step y a))
    (proper : ∀ e, ∃ x y, edge e x y) (irr : ∀ e x, ¬edge e x x)
    (reset : List A) (root : Q) (hr : ∀ x, reset.foldl step x=root)
    (w : List A) (has : ∃ e, Active step edge w e)
    (outside : List E) (covers : ∀ e, ¬Active step edge w e → e ∈ outside) :
    ∃ v : List A, v.length ≤ outside.length+1 ∧
      (∀ p, im step (v++w) p → im step w p) ∧
      ∃ p, im step w p ∧ ¬im step (v++w) p := by
  have sync (e : E) : ∃ l, walk next (some e) l = none := by
    refine ⟨reset.reverse, ?_⟩
    cases h : walk next (some e) reset.reverse with
    | none => rfl
    | some f =>
      obtain ⟨x,y,hxy⟩ := proper f
      have hh := action step edge next law (some e) reset.reverse x y
      simp only [h,sep,List.reverse_reverse,hr] at hh
      exact False.elim (irr _ _ (hh.mp hxy))
  obtain ⟨d,hd⟩ := exact_exists next sync
  obtain ⟨e,he⟩ := has
  obtain ⟨f,hf,least⟩ := least_in_family _ d e he
  have bound := outside_budget next d hd _ outside covers f least
  obtain ⟨v,lv,hv⟩ := (hd f).1
  refine ⟨v.reverse,by simpa [lv] using bound,?_,?_⟩
  · rintro p ⟨x,rfl⟩
    exact ⟨v.reverse.foldl step x,by simp [List.foldl_append]⟩
  · obtain ⟨g,hg⟩ := hf
    obtain ⟨x,y,hxy⟩ := proper f
    have hsep := (hg x y).mp hxy
    classical
    apply Classical.byContradiction
    intro no
    have retain (t : Q) : im step (v.reverse++w) (w.foldl step t) := by
      apply Classical.byContradiction
      intro lost
      exact no ⟨_,⟨t,rfl⟩,lost⟩
    obtain ⟨a,ha⟩ := retain x
    obtain ⟨b,hb⟩ := retain y
    simp only [List.foldl_append] at ha hb
    rw [←ha,←hb] at hsep
    have collision := (hg _ _).mpr hsep
    have impossible := (action step edge next law (some f) v a b).mpr collision
    simp [hv,sep] at impossible

#print axioms prepend_drop
end Cerny.Pullback


namespace Cerny.Pullback
open Cerny.EdgeBudget Cerny.Splits
variable {Q A E : Type}

theorem outside_count (step : Q → A → Q) (edge : E → Q → Q → Prop) (next : E → A → Option E)
    (law : ∀ e a x y, sep edge (next e a) x y ↔ edge e (step x a) (step y a))
    (all : List E) (nd : all.Nodup) (full : ∀ e, e ∈ all)
    (w : List A) (root : Q) (holes : List Q) (missing : ∀ z, z ∉ holes ↔ im step w z)
    (uniqueSide : ∀ e f, edge e (w.foldl step root) = edge f (w.foldl step root) → e=f)
    (lam : Lam (fun s => ∃ e, edge e (w.foldl step root)=s))
    (proper : ∀ e, ∃ z, edge e (w.foldl step root) z) :
    ∃ outside : List E, outside.length ≤ 2*holes.length ∧ ∀ e, ¬Active step edge w e → e ∈ outside := by
  classical
  let side := fun e => edge e (w.foldl step root)
  let sides := all.map side
  let act := all.filter (fun e => decide (Active step edge w e))
  let out := all.filter (fun e => decide (¬ Active step edge w e))
  let orig (e : E) : E := if ha : Active step edge w e then ha.choose else e
  have horig {e : E} (ha : Active step edge w e) (x y : Q) :
      edge e x y ↔ edge (orig e) (w.foldl step x) (w.foldl step y) := by
    simpa [orig,ha] using ha.choose_spec x y
  let traces := act.map (fun e => restrict holes (side (orig e)))
  have eqs (s : Side Q) : s ∈ sides ↔ ∃ e, side e=s := by simp [sides,List.mem_map,full]
  have hl : Lam (fun s => s ∈ sides) := by
    intro s t hs ht
    exact lam s t ((eqs _).mp hs) ((eqs _).mp ht)
  have hnd : sides.Nodup := List.pairwise_map.mpr (nd.imp (fun h eq => h (uniqueSide _ _ eq)))
  have hn (s) (hs : s ∈ sides) : ∃ z, s z := by
    obtain ⟨e,rfl⟩ := (eqs _).mp hs
    exact proper e
  have hh := many_deletions holes sides traces hl hnd hn (by
    intro s hs hne
    obtain ⟨f,rfl⟩ := (eqs _).mp hs
    obtain ⟨z,hz,hm⟩ := hne
    obtain ⟨y,rfl⟩ := (missing z).mp hm
    have rel (p q : Q) := action step edge next law (some f) w.reverse p q
    cases h : walk next (some f) w.reverse with
    | none =>
      have bad := (rel root y).mpr (by simpa [List.reverse_reverse,sep] using hz)
      simp [h,sep] at bad
    | some e =>
      have pull (p q : Q) : edge e p q ↔ edge f (w.foldl step p) (w.foldl step q) := by
        simpa [h,sep] using rel p q
      have he : Active step edge w e := ⟨f,pull⟩
      apply List.mem_map.mpr
      refine ⟨e,by simp [act,full,he],?_⟩
      funext z
      apply propext
      by_cases hm : z ∉ holes
      · obtain ⟨p,rfl⟩ := (missing z).mp hm
        exact and_congr ((horig he root p).symm.trans (pull root p)) Iff.rfl
      · simp [restrict] at *; grind)
  have partition (l : List E) :
      (l.filter (fun e => decide (Active step edge w e))).length +
      (l.filter (fun e => decide (¬Active step edge w e))).length = l.length := by
    induction l with
    | nil => simp
    | cons e l ih => by_cases he : Active step edge w e <;> simp_all [Nat.succ_add] <;> omega
  have cnt := partition all
  change act.length+out.length=all.length at cnt
  simp only [sides,traces,List.length_map] at hh
  exact ⟨out,by omega,fun e he => by simp [out,he,full]⟩

#print axioms outside_count
end Cerny.Pullback



namespace Cerny.Pullback
open Cerny.EdgeBudget Cerny.Splits
variable {Q A E : Type}
theorem split_square (step : Q → A → Q) (edge : E → Q → Q → Prop) (next : E → A → Option E)
    (law : ∀ e a x y, sep edge (next e a) x y ↔ edge e (step x a) (step y a))
    (all : List E) (nd : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (states : List Q) (sn : states.Nodup) (sf : ∀ x, x ∈ states)
    (uniqueSide : ∀ t e f, edge e t = edge f t → e=f)
    (lam : ∀ t, Lam (fun s => ∃ e, edge e t=s))
    (proper : ∀ t e, ∃ z, edge e t z) (irr : ∀ e x, ¬edge e x x)
    (separating : ∀ x y, x ≠ y → ∃ e, edge e x y)
    (reset : List A) (z : Q) (hr : ∀ x, reset.foldl step x=z) :
    ∃ v : List A, v.length ≤ (states.length-1)*(states.length-1) ∧
      ∀ x, v.foldl step x = v.foldl step root := by
  classical
  let holes (w : List A) := states.filter (fun p => decide (¬im step w p))
  have mem (w : List A) (p : Q) : p ∈ holes w ↔ ¬ im step w p := by simp [holes,sf]
  have cap (w : List A) : (holes w).length < states.length := by
    apply List.length_filter_lt_length_iff_exists.mpr
    exact ⟨w.foldl step root,sf _,by simp [show im step w (w.foldl step root) from ⟨root,rfl⟩]⟩
  have loop (w : List A) (budget : w.length ≤ (holes w).length * (holes w).length) :
      ∃ v : List A, v.length ≤ (states.length-1)*(states.length-1) ∧
        ∀ x, v.foldl step x = v.foldl step root := by
    generalize hi : states.length - (holes w).length = i
    induction i using Nat.strongRecOn generalizing w with
    | ind i ih =>
      by_cases done : ∀ x, w.foldl step x = w.foldl step root
      · have c := cap w
        exact ⟨w,Nat.le_trans budget (Nat.mul_le_mul (by omega) (by omega)),done⟩
      · have hn : ∃ x, w.foldl step x ≠ w.foldl step root := by simpa using done
        obtain ⟨x,hx⟩ := hn
        obtain ⟨f,hf⟩ := separating _ _ hx
        have has : ∃ e, Active step edge w e := by
          cases hh : walk next (some f) w.reverse with
          | none =>
            have bad := (action step edge next law (some f) w.reverse x root).mpr
              (by simpa [sep] using hf)
            simp [hh,sep] at bad
          | some e =>
            exact ⟨e,f,fun p q => by simpa [hh,sep] using action step edge next law (some f) w.reverse p q⟩
        obtain ⟨out,cost,cover⟩ := outside_count step edge next law all nd full w root
          (holes w) (by intro p; simp [mem]) (uniqueSide _) (lam _) (proper _)
        obtain ⟨u,lu,sub,p,old,lost⟩ := prepend_drop step edge next law (fun e => ⟨root,proper root e⟩) irr reset z hr w has out cover
        have incl : p :: holes w ⊆ holes (u++w) := by
          intro q hq
          apply (mem _ _).mpr
          rcases List.mem_cons.mp hq with eq | was
          · simpa [eq] using lost
          · exact fun h => (mem _ _).mp was (sub _ h)
        have pr : p ∉ holes w := fun h => (mem _ _).mp h old
        have un : (p :: holes w).Nodup := List.nodup_cons.mpr ⟨pr,List.Pairwise.filter _ sn⟩
        have inc := un.length_le_of_subset incl
        simp only [List.length_cons] at inc
        have c := cap (u++w)
        apply ih _ (by omega : states.length-(holes (u++w)).length<i) (u++w) _ rfl
        have sq := Nat.mul_le_mul inc inc
        simp only [Nat.mul_add,Nat.add_mul,Nat.mul_one,Nat.one_mul,List.length_append] at *
        omega
  exact loop [] (by simp)

theorem split_target (step : Q → A → Q) (edge : E → Q → Q → Prop) (next : E → A → Option E)
    (law : ∀ e a x y, sep edge (next e a) x y ↔ edge e (step x a) (step y a))
    (all : List E) (nd : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (states : List Q) (sn : states.Nodup) (sf : ∀ x, x ∈ states)
    (uniqueSide : ∀ t e f, edge e t = edge f t → e=f)
    (lam : ∀ t, Lam (fun s => ∃ e, edge e t=s))
    (proper : ∀ t e, ∃ z, edge e t z) (irr : ∀ e x, ¬edge e x x)
    (separating : ∀ x y, x ≠ y → ∃ e, edge e x y)
    (reset : List A) (z : Q) (hr : ∀ x, reset.foldl step x=z) (k : Nat) :
    ∃ v : List A, v.length ≤ k*k ∧
      ((∀ x, v.foldl step x = v.foldl step root) ∨ ∃ l : List Q, l.Nodup ∧ k ≤ l.length ∧ ∀ p ∈ l, ¬im step v p) := by
  classical
  let holes (w : List A) := states.filter (fun p => decide (¬im step w p))
  have mem (w : List A) (p : Q) : p ∈ holes w ↔ ¬ im step w p := by simp [holes,sf]
  have cap (w : List A) : (holes w).length < states.length := by
    apply List.length_filter_lt_length_iff_exists.mpr
    exact ⟨w.foldl step root,sf _,by simp [show im step w (w.foldl step root) from ⟨root,rfl⟩]⟩
  have loop (w : List A) (budget : w.length ≤ (holes w).length * (holes w).length) (within : w.length ≤ k*k) :
      ∃ v : List A, v.length ≤ k*k ∧
        ((∀ x, v.foldl step x = v.foldl step root) ∨ ∃ l : List Q, l.Nodup ∧ k ≤ l.length ∧ ∀ p ∈ l, ¬im step v p) := by
    generalize hi : states.length - (holes w).length = i
    induction i using Nat.strongRecOn generalizing w with
    | ind i ih =>
      by_cases reached : k ≤ (holes w).length
      · exact ⟨w,within,Or.inr ⟨holes w,List.Pairwise.filter _ sn,reached,fun p h => (mem _ p).mp h⟩⟩
      by_cases done : ∀ x, w.foldl step x = w.foldl step root
      · exact ⟨w,within,Or.inl done⟩
      · have hn : ∃ x, w.foldl step x ≠ w.foldl step root := by simpa using done
        obtain ⟨x,hx⟩ := hn
        obtain ⟨f,hf⟩ := separating _ _ hx
        have has : ∃ e, Active step edge w e := by
          cases hh : walk next (some f) w.reverse with
          | none =>
            have bad := (action step edge next law (some f) w.reverse x root).mpr
              (by simpa [sep] using hf)
            simp [hh,sep] at bad
          | some e =>
            exact ⟨e,f,fun p q => by simpa [hh,sep] using action step edge next law (some f) w.reverse p q⟩
        obtain ⟨out,cost,cover⟩ := outside_count step edge next law all nd full w root
          (holes w) (by intro p; simp [mem]) (uniqueSide _) (lam _) (proper _)
        obtain ⟨u,lu,sub,p,old,lost⟩ := prepend_drop step edge next law (fun e => ⟨root,proper root e⟩) irr reset z hr w has out cover
        have incl : p :: holes w ⊆ holes (u++w) := by
          intro q hq
          apply (mem _ _).mpr
          rcases List.mem_cons.mp hq with eq | was
          · simpa [eq] using lost
          · exact fun h => (mem _ _).mp was (sub _ h)
        have pr : p ∉ holes w := fun h => (mem _ _).mp h old
        have un : (p :: holes w).Nodup := List.nodup_cons.mpr ⟨pr,List.Pairwise.filter _ sn⟩
        have inc := un.length_le_of_subset incl
        simp only [List.length_cons] at inc
        have c := cap (u++w)
        apply ih _ (by omega : states.length-(holes (u++w)).length<i) (u++w) _ _ rfl
        · have sq := Nat.mul_le_mul inc inc
          simp only [Nat.mul_add,Nat.add_mul,Nat.mul_one,Nat.one_mul,List.length_append] at *
          omega
        · have le : (holes w).length+1 ≤ k := by omega
          have sq := Nat.mul_le_mul le le
          simp only [Nat.mul_add,Nat.add_mul,Nat.mul_one,Nat.one_mul,List.length_append] at *
          omega
  exact loop [] (by simp) (by simp)


#print axioms split_target
#print axioms split_square
end Cerny.Pullback




namespace Cerny.Pullback
open Cerny.Splits
variable {Q E : Type}
def cutEdge (cut : E → Q → Bool) (e : E) (x y : Q) := cut e x ≠ cut e y

theorem root_side_data (cut : E → Q → Bool)
    (distinct : ∀ e f, (∀ p q, cutEdge cut e p q ↔ cutEdge cut f p q) → e=f)
    (proper : ∀ e, ∃ p q, cutEdge cut e p q)
    (compatible : ∀ e f, ∃ a b : Bool, ∀ q, ¬(cut e q=a ∧ cut f q=b))
    (root : Q) :
    (∀ e f, cutEdge cut e root=cutEdge cut f root → e=f) ∧
    Lam (fun s => ∃ e, cutEdge cut e root=s) ∧
    ∀ e, ∃ q, cutEdge cut e root q := by
  constructor
  · intro e f eq
    apply distinct
    intro p q
    have hp := congrFun eq p
    have hq := congrFun eq q
    unfold cutEdge at *
    have bo : ∀ a b c d x y : Bool, ((a ≠ c) ↔ (b ≠ d)) → ((a ≠ x) ↔ (b ≠ y)) → ((c ≠ x) ↔ (d ≠ y)) := by decide
    exact bo _ _ _ _ _ _ (Iff.of_eq hp) (Iff.of_eq hq)
  constructor
  · apply laminar_from_root _ root
    · rintro s ⟨e,rfl⟩
      simp [cutEdge]
    · rintro s t ⟨e,rfl⟩ ⟨f,rfl⟩
      obtain ⟨a,b,h⟩ := compatible e f
      unfold Disj cutEdge
      cases a <;> cases b <;> cases he : cut e root <;> cases hf : cut f root <;> grind
  · intro e
    obtain ⟨p,q,h⟩ := proper e
    by_cases hp : cutEdge cut e root p
    · exact ⟨p,hp⟩
    · exact ⟨q,by unfold cutEdge at *; grind⟩

#print axioms root_side_data
end Cerny.Pullback


namespace Cerny.Pullback
variable {Q E A : Type}
theorem compatible_target (step : Q → A → Q) (cut : E → Q → Bool)
    (distinct : ∀ e f, (∀ p q, cutEdge cut e p q ↔ cutEdge cut f p q) → e=f)
    (proper : ∀ e, ∃ p q, cutEdge cut e p q)
    (compatible : ∀ e f, ∃ a b : Bool, ∀ q, ¬(cut e q=a ∧ cut f q=b))
    (closed : ∀ e a, ∃ o : Option E, ∀ p q, sep (cutEdge cut) o p q ↔
        cutEdge cut e (step p a) (step q a))
    (all : List E) (nd : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (states : List Q) (sn : states.Nodup) (sf : ∀ x, x ∈ states)
    (separating : ∀ x y, x ≠ y → ∃ e, cutEdge cut e x y)
    (reset : List A) (z : Q) (hr : ∀ x, reset.foldl step x=z) (k : Nat) :
    ∃ w : List A, w.length ≤ k*k ∧ ((∀ x, w.foldl step x = w.foldl step root) ∨
      ∃ l : List Q, l.Nodup ∧ k ≤ l.length ∧ ∀ p ∈ l, ¬im step w p) := by
  classical
  have data := root_side_data cut distinct proper compatible
  exact split_target step _ (fun e a => (closed e a).choose) (fun e a => (closed e a).choose_spec)
    all nd full root states sn sf (fun t => (data t).1) (fun t => (data t).2.1)
    (fun t => (data t).2.2) (fun _ _ => by simp [cutEdge]) separating reset z hr k

theorem compatible_defect (step : Q → A → Q) (cut : E → Q → Bool)
    (distinct : ∀ e f, (∀ p q, cutEdge cut e p q ↔ cutEdge cut f p q) → e=f)
    (proper : ∀ e, ∃ p q, cutEdge cut e p q)
    (compatible : ∀ e f, ∃ a b : Bool, ∀ q, ¬(cut e q=a ∧ cut f q=b))
    (closed : ∀ e a, ∃ o : Option E, ∀ p q, sep (cutEdge cut) o p q ↔
        cutEdge cut e (step p a) (step q a))
    (all : List E) (nd : all.Nodup) (full : ∀ e, e ∈ all)
    (root : Q) (states : List Q) (sn : states.Nodup) (sf : ∀ x, x ∈ states)
    (separating : ∀ x y, x ≠ y → ∃ e, cutEdge cut e x y)
    (reset : List A) (z : Q) (hr : ∀ x, reset.foldl step x=z) (k : Nat)
    (range : k < states.length) :
    ∃ w : List A, w.length ≤ k*k ∧
      ∃ l : List Q, l.Nodup ∧ k ≤ l.length ∧ ∀ p ∈ l, ¬im step w p := by
  classical
  obtain ⟨w,lw,h⟩ := compatible_target step cut distinct proper compatible closed all nd full
    root states sn sf separating reset z hr k
  refine ⟨w,lw,?_⟩
  rcases h with done | h
  · let t := w.foldl step root
    refine ⟨states.erase t,sn.erase _,?_,?_⟩
    · simp [sf]; omega
    · intro p hp
      rw [sn.erase_eq_filter] at hp
      obtain ⟨_,ne⟩ := List.mem_filter.mp hp
      rintro ⟨x,rfl⟩
      simp [done x,t] at ne
  · exact h

#print axioms compatible_defect

#print axioms compatible_target
end Cerny.Pullback

