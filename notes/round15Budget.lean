import Std
namespace Cerny.Phase
def expensive (p : Nat) (x : Nat) := x % p == 0

theorem fee_sum (p e : Nat) (xs : List Nat) (charge : Nat → Nat)
    (budget : ∀ x ∈ xs, charge x ≤ p + (if expensive p x then e else 0)) :
    (xs.map charge).sum ≤ xs.length*p + (xs.filter (expensive p)).length*e := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have h := budget x (by simp)
    have tail := ih (fun y hy => budget y (by simp [hy]))
    cases hx : expensive p x <;> simp [hx,Nat.succ_mul] at * <;> omega

theorem quotient_inj {p x y : Nat} (xx : expensive p x=true) (yy : expensive p y=true)
    (eq : x/p=y/p) : x=y := by
  have a : x%p=0 := by simpa [expensive] using xx
  have b : y%p=0 := by simpa [expensive] using yy
  have c := Nat.mod_add_div x p
  rw [a,eq] at c
  have d := Nat.mod_add_div y p
  omega

theorem count_special {p m : Nat} (pp : 2 ≤ p) (xs : List Nat) (nd : xs.Nodup)
    (bounds : ∀ x ∈ xs, 2 ≤ x ∧ x < m*p) :
    (xs.filter (expensive p)).length ≤ m-1 := by
  let sel := xs.filter (expensive p)
  have nodup : (sel.map (fun x => x/p-1)).Nodup := by
    apply List.pairwise_map.mpr
    apply (nd.filter (expensive p)).imp_of_mem
    intro x y hx hy ne eq
    obtain ⟨hx',ex⟩ := List.mem_filter.mp hx
    obtain ⟨hy',ey⟩ := List.mem_filter.mp hy
    have ax := bounds _ hx'
    have ay := bounds _ hy'
    have xp : x%p=0 := by simpa [expensive] using ex
    have yp : y%p=0 := by simpa [expensive] using ey
    have xpos : 0 < x/p := by
      apply Nat.pos_of_ne_zero
      intro z
      have h := Nat.mod_add_div x p
      simp [show x/p=0 by omega,xp] at h
      omega
    have ypos : 0 < y/p := by
      apply Nat.pos_of_ne_zero
      intro z
      have h := Nat.mod_add_div y p
      simp [show y/p=0 by omega,yp] at h
      omega
    exact ne (quotient_inj ex ey (by omega))
  have sub : sel.map (fun x => x/p-1) ⊆ List.range (m-1) := by
    intro k hk
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hk
    have h := (bounds _ (List.mem_filter.mp hx).1).2
    have lt := (Nat.div_lt_iff_lt_mul (show 0<p by omega)).mpr h
    apply List.mem_range.mpr
    have ex := (List.mem_filter.mp hx).2
    have xp : x%p=0 := by simpa [expensive] using ex
    have xpos : 0 < x/p := by
      apply Nat.pos_of_ne_zero
      intro z
      have hd := Nat.mod_add_div x p
      simp [show x/p=0 by omega,xp] at hd
      have := (bounds _ (List.mem_filter.mp hx).1).1
      omega
    omega
  simpa [sel] using nodup.length_le_of_subset sub
end Cerny.Phase
namespace Cerny.Phase

theorem exact_budget {m p : Nat} (hm : 1 ≤ m) (hp : 2 ≤ p) :
    1+(m*p-2)*p+(m-1)*(2*(m*p)-2-p)+(m-1)*(p-2)*(m*p-1) = (m*p-1)*(m*p-1) := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le hm
  obtain ⟨a,rfl⟩ := Nat.exists_eq_add_of_le hp
  simp [Nat.add_mul,Nat.mul_add,Nat.mul_comm,Nat.add_assoc,Nat.add_comm,Nat.add_left_comm]
  rw [show a*2+(b*a*2+(2*(b*2)+4))-2-(a+2) = a+b*a*2+2*(b*2) by omega]
  rw [show a+(b*a+(2+b*2))-1=a+b*a+b*2+1 by omega, show a+(b*a+(2+b*2))-2=a+b*a+b*2 by omega]
  grind

theorem square_budget {m p : Nat} (hm : 1 ≤ m) (hp : 2 ≤ p)
    (xs : List Nat) (nd : xs.Nodup) (bd : ∀ x ∈ xs, 2 ≤ x ∧ x < m*p)
    (fee : Nat → Nat)
    (cost : ∀ x ∈ xs, fee x ≤ if expensive p x then 2*(m*p)-2 else p) :
    1+(xs.map fee).sum+(m-1)*(p-2)*(m*p-1) ≤ (m*p-1)*(m*p-1) := by
  have n2 : p ≤ m*p := by simpa using Nat.mul_le_mul_right p hm
  have h := fee_sum p (2*(m*p)-2-p) xs fee (by
    intro x hx
    have lim := cost _ hx
    cases e : expensive p x <;> simp [e] at * <;> omega)
  have sp := count_special hp xs nd bd
  have len : xs.length ≤ m*p-2 := by
    have nn : (xs.map (fun x => x-2)).Nodup := List.pairwise_map.mpr
      (nd.imp_of_mem (fun ha hb ne eq => ne (by have := (bd _ ha).1; have := (bd _ hb).1; omega)))
    have sub : xs.map (fun x => x-2) ⊆ List.range (m*p-2) := by
      intro y hy
      obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hy
      have := bd _ hx
      apply List.mem_range.mpr
      omega
    simpa using nn.length_le_of_subset sub
  have h1 := Nat.mul_le_mul_right p len
  have h2 := Nat.mul_le_mul_right (2*(m*p)-2-p) sp
  have ar := exact_budget hm hp
  omega
#print axioms square_budget
end Cerny.Phase
