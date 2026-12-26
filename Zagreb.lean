import Std

/-!
Kernel-checked witnesses at n = 68, with 46 leaves.

A tree is built from vertex 1. Entry i in the parent list introduces
vertex i+2 by a single edge to an existing vertex, numbering entries
from zero. This constructive representation enforces connectivity
and acyclicity. The certificate compares these two trees. Optimality
over all trees is proved separately in the article.
-/

namespace Zagreb
set_option maxHeartbeats 8000000
set_option maxRecDepth 12000

/-- Edges attached from vertex v onwards. The parent is listed first. -/
def edgesFrom : Nat → List Nat → List (Nat × Nat)
  | _, [] => []
  | v, p :: ps => (p,v) :: edgesFrom (v+1) ps

def edges (ps : List Nat) := edgesFrom 2 ps

/-- Each edge joins a fresh vertex to one of the old vertices. -/
def legal (ps : List Nat) : Bool :=
  (edges ps).all fun e => decide (1 ≤ e.1 ∧ e.1 < e.2)

def isTree (n : Nat) (ps : List Nat) : Prop :=
  ps.length + 1 = n ∧ legal ps = true

instance (n : Nat) (ps : List Nat) : Decidable (isTree n ps) := by
  unfold isTree
  infer_instance

def degree (ps : List Nat) (v : Nat) : Nat :=
  ((edges ps).filter fun e => e.1 == v || e.2 == v).length

def degrees (ps : List Nat) :=
  (List.range (ps.length+1)).map fun i => degree ps (i+1)

def frequency (ps : List Nat) (d : Nat) :=
  ((degrees ps).filter fun x => x == d).length

def chemical (ps : List Nat) :=
  (degrees ps).all fun d => decide (d ≤ 4)

def index (ps : List Nat) : Nat :=
  (edges ps).foldr (fun e acc => (degree ps e.1 + degree ps e.2) * acc) 1

/-- A path of 22 vertices with free positions filled by leaves. -/
def treeA : List Nat :=
  ((List.range 21).map (·+1)) ++ [1,1,1] ++
  ((List.range 20).flatMap fun i => [i+2,i+2]) ++ [22,22,22]

/-- Four degree-five vertices on a path, with fourteen degree-four
neighbors and four degree-three vertices. The rest are leaves. -/
def treeB : List Nat :=
  [1,2,3] ++ [1,1,1,1,2,2,2,3,3,3,4,4,4,4] ++ [5,6,7,8] ++
  ((List.range 4).flatMap fun i => [i+5,i+5]) ++
  ((List.range 10).flatMap fun i => [i+9,i+9,i+9]) ++
  ((List.range 4).flatMap fun i => [i+19,i+19])

theorem chemical_witness :
    isTree 68 treeA ∧ chemical treeA = true ∧
    frequency treeA 1 = 46 ∧ frequency treeA 4 = 22 ∧
    index treeA = 5^46 * 8^21 := by
  decide +kernel

theorem unrestricted_witness :
    isTree 68 treeB ∧ chemical treeB = false ∧
    frequency treeB 1 = 46 ∧ frequency treeB 3 = 4 ∧
    frequency treeB 4 = 14 ∧ frequency treeB 5 = 4 ∧
    index treeB = 4^8 * 5^38 * 7^4 * 9^14 * 10^3 := by
  decide +kernel

theorem witness_comparison :
    ∃ a b : List Nat, isTree 68 a ∧ isTree 68 b ∧
      frequency a 1 = 46 ∧ frequency b 1 = 46 ∧
      chemical a = true ∧ chemical b = false ∧
      index b < index a := by
  obtain ⟨ha, ca, la, _, ia⟩ := chemical_witness
  obtain ⟨hb, cb, lb, _, _, _, ib⟩ := unrestricted_witness
  refine ⟨treeA, treeB, ha, hb, la, lb, ca, cb, ?_⟩
  rw [ib, ia]
  decide +kernel

#print axioms chemical_witness
#print axioms unrestricted_witness
#print axioms witness_comparison
end Zagreb
