# Reset thresholds of synchronizing automata

These notes study the length of a shortest word mapping all states of a deterministic automaton to one state. The general Černý conjecture remains open here.

* [Two distinct exceptional outputs](notes/distinctgate.md) uses separate suppression of the outputs and shares the entry letter with a prime-cycle reset.
* [Two exceptional inputs with a common image](notes/twogate.md) creates a pair of missing points at a prescribed distance on a prime cycle and pays for the final rotation.
* [A prime cycle with one exceptional input](notes/gate.md) handles a strongly biased letter without an average law, including binary automata with a prime cycle of size at most half the state count.
* [Averaging raw words before a single return](notes/rawlaw.md) allows splitting basins and nonsynchronizing padded maps under a projected mean condition.
* [A prime cycle in one congruence class](notes/basin.md) lifts a quotient bound and gives an infinite family where waiting for a full return after every letter incurs cubic cost.
* [Balanced returns on equal prime cycles](notes/balanced.md) drops fibre divisibility at height zero, for two cycles at any height, and when the cycle totals span all contrasts.
* [Changing measures under an averaged law](notes/mixture.md) drops cycle independence of the return distributions and gives two square criteria for equal prime cycles.
* [Returns with a common output law across input cycles](notes/orbitlaw.md) bounds the number of blocks using cyclotomic components, allowing the measure to change after each growth step.
* [Neutral returns](notes/neutral.md) removes the weighted imbalance hypothesis for two equal prime cycles of length at least 29 with two-to-one traffic and synchronizing returns.
* [Unequal traffic on two prime cycles](notes/massprime.md) proves the square for a class of returns with a two-to-one crossing ratio by restricting exceptional masses modulo the cycle length.
* [Counting unresolved sizes on a permutation](notes/returnlevels.md) allows return words of arbitrary rank and proves the square on two equal odd cycles with a transient chain of any length.
* [A repeated word for two cycles](notes/sweep.md) proves a reset bound of 2m^2+11m-3 on the 3m-state family with a forced long pair segment.
* [An unavoidable pair cost](notes/stretch.md) gives infinitely many strongly connected binary examples whose unique nonsingleton letter fibre needs n+2 steps for its first growth.
* [Cross-size sharing](notes/slices.md) tracks rank, nonlinearity and sharing simultaneously and rules out fixed slice budgets on six states.
* [Free closure and a six-state separation](notes/saturation.md) removes the classical rank cap and gives exact costs of 11, 8 and 7 at successive ranks for another extremal automaton.
* [Exact cost of shared nonlinear features](notes/exactshare.md) proves that sharing saves nothing at the tight rank on the classical family and determines the unique optimal payment pattern.
* [Moving the missing site](notes/tailcost.md) limits the asymptotic saving from sharing nonlinear features to one sixth of the separate cost on the classical family.
* [Adjacent phase costs](notes/windows2.md) proves a quadratic global lower bound on shared nonlinear directions in the classical example.
* [Shared features and schedules](notes/shared.md) removes the rank and separation assumptions from the classical local lower bound and characterizes global nonlinear cost by two kinds of rounds.
* [Counting nonlinear coordinates](notes/nonlinear.md) gives the exact minimum per size for the classical family under the separate tight rank budget and a local obstruction for shared spaces.
* [A sharp degree threshold](notes/degree.md) proves a linear lower bound for polynomial inverse-set features over any field and matches it with one nonlinear coordinate per size.
* [Inverse steps of either sign](notes/global-cut.md) charges all target sizes to one dimension budget and gives a family requiring a decrease along every inverse reset path.
* [Binary expansion before real cone coverage](notes/binary-cone.md) separates the deadlines by a linear gap and gives a size-specific subspace test allowing losses.
* [Counting reversible directions](notes/bridge.md) propagates a short-word cone modulo an earlier test and counts its full dimension in the expansion budget.
* [Flat delays and the sign of the first change](notes/plateau.md) shows that maximal extra waits can stay constant at every depth and bounds their cost by the sizes of delayed targets.
* [Extra wait for a positive gain](notes/delay.md) propagates a cone test to deeper layers and charges only increases in the expansion bound.
* [Drops of several blocks](notes/drops.md) bounds the formal dimension by the drop plus one and strengthens the saving across target sizes for arbitrary letter ranks.
* [Short directed differences](notes/projected.md) removes letter frequencies before testing a cone and gives an infinite synchronizing obstruction to automatic short-word covering.
* [Covering lower orders](notes/covering.md) uses auxiliary short words to remove lower frequencies and classifies gaps without active prime powers below min(3p,2q) sites.
* [Several maximal gaps](notes/multiple-gaps.md) proves the two-prime reflection bound below 2p sites of either sign and gives a budget without a sign restriction.
* [Paying for a chain of missing orders](notes/chain-payment.md) includes complete lines at the least-prime sign threshold for two odd primes.
* [The first exceptional sign pattern](notes/boundary-line.md) classifies the equality case for odd primitive projections and gives a position test for two reflections.
* [Few positive coordinates](notes/sparse-grid.md) gives a primitive projection lemma and a two-reflection test counting overloaded outputs, and disproves automatic top-space inclusion.
* [Small invariant grids](notes/small-grid.md) removes row conservation from the isolated top argument and allows selected spectral tests amid additional active orders.
* [Isolating the top order](notes/isolated-top.md) bounds inverse expansion from a signed short-word test and pays for a two-step test across arbitrarily long gaps.
* [Charging original edges](notes/origin-pairs.md) bounds contraction costs by a conflict graph and proves NP-completeness for the worst subset of a prescribed policy.
* [Histories of small edge sets](notes/edge-history.md) gives a polynomial bound computation at fixed width and an unbounded gap for estimating a prescribed policy.
* [Tight prices](notes/tight-prices.md) excludes single-letter-prefix ordered tree certificates on six states and gives a simultaneous accounting rule.
* [Ordered contractions of a moving tree](notes/peeling.md) gives an amortized reset certificate and a five-state separation between uniform and variable prices.
* [Splitting and returning across a cut](notes/split-return.md) gives a pair-graph criterion without cycle letters and removes the size threshold for flexible prime cycles.
* [Flexible returns to a prime cycle](notes/flexible-core.md) forces synchronization from a split and selectable destinations without fixed labels.
* [Selective return](notes/selective-return.md) bounds reset length using label-preserving paths to a cyclic subset.
* [Stationary mass levels](notes/weighted-levels.md) gives a potential for inverse growth and a stronger bound for weighted point differences.
* [Intersecting grid constraints](notes/grid-closure.md) proves the two-reflection bound for upward closed active orders on two odd primes, and a pairwise version on three, without a rank restriction.
* [Block sizes at a single merge](notes/merge-sizes.md) gives a square-root allowance for expansion delay under a balanced partition hypothesis.
* [Binary masks in the imbalance filtration](notes/binary-filtration.md) gives a conditional reset bound for general complete automata by counting the remaining sizes.
* [Delay of the first witness](notes/first-witness-delay.md) gives an exact n/2−1 example and a separate expansion test for balanced targets.
* [Witnesses inside a subgroup](notes/subgroup-witnesses.md) removes the generation hypothesis for synchronizing inputs and exhibits an exact n/2 delay before the steps generate.
* [Generating steps](notes/generating-steps.md) allows several directed witnesses whose steps generate the cycle together, even if none is a unit.
* [One directed boundary](notes/directed-boundary.md) counts the sizes requiring long placements and works even for a pointed imbalance cone.
* [A boundary test without an exchange letter](notes/boundary-cone.md) uses short word imbalances and applies to a three-letter family with no transposition in its semigroup.
* [An adjacent exchange](notes/adjacent-transfer.md) proves a boundary estimate on a family where charging a whole transfer layer exceeds the square.
* [Skipped mixed orders](notes/skipped-levels.md) characterizes all possible target sizes and charges transfer costs separately at each layer.
* [Successive frequency layers](notes/transfer-layers.md) give a two-reflection bound for mixed orders on a proper period, including only pq active in every degree p^a q with a ≥ 2.
* [The two-reflection bound in odd degree p²q](notes/transfer-p2q.md) treats arbitrary additional letters by transferring the order-pq space through a letter.
* [The remaining spectrum in odd degree p²q](notes/residual-p2q.md) reduces the reflection problem to a single active order and gives a sufficient condition on the first detection time of the top order.
* [An active order q](notes/second-prime.md) extends the two-reflection bound in odd degree p^a q to either active prime order.
* [Short word imbalances](notes/word-growth.md) remove the staircase width restriction under a rank test on short words.
* [A sector obstruction](notes/sector-obstruction.md) shows why optimizing nonnegative placement weights alone cannot give a uniform two-prime reserve.
* [Two active prime orders](notes/paired-orders.md) gives a two-reflection bound for p^a q^b under a width condition on the inactive mixed orders.
* [One active prime order](notes/prime-anchor.md) proves the two-reflection bound in degree p^a q for distinct primes with p odd and order p active.
* [A two-period budget](notes/two-period-budget.md) handles overlapping inactive periods with full lcm under a prime-power spectral condition.
* [Combining folded periods](notes/folded-budget.md) proves the two-reflection bound for a class with full-period indegree imbalance.
* [Compression from cliques of slow pairs](notes/slow-cliques.md) bounds each compression stage by a rank on the pair-distance graph.
* [A binary obstruction to enlarged cut spaces](notes/rotation-obstruction.md) disproves the global independent representative criterion even for unique shortest resets.
* [Exponentially many consecutive windows](notes/exponential-windows.md) rules out a polynomial window bound in the joint suffix dimension on unique shortest resets.
* [Repeated windows in dimension four](notes/four-dimensional-windows.md) bounds the number of disjoint witness pairs and forces a five-block partition at equality.
* [The terminal four-block space](notes/terminal-label.md) removes the concentration restriction for forests and shows that a failure needs a cycle of distinct planes.
* [Repeated links form paths](notes/double-links.md) uses the timing of shared two-block positions to restrict mixed failures to four-state concentrations or multiple cycles.
* [Sharing costs between forest labels](notes/mixed-labels.md) forces a four-block space in mixed height-two and height-three failures with no residual gain.
* [Counting positions of maximum height](notes/top-height.md) bounds repeated suffix spaces at arbitrary height and restricts mixed failures at heights two and three.
* [Two-dimensional splits and repeated suffix spaces](notes/two-dimensional-cuts.md) restricts minimal failures and excludes forest deficits up to two on low internal positions.
* [Joint projections for arbitrary forest deficits](notes/joint-cuts.md) bounds the required split arity and proves the decoder family misses exactly one layer choice.
* [Splitting output states](notes/split-rank.md) detects every strict gain over the forest score and resolves the dimension test when that score falls short by one.
* [A loss in the forest layers](notes/layer-obstruction.md) gives unique shortest binary resets that fail the layer test while admitting independent enlarged representatives at every position.
* [Packing all positions into forest layers](notes/forest-layers.md) gives a joint sufficient test using adjacent suffix partitions, with equality on the classical family.
* [Extra dimensions on the tight segment](notes/tight-surplus.md) covers arbitrarily many tight cuts together with three unrestricted internal cuts.
* [Triangular representatives for tight cuts](notes/triangular-reserve.md) preserves a whole nested family of ordinary cut spaces alongside arbitrarily many enlarged tight cuts.
* [One extra suffix and eleven local representatives](notes/eleven-slots.md) bounds the ordinary deficit through eleven cuts and repairs it using the next suffix.
* [Nine deficient cuts on a unique shortest reset](notes/delay-obstruction.md) disproves the simultaneous cut certificate even for strongly connected binary automata.
* [Periodic indegree imbalances](notes/periodic.md) gives a divisibility criterion in arbitrary degree under the two-reflection hypotheses.
* [Repetition forced by nine cuts](notes/nine-repetition.md) shows that a deficiency requires nonadjacent equal gaps and, on a lexicographically first shortest word, identical factors.
* [Four-state support and nine-cut spacing](notes/nine-spacing.md) classifies possible nine-cut failures and excludes them under an interval length condition.
* [Independent representatives through eight cuts](notes/eight-cuts.md) proves a sharp local result under interval deletion and bounds the support of any minimal failure.
* [Timing of three-cut obstructions](notes/triple-timing.md) uses equal-length prefix replacement to obtain one direction passing all triple tests.
* [Projected triangles](notes/triangle-anchors.md) extends reversal to a class of arbitrary partitions and gives a six-state shortest-word obstruction for tracked pairs.
* [Opposite orders](notes/opposite-orders.md) proves a reversal theorem for separated two-block pairs and sharpens the weighted row bound by averaging.
* [Weighted row ranks](notes/row-slots.md) gives a joint matching test for all cuts and proves its sharpness on classical words.
* [Latest starting vertices](notes/latest-start.md) gives a degree obstruction and a computer-assisted rank bound for chronological completion through a seven-state check.
* [Component cancellation](notes/component-pairs.md) proves completion for components covered by two vertices and gives an overlap test.
* [Bridge constraints](notes/bridge-pairs.md) extends fixed pair completion to graphs with vertex-disjoint cycles via a weighted cut identity.
* [Chronological exclusion and even cycles](notes/chronological-pairs.md) proves fixed pair completion for pseudoforests and bounds nullity by a vertex deletion number.
* [Completing the forced pairs](notes/ordered-completion.md) proves simultaneous independence with all default pairs and reduces ordered relations to one scalar per state.
* [A forced conflict for graph path certificates](notes/route-obstruction.md) gives a binary obstruction from five states onward and a completion using locally ordered sets.
* [Path matrices on connected graphs](notes/graph-basis.md) proves independence for arbitrary shortest-path ties off path graphs and gives an explicit determinant for growth from a cycle.
* [A tree basis for cut matrices](notes/tree-basis.md) completes all path matrices on any branching tree, with determinant of absolute value two and one explicit binary relation.
* [Endpoint replacements and the fixed tight quotient](notes/arc-basis.md) extends the prescribed classical tight list to a basis and bounds the shortfall for fixed-size subcollections.
* [Combining several non-tight cuts](notes/multi-reserve.md) proves a weighted joint bound and tests pair and triple pruning with a classical limit example.
* [Reserving a cut space alongside the tight segment](notes/row-reserve.md) bounds joint rank by restricting inside pairs and solving one local equation per outside state.
* [A gap for every vertex order](notes/order-gap.md) gives a seven-state counterexample to exact elimination and a rank guarantee for block elimination.
* [Shared cycles in cut spaces](notes/shared-cycles.md) gives a vertex elimination bound and a quadratic rank loss missed by testing cycles separately.
* [Reusing state pairs along chains](notes/chain-cuts.md) combines nested prefix images with tight cuts and describes the exact rank loss by vector-valued circulations.
* [Independent representatives for separated pairs](notes/separated-pairs.md) proves simultaneous independence on the full tight terminal segment by choosing one exterior fibre per cut.
* [Pivot orders for suffixes of rank two](notes/pivot-orders.md) gives an exact elimination test, a positive case for pairs and an infinite separation on deletion-minimal words.
* [Forests for simultaneous cut certificates](notes/forest-cuts.md) gives a whole-word graph test and proves simultaneous independence for large prefix images with a mixed extension.
* [Pair distances and terminal cut rank](notes/tight-pairs.md) bounds the rank deficit on every pair-tight terminal segment and gives a local independence test.
* [Bounded interval replacements](notes/bounded-replacements.md) gives exponentially long reset words whose shortest improving replacement is just two letters shorter than an optimal reset.
* [Cut spaces of shortest reset words](notes/shortest-cuts.md) proposes a general certificate, gives a trace-zero basis for the classical family and shows why testing interval deletions alone fails exponentially.
* [Separated four-cycle periods](notes/separated.md) gives an analytic rank bound and a small check of the limits of uniform extension.
* [Four-cycles of period 105L](notes/cycle-105.md) uses a sparse average and a finite rank certificate for an infinite family of target periods.
* [A four-cycle is necessary](notes/four-cycle.md) allows longer cycles, restricts triangle-free failures to four prime coordinates, and adds a second round of label tests.
* [A cycle obstruction in arbitrary odd degree](notes/cycle-obstruction.md) gives a transition-table test for two generating reflections with a rank n−2 letter and an exponential bound under fixed indegrees.
* [Four distinct odd primes](notes/four-primes.md) eliminates the four-cycle obstruction for squarefree degree with four primes, two generating reflections and a rank n−2 letter.
* [Three odd prime divisors](notes/three-primes.md) proves the two-reflection bound with a rank n−2 letter for arbitrary positive exponents on three distinct odd primes.
* [Two prime divisors](notes/staircase.md) proves the square bound for two generating reflections and a rank n−2 letter in degree p^a q^b for distinct odd primes.
* [Two binary tests](notes/two-tests.md) treats rank n−2 in odd degree when the matching periods have proper lcm or the letter preserves one coordinate.
* [Overlapping periods](notes/overlap.md) proves the square bound for two generating reflections and a rank n−2 letter when n is a product of three odd primes, allowing repetition.
* [Coprime periods and rank n−2](notes/coprime-cover.md) extends the reflection criterion to several periods and classifies the zero orders of a rank n−2 letter.
* [A cyclic span criterion in arbitrary degree](notes/reflection-span.md) covers two generating reflections with a rank n−1 letter, or more generally a suitable linear combination of indegree imbalances.
* [Two reflections in prime-power degree](notes/prime-power.md) proves the square bound for all prime powers with two generating reflections and arbitrary additional letters.
* [Two reflections in semiprime degree](notes/semiprime-reflections.md) proves the square bound for a natural dihedral action with arbitrary additional letters.
* [Rooted inverse images](notes/round14-proof.txt) gives a sharp square bound and an equality classification under additional hypotheses. The [canonical Lean theorem](notes/round14Automaton.lean) covers the rooted square bound.
* [Splits and rank deficiency](notes/round13-proof.txt) and [former-rank images](notes/round15-former-bridge.txt) give intermediate bounds.
* [Manuscripts](papers/) collect results on hard pairs, congruences and first-letter constraints. The [notes and supporting programs](notes/) retain the original numbering so that proofs and certificates can be cross-referenced. Finite-search counts have the scope stated in their respective notes.

To rerun the rooted checker use `python notes/round14-check.py --regression`. With Lean 4.33.1 and elan installed, run `./notes/round14-verify.ps1` in PowerShell. See each proof for references and the exact hypotheses.
