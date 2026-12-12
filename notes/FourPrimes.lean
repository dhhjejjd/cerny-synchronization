import Std
namespace FourPrimes

-- For absent edge pq the five Booleans encode pr,ps,qr,qs,rs.
def graphClaim (a b c d e : Bool) : Bool :=
  (!(a && b) || e) || (!(c && d) || e) || (a && b && c && d && !e)

theorem nonedge : ∀ a b c d e : Bool, graphClaim a b c d e = true := by decide

inductive Axis where
  | fixed | row | col
  deriving DecidableEq
open Axis

def opposite (x y : Axis) : Bool :=
  (x == row && y == col) || (x == col && y == row)

def valid (a b c d : Axis) : Bool :=
  let cross := opposite a c || opposite a d || opposite b c || opposite b d
  !cross && (opposite a b || opposite c d)

def dichotomy (a b c d : Axis) : Bool :=
  (opposite a b && c == fixed && d == fixed) ||
  (opposite c d && a == fixed && b == fixed)

theorem orientation : ∀ a b c d : Axis,
    (valid a b c d && !dichotomy a b c d) = false := by
  intro a b c d
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem modular (M base uniform i j : Nat) (hm : 2 ≤ M)
    (ha : base + 1 = uniform + M*i)
    (hb : base = uniform + M*j) : False := by
  have he : M*i = M*j + 1 := by omega
  have hd : M ∣ M*j + 1 := by rw [← he]; exact Nat.dvd_mul_right M i
  have h1 : M ∣ 1 := (Nat.dvd_add_right (Nat.dvd_mul_right M j)).mp hd
  have := Nat.le_of_dvd (by decide : 0 < 1) h1
  omega
end FourPrimes
