"""Source-grounded exercise bank for Introduction to Topology, L2 Mathematics.

Statements are transcribed from the supplied Exercise Sheets N1 and N2.
Solution notes are learning explanations, not a formal proof checker.
"""
from __future__ import annotations

EXERCISES = [
    {
        "id":"n1-e1","sheet":"N1","number":1,"title":"A finite topological space",
        "topic":"Topologies, bases, neighborhoods, operators, Hausdorff",
        "statement":"Let X={a,b,c,d} and τ={∅, X, {a}, {d}, {a,d}}.",
        "parts":[
            "Prove that τ is a topology on X.",
            "Determine all open sets and all closed sets of (X,τ).",
            "Prove that B={X,{a},{d},{a,d}} is a basis for τ.",
            "For each x∈{a,b,c}, determine its neighborhood system.",
            "For A={a,b,c}, determine int(A), cl(A), and ∂A.",
            "Is (X,τ) Hausdorff? Justify."
        ],
        "solutions":[
            "∅ and X belong to τ. The union of any subfamily is one of ∅,{a},{d},{a,d},X; intersections of two members remain in τ, hence arbitrary finite intersections do too. Thus τ is a topology.",
            "Open sets are exactly τ. Closed sets are complements in X: X,∅,{b,c,d},{a,b,c},{b,c}.",
            "Every point of every open set lies in a member of B contained in that open set; here the nonempty members of τ are themselves in B. Also B⊆τ, so B generates τ.",
            "A neighborhood is any superset of an open set containing the point. For a: all supersets of {a}; for b and c: only X, since the only open set containing either point is X.",
            "int(A)={a}; cl(A)=X because the only closed set containing A is X; ∂A=cl(A)\\int(A)={b,c,d}.",
            "No. The only open neighborhood of b and c is X, so these distinct points cannot have disjoint open neighborhoods."
        ],
        "quiz":{
            "question":"Which is the complete family of closed sets for this space?",
            "options":["{∅,X,{b,c,d},{a,b,c},{b,c}}","{∅,X,{a},{d},{a,d}}","{∅,X,{b},{c},{b,c}}","P(X)"],
            "answer":0,
            "explanation":"Closed sets are complements in X of the five open sets. The complements are X, ∅, {b,c,d}, {a,b,c}, and {b,c}."
        }
    },
    {
        "id":"n1-e2","sheet":"N1","number":2,"title":"An ordered topology on [0,1)",
        "topic":"Topologies, basis, neighborhoods, interior, closure, boundary, limit points",
        "statement":"On X=[0,1), consider τ={[0,α): 0≤α≤1}.",
        "parts":[
            "Prove that τ is a topology on X.",
            "Determine all open sets and all closed sets.",
            "Prove that B={[0,α): 0<α≤1} is a basis for τ.",
            "Describe the neighborhood system of an arbitrary x∈X.",
            "For I=[1/4,3/4], determine its interior, closure, and boundary.",
            "Determine the isolated points and accumulation points of I."
        ],
        "solutions":[
            "The empty set is obtained at α=0 and X at α=1. An arbitrary union of initial intervals is again an initial interval (or ∅); a finite intersection is the interval with the smallest endpoint. Thus τ is a topology.",
            "The open sets are exactly [0,α), 0≤α≤1. Their complements are ∅ or [α,1), for 0≤α≤1 (with [1,1)=∅).",
            "Every nonempty open set in τ is itself a member of B, so the basis criterion is immediate: each point of an open set belongs to a basis member contained in it.",
            "For x∈[0,1), the open neighborhoods are [0,α) with x<α≤1; arbitrary neighborhoods are supersets in X of at least one such interval.",
            "int(I)=∅ because every nonempty open set [0,α) contains 0 and therefore cannot be contained in I. The closure is [1/4,1): these are exactly the points whose every open neighborhood meets I. Thus ∂I=[1/4,1).",
            "No point of I is isolated: every neighborhood [0,α) of x∈I contains other points of I. The accumulation points are [1/4,1) in X."
        ],
        "quiz":{
            "question":"For x∈[0,1), which condition makes [0,α) an open neighborhood of x?",
            "options":["0≤α≤x","x<α≤1","α=x","0<α<x"],
            "answer":1,
            "explanation":"The interval [0,α) contains x exactly when x<α; α is bounded above by 1."
        }
    },
    {
        "id":"n1-e3","sheet":"N1","number":3,"title":"The usual topology on R",
        "topic":"Usual topology, neighborhoods, subbasis, separability",
        "statement":"Define τu on R as all unions of open intervals (aλ,bλ), including the empty union.",
        "parts":[
            "Prove the three topology axioms for τu.",
            "Decide whether (1,3), [1,3], [2,4), and (2,4) are neighborhoods of x=2.",
            "Show (a,b)=(a,∞)∩(-∞,b), and explain why S={(−∞,r),(r,∞):r∈R} is a subbasis.",
            "Use countability of Q and density of Q in R to prove R is separable."
        ],
        "solutions":[
            "The empty union is ∅ and R is the union of all open intervals. Arbitrary unions of unions of intervals remain such unions. The intersection of two open intervals is open or empty; distributing intersection over unions proves finite-intersection closure.",
            "(1,3) is a neighborhood of 2; [1,3] is a neighborhood because it contains (1,3); [2,4) is not, since no open interval around 2 is contained in it; (2,4) is not because it does not contain 2.",
            "A point belongs to the intersection exactly when it is greater than a and less than b. Finite intersections of subbasic rays produce open intervals, which form a basis for τu; hence S is a subbasis.",
            "Q is countable and dense. Every nonempty open interval contains a rational q, so every nonempty open set meets Q. Thus Q is a countable dense subset and R is separable."
        ],
        "quiz":{
            "question":"Which listed set is NOT a neighborhood of 2 in the usual topology?",
            "options":["(1,3)","[1,3]","[2,4)","(2,4)"],
            "answer":3,
            "explanation":"A neighborhood of 2 must contain an open interval around 2. (2,4) does not contain 2."
        }
    },
    {
        "id":"n1-e4","sheet":"N1","number":4,"title":"The induced topology",
        "topic":"Subspace topology",
        "statement":"Let X={a,b,c}, τ={∅,{a},{a,b},X}, and Y={b,c}. Find the topology induced on Y.",
        "parts":["Compute {U∩Y : U∈τ}."],
        "solutions":["Intersect each open set with Y: ∅∩Y=∅, {a}∩Y=∅, {a,b}∩Y={b}, and X∩Y=Y. Therefore τY={∅,{b},Y}."]
        ,"quiz":{"question":"What is the induced topology on Y={b,c}?","options":["{∅,{b},Y}","{∅,{c},Y}","{∅,Y}","P(Y)"],"answer":0,"explanation":"The intersections U∩Y are ∅, ∅, {b}, and Y."}
    },
    {
        "id":"n1-e5","sheet":"N1","number":5,"title":"A product topology",
        "topic":"Product topology",
        "statement":"Let X={0,1} be discrete and Y={p,q} be indiscrete. List the nonempty basic open rectangles in X×Y and determine the product topology.",
        "parts":["List the nonempty basic open rectangles.","Determine the product topology on X×Y."],
        "solutions":["The nonempty open sets in X are {0},{1},X; in Y the only nonempty open set is Y. Thus the nonempty basic rectangles are {0}×Y, {1}×Y, and X×Y.","The product topology is {∅,{(0,p),(0,q)},{(1,p),(1,q)},X×Y}."]
        ,"quiz":{"question":"How many nonempty basic open rectangles are there?","options":["2","3","4","8"],"answer":1,"explanation":"There are three nonempty open choices in X and one in Y, giving three nonempty products."}
    },
    {
        "id":"n1-e6","sheet":"N1","number":6,"title":"Hausdorff and non-Hausdorff examples",
        "topic":"Hausdorff spaces",
        "statement":"Let X={a,b}. Show that the discrete topology P(X) is Hausdorff. Is the indiscrete topology {∅,X} Hausdorff?",
        "parts":["Prove that the discrete topology is Hausdorff.","Determine whether the indiscrete topology is Hausdorff."],
        "solutions":["For the distinct points a,b, the open sets {a} and {b} are disjoint neighborhoods. This separates the only pair of distinct points.","No. The only nonempty open set is X, so any two nonempty open neighborhoods intersect in X."]
        ,"quiz":{"question":"Why is the indiscrete topology on a two-point set not Hausdorff?","options":["It has too many open sets","Distinct points have no disjoint nonempty open neighborhoods","It has no closed sets","Every singleton is open"],"answer":1,"explanation":"The only nonempty open set is X, so two nonempty open neighborhoods cannot be disjoint."}
    },
    {
        "id":"n1-e7","sheet":"N1","number":7,"title":"Interior, closure, and accumulation points",
        "topic":"Topological operators and proof",
        "statement":"Let (X,τ) be a topological space, A⊆X, and A′ the set of points whose every neighborhood meets A\\{x}. Prove the four listed properties.",
        "parts":[
            "Prove int(A) is the largest open subset of A.",
            "Prove cl(A) is the smallest closed set containing A.",
            "Prove int(X\\A)=X\\cl(A) and cl(X\\A)=X\\int(A).",
            "Prove cl(A)=A∪A′ and ∂A=cl(A)\\int(A)."
        ],
        "solutions":[
            "The interior is the union of all open subsets of A. It is open, contained in A, and contains every open subset of A, so it is the largest one.",
            "The closure is the intersection of all closed supersets of A. It is closed, contains A, and is contained in every closed superset.",
            "By the neighborhood characterization, x∉cl(A) exactly when some open neighborhood of x misses A, equivalently x∈int(X\\A). Apply this identity to X\\A to obtain the second equality.",
            "A point is in cl(A) exactly when every neighborhood meets A. This means it is in A or every neighborhood meets A\\{x}, giving A∪A′. The boundary is closure minus interior by definition."
        ],
        "quiz":{"question":"Which description characterizes cl(A) in an arbitrary topological space?","options":["The union of all open subsets of A","The intersection of all closed supersets of A","The complement of A","The set of isolated points of A"],"answer":1,"explanation":"The closure is the smallest closed set containing A, hence the intersection of all closed supersets."}
    },
    {
        "id":"n1-e8","sheet":"N1","number":8,"title":"A sequence in a discrete space",
        "topic":"Convergence",
        "statement":"Let X={a,b} have the discrete topology and define xn=a for even n and xn=b for odd n. Does (xn) converge?",
        "parts":["Determine whether the sequence converges to any point of X, using neighborhoods."],
        "solutions":["It does not converge. In a discrete space, {a} and {b} are open neighborhoods. The sequence is not eventually in {a}, nor eventually in {b}, because both values occur infinitely often."]
        ,"quiz":{"question":"What prevents the alternating sequence from converging in the discrete topology?","options":["It is unbounded","It is not eventually constant","The space is infinite","The sequence has no terms"],"answer":1,"explanation":"Convergence to a in a discrete space requires eventual membership in {a}; convergence to b requires eventual membership in {b}. Neither happens."}
    },
    {
        "id":"n1-e9","sheet":"N1","number":9,"title":"Continuity and homeomorphism",
        "topic":"Continuous maps and homeomorphisms",
        "statement":"Let X={0,1} be discrete, Y={a,b} with σ={∅,{a},Y}, and f(0)=a, f(1)=b.",
        "parts":["Find inverse images of open sets in Y and prove continuity.","Determine whether f is a homeomorphism."],
        "solutions":["f⁻¹(∅)=∅, f⁻¹({a})={0}, and f⁻¹(Y)=X. All are open in X, so f is continuous.","The inverse map g:Y→X is not continuous: the open singleton {1}⊆X has preimage g⁻¹({1})={b}⊆Y, which is not open in Y. Thus f is not a homeomorphism."]
        ,"quiz":{"question":"Is f a homeomorphism?","options":["Yes, every continuous bijection is a homeomorphism","No, the inverse map is not continuous","No, f is not injective","No, f is not continuous"],"answer":1,"explanation":"For g=f⁻¹:Y→X, the open set {1}⊆X has preimage g⁻¹({1})={b}, which is not open in Y. Hence g is not continuous."}
    },
    {
        "id":"n1-e10","sheet":"N1","number":10,"title":"The discrete metric on N",
        "topic":"Metric balls, metric topology, separability",
        "statement":"On N define d(m,n)=0 if m=n and d(m,n)=1 otherwise.",
        "parts":["Find B(3,1/2), B(3,1), and B(3,2).","Determine the generated topology and whether the metric space is separable."],
        "solutions":["For the open-ball convention d(x,3)<r: B(3,1/2)={3}, B(3,1)= {3}, and B(3,2)=N.","Every singleton is an open ball, so the generated topology is discrete. A discrete space is separable exactly when it is countable; N itself is a countable dense subset."]
        ,"quiz":{"question":"What is B(3,1) for the open-ball definition d(x,3)<1?","options":["∅","{3}","{2,3,4}","N"],"answer":1,"explanation":"Only 3 has distance strictly less than 1 from 3; all other points have distance exactly 1."}
    },
    {
        "id":"n2-e1","sheet":"N2","number":1,"title":"Compactness from the definition",
        "topic":"Compactness and open covers",
        "statement":"Answer the four compactness questions: finite discrete spaces; N discrete; R usual; and N with τ={N}∪P(N*).",
        "parts":[
            "Prove every finite discrete space is compact.",
            "Is N with the discrete topology compact?",
            "Prove R with the usual topology is not compact.",
            "For τ={N}∪P(N*), prove (N,τ) is compact."
        ],
        "solutions":[
            "Any open cover of a finite set has a finite subcover: choose one covering member for each point.",
            "No. The singleton cover {{n}:n∈N} is an open cover with no finite subcover.",
            "The cover {(-n,n): n∈N*} covers R but no finite subfamily covers R, since a finite union is bounded.",
            "Any open cover must contain N itself to cover 0, because every proper open set is a subset of N* and misses 0. Thus the one-element subcover {N} suffices."
        ],
        "quiz":{"question":"Which open cover proves that N with the discrete topology is not compact?","options":["{N}","{{n}: n∈N}","{∅,N}","{(-n,n):n∈N}"],"answer":1,"explanation":"The singleton sets form an open cover, but no finite collection covers the infinite set N."}
    },
    {
        "id":"n2-e2","sheet":"N2","number":2,"title":"Finite-intersection property and closed subspaces",
        "topic":"Compactness, FIP, closed subsets",
        "statement":"For a topological space X, prove equivalence of open-cover compactness and the finite-intersection property for closed families; then prove every closed subset of a compact space is compact.",
        "parts":["Prove the equivalence (a) every open cover has a finite subcover iff (b) every family of closed sets with FIP has nonempty total intersection.","Prove that a closed subset of a compact space is compact."],
        "solutions":["Take complements: an open cover with no finite subcover corresponds to closed complements with the finite-intersection property but empty total intersection. Conversely, a closed FIP family with empty intersection has open complements covering X; a finite subcover contradicts FIP.","Let F be closed in compact X and let {Uᵢ} cover F by sets open in the subspace. Write Uᵢ=F∩Vᵢ with Vᵢ open in X. The family {Vᵢ} together with X\\F covers X. A finite subcover of X yields finitely many Uᵢ covering F."]
        ,"quiz":{"question":"What is the key operation used to convert the open-cover condition into the FIP condition?","options":["Taking complements","Taking closures","Taking interiors","Taking Cartesian products"],"answer":0,"explanation":"Complements turn open covers into families of closed sets, and finite subcovers correspond to finite intersections."}
    },
    {
        "id":"n2-e3","sheet":"N2","number":3,"title":"Compact metric spaces",
        "topic":"Total boundedness and sequential compactness",
        "statement":"Let (X,d) be a metric space. Prove every compact metric space is totally bounded and sequentially compact.",
        "parts":["Prove every compact metric space is totally bounded.","Prove every compact metric space is sequentially compact."],
        "solutions":["For ε>0, the family {B(x,ε):x∈X} is an open cover. Compactness gives a finite subcover, whose centers form a finite ε-net.","A standard proof uses compactness to show every infinite subset has an accumulation point, then selects a subsequence with distances below 1/k from that point. If the sequence has finite range, one value repeats infinitely often and gives a constant subsequence."]
        ,"quiz":{"question":"Which family directly proves total boundedness of a compact metric space?","options":["All closed balls of radius ε","All open balls B(x,ε), for x∈X","All singleton sets","All complements of finite sets"],"answer":1,"explanation":"The open balls of fixed positive radius cover X; compactness supplies a finite subcover, which is an ε-net."}
    },
    {
        "id":"n2-e4","sheet":"N2","number":4,"title":"Finite products of compact metric spaces",
        "topic":"Product metrics, subsequences, compactness",
        "statement":"Let (X,dX) and (Y,dY) be compact metric spaces with d×((x1,y1),(x2,y2))=max{dX(x1,x2),dY(y1,y2)}.",
        "parts":["Prove every sequence in X×Y has a convergent subsequence in d×.","Deduce that (X×Y,d×) is compact."],
        "solutions":["From a sequence (xn,yn), compactness of X gives a subsequence whose first coordinates converge. From that subsequence, compactness of Y gives a further subsequence whose second coordinates converge. The first coordinates still converge along the further subsequence. The maximum of the two coordinate distances therefore tends to zero.","The product metric is a metric. The preceding argument proves sequential compactness; by the compactness criterion for metric spaces (Theorem 3.13 in Chapter 3), sequential compactness implies compactness."]
        ,"quiz":{"question":"Why does the second subsequence selection preserve convergence of the first coordinate?","options":["Every subsequence of a convergent sequence converges to the same limit","Compactness forces all points to be equal","The max metric ignores the first coordinate","The second coordinate determines the first"],"answer":0,"explanation":"A subsequence of a convergent sequence retains the same limit, so the further subsequence converges in both coordinates."}
    },
    {
        "id": "ch2-15-1", "sheet": "CH2", "number": "15.1",
        "title": "Finite topological space",
        "topic": "Topology axioms, closed sets, interior, closure, boundary, accumulation and isolated points",
        "statement": "Let X={a,b,c} and τ={∅,{a},{a,b},X}.",
        "parts": [
            "Verify that τ is a topology and list all closed subsets of X.",
            "For A={a,b}, find the interior, closure and boundary of A.",
            "Find the accumulation points of A and identify its isolated points."
        ],
        "solutions": [
            "The family contains ∅ and X. Unions and finite intersections of its four members remain in τ, so it is a topology. Taking complements in X gives the closed sets ∅, {c}, {b,c}, and X.",
            "Since A itself is open, int(A)=A. The only closed set containing A is X, so cl(A)=X. Therefore ∂A=cl(A)\\int(A)={c}.",
            "The accumulation points are A′={b,c}. The point a is isolated because {a} is open and {a}∩A={a}; b is not isolated. Thus a is the only isolated point of A."
        ]
    },
    {
        "id": "ch2-15-2", "sheet": "CH2", "number": "15.2",
        "title": "Bases and subbases",
        "topic": "Finite intersections, basis criterion and generated topology",
        "statement": "Let X={1,2,3} and S={{1,2},{2,3}}.",
        "parts": [
            "List all finite intersections of members of S, including X.",
            "Verify that this family of finite intersections is a basis for a topology on X.",
            "List all open sets in the topology generated by S."
        ],
        "solutions": [
            "The finite intersections are X (the empty intersection), {1,2}, {2,3}, and {2}.",
            "They cover X because 1 and 2 belong to {1,2}, while 3 belongs to {2,3}. The only nontrivial overlap of the two distinct proper nonempty members is {1,2}∩{2,3}={2}, which is in the family. Hence the basis intersection condition holds.",
            "Take arbitrary unions of the basis members, including the empty union. The generated topology is {∅,{2},{1,2},{2,3},X}."
        ]
    },
    {
        "id": "ch2-15-3", "sheet": "CH2", "number": "15.3",
        "title": "Subspaces and continuous maps",
        "topic": "Induced topology, inverse images, continuity and homeomorphisms",
        "statement": "Let X={a,b,c} with τ={∅,{a},X}, and let A={a,b}. Give Y={0,1} the topology σ={∅,{0},Y}. Define f:X→Y by f(a)=0 and f(b)=f(c)=1.",
        "parts": [
            "Find the subspace topology on A.",
            "Compute the inverse images of the open sets in Y and determine whether f is continuous.",
            "Determine whether the restriction f|A:A→Y is a homeomorphism. Justify your answer."
        ],
        "solutions": [
            "Intersect each open set of X with A: ∅∩A=∅, {a}∩A={a}, and X∩A=A. Thus τA={∅,{a},A}.",
            "The open sets in Y are ∅, {0}, and Y. Their inverse images are ∅, {a}, and X, respectively. All are open in X, so f is continuous.",
            "The restriction maps a↦0 and b↦1, so it is bijective. It is continuous by the restriction theorem (or by checking the three open sets). Its inverse sends {a} to {0}, so the inverse is continuous as well. Therefore f|A is a homeomorphism."
        ]
    },
    {
        "id": "ch2-15-4", "sheet": "CH2", "number": "15.4",
        "title": "Convergence and separation",
        "topic": "Indiscrete topology, multiple limits and Hausdorff spaces",
        "statement": "Give X={0,1} the indiscrete topology.",
        "parts": [
            "Show that the sequence xₙ that alternates between 0 and 1 converges to both points.",
            "Is this space Hausdorff? Explain using open neighborhoods.",
            "Explain why a sequence in a Hausdorff space cannot have two distinct limits."
        ],
        "solutions": [
            "The only nonempty open set, and the only neighborhood of either point, is X. Every term of the sequence belongs to X. Hence the sequence converges to both 0 and 1.",
            "No. The only open neighborhood of either point is X, so two distinct points cannot have disjoint open neighborhoods.",
            "Suppose xₙ→x and xₙ→y with x≠y. Hausdorffness gives disjoint open neighborhoods U of x and V of y. Convergence makes the sequence eventually lie in U and eventually lie in V. From the larger of the two indices onward it must lie in U∩V=∅, a contradiction."
        ]
    },
    {
        "id": "ch2-15-5", "sheet": "CH2", "number": "15.5",
        "title": "Metric topologies",
        "topic": "Equivalent metrics, open balls, topology and sequence convergence",
        "statement": "On Rⁿ, let d₁(x,y)=Σᵢ|xᵢ−yᵢ| and d∞(x,y)=maxᵢ|xᵢ−yᵢ|.",
        "parts": [
            "Prove that d∞(x,y)≤d₁(x,y)≤n d∞(x,y).",
            "Use these inequalities to prove that d₁ and d∞ induce the same topology on Rⁿ.",
            "Deduce that a sequence converges in d₁ exactly when it converges in d∞."
        ],
        "solutions": [
            "Every coordinate difference is at most the sum of all coordinate differences, so taking the maximum gives d∞≤d₁. Each of the n coordinate differences is at most their maximum, so their sum is at most n d∞.",
            "For every r>0, B∞(x,r/n)⊆B₁(x,r)⊆B∞(x,r). These inclusions show that every ball for either metric contains a ball for the other metric around the same centre. Thus they generate the same open sets.",
            "If d₁(xₖ,x)→0, then d∞(xₖ,x)≤d₁(xₖ,x)→0. Conversely, if d∞(xₖ,x)→0, then d₁(xₖ,x)≤n d∞(xₖ,x)→0. Therefore the two notions of sequence convergence are equivalent."
        ]
    }

    ,
    {
        "id": "ch3-3-7-1", "sheet": "CH3", "number": "3.7.1",
        "title": "Finite-intersection characterization",
        "topic": "Open-cover compactness and the finite-intersection property",
        "statement": "Prove the finite-intersection characterization of the open-cover compactness property for a subset K⊆X.",
        "parts": ["Prove that every open cover of K has a finite subcover iff every family of relatively closed subsets of K with the finite-intersection property has nonempty total intersection."],
        "solutions": ["Work in the subspace K. If a closed family has empty total intersection, its open complements cover K; a finite subcover would give an empty finite intersection, contradicting FIP. Conversely, if an open cover has no finite subcover, the closed complements have the finite-intersection property but empty total intersection. This is exactly the complement argument in Theorem 3.6."]
    },
    {
        "id": "ch3-3-7-2", "sheet": "CH3", "number": "3.7.2",
        "title": "An open cover of (0,1)",
        "topic": "Open covers and noncompactness",
        "statement": "Give an open cover of (0,1) with no finite subcover.",
        "parts": ["Use the family {(1/n,1): n≥2} and prove that it covers (0,1) but has no finite subcover."],
        "solutions": ["Every x∈(0,1) belongs to some (1/n,1): choose n large enough that 1/n<x. A finite subfamily has a largest index N, and its union is (1/N,1), which misses points of (0,1/N]. Thus no finite subfamily covers (0,1)."]
    },
    {
        "id": "ch3-3-7-3", "sheet": "CH3", "number": "3.7.3",
        "title": "Compact subsets of Hausdorff spaces",
        "topic": "Hausdorff separation and compactness",
        "statement": "Prove that an open-cover compact subset of a Hausdorff space is closed.",
        "parts": ["Let X be Hausdorff and K⊆X have the open-cover finite-subcover property. Prove K is closed."],
        "solutions": ["Fix x∈X\\K. For each y∈K choose disjoint open neighborhoods V_y of y and W_y of x. The V_y cover K, so finitely many V_y1,…,V_ym cover K. The finite intersection W=W_y1∩…∩W_ym is an open neighborhood of x disjoint from K. Thus every point outside K has an open neighborhood in X\\K, so K is closed."]
    },
    {
        "id": "ch3-3-7-4", "sheet": "CH3", "number": "3.7.4",
        "title": "Compactness in the real line",
        "topic": "Heine–Borel and closed bounded subsets of R",
        "statement": "Decide compactness in R for [2,5], (2,5], [2,∞), Z, and {0}∪{1/n:n≥1}.",
        "parts": ["Classify each set as compact or noncompact, justifying the answer with Heine–Borel."],
        "solutions": ["[2,5] is closed and bounded, hence compact. (2,5] is bounded but not closed because 2 is a limit point not in the set, so it is not compact. [2,∞) is closed but unbounded, so it is not compact. Z is closed and unbounded, so it is not compact. {0}∪{1/n:n≥1} is closed and bounded, hence compact."]
    },
    {
        "id": "ch3-3-7-5", "sheet": "CH3", "number": "3.7.5",
        "title": "Compact metric spaces are totally bounded",
        "topic": "Total boundedness and epsilon-nets",
        "statement": "Prove that every compact metric space is totally bounded.",
        "parts": ["For an arbitrary ε>0, construct a finite ε-net."],
        "solutions": ["Fix ε>0. The family of all open balls {B(x,ε):x∈X} covers X. Compactness gives a finite subcover B(x₁,ε),…,B(xₘ,ε). The centers {x₁,…,xₘ} form a finite ε-net, so X is totally bounded."]
    },
    {
        "id": "ch3-3-7-6", "sheet": "CH3", "number": "3.7.6",
        "title": "Bounded but not compact",
        "topic": "Discrete metric and total boundedness",
        "statement": "Give a bounded metric space that is not compact, and explain why it is not totally bounded.",
        "parts": ["Use an infinite set with the discrete metric and justify boundedness and failure of total boundedness."],
        "solutions": ["Let D be infinite and define d(x,y)=0 if x=y and 1 otherwise. Its diameter is at most 1, so it is bounded. For 0<ε<1 every open ε-ball is a singleton. No finite collection of singleton balls covers infinite D, so D is not totally bounded and therefore not compact."]
    },
    {
        "id": "ch3-3-7-7", "sheet": "CH3", "number": "3.7.7",
        "title": "Products of compact metric spaces",
        "topic": "Max product metric and subsequence extraction",
        "statement": "Prove compactness of X×Y for compact metric spaces X and Y by subsequence extraction.",
        "parts": ["Use d×((x₁,y₁),(x₂,y₂))=max{dX(x₁,x₂),dY(y₁,y₂)} and prove every sequence has a convergent subsequence."],
        "solutions": ["Given ((x_n,y_n)), compactness of X gives a subsequence whose first coordinates converge to x. From it, compactness of Y gives a further subsequence whose second coordinates converge to y. The first coordinates still converge to x along this further subsequence. The maximum of the two coordinate distances tends to zero, so the product subsequence converges in d×. Thus X×Y is sequentially compact and hence compact by Theorem 3.13."]
    },
    {
        "id": "ch3-3-7-8", "sheet": "CH3", "number": "3.7.8",
        "title": "Extreme values on [0,1]",
        "topic": "Extreme value theorem",
        "statement": "Let f:[0,1]→R be f(x)=x(1−x).",
        "parts": ["Find min f and max f, and identify where each is attained."],
        "solutions": ["We have f(x)=x−x², a concave quadratic with vertex at x=1/2. The maximum is f(1/2)=1/4. At the endpoints f(0)=f(1)=0, which is the minimum. Thus min f=0 is attained at x=0 and x=1, and max f=1/4 is attained at x=1/2."]
    },
    {
        "id": "ch3-3-7-9", "sheet": "CH3", "number": "3.7.9",
        "title": "Heine–Cantor theorem",
        "topic": "Uniform continuity on compact metric spaces",
        "statement": "Prove that every continuous map from a compact metric space is uniformly continuous.",
        "parts": ["Prove the Heine–Cantor theorem for f:X→Y, where X is compact metric and Y is metric."],
        "solutions": ["Assume uniform continuity fails. Then some ε₀>0 and sequences x_n,y_n satisfy dX(x_n,y_n)<1/n while dY(f(x_n),f(y_n))≥ε₀. Compactness gives a subsequence x_nk→x. Since dX(x_nk,y_nk)→0, also y_nk→x. Continuity implies both image subsequences converge to f(x), so their mutual distances tend to zero, contradicting the lower bound ε₀. Hence f is uniformly continuous."]
    },
    {
        "id": "ch3-3-7-10", "sheet": "CH3", "number": "3.7.10",
        "title": "Local compactness of (0,1)",
        "topic": "Compact neighborhoods and local compactness",
        "statement": "Show that (0,1) is locally compact but not compact.",
        "parts": ["For each x∈(0,1), find a compact neighborhood contained in (0,1), then show (0,1) is not compact."],
        "solutions": ["Choose r with 0<r<min{x,1−x}. Then x∈(x−r,x+r)⊆[x−r,x+r]⊆(0,1). The closed interval [x−r,x+r] is compact by Proposition 3.19, so it is a compact neighborhood of x. Thus (0,1) is locally compact. It is not compact because it is not closed in R; equivalently, the open cover {(1/n,1):n≥2} has no finite subcover."]
    }

    {
        "id": "n3-e1", "sheet": "N3", "number": 1,
        "title": "Cauchy sequences in metric spaces",
        "topic": "Metric convergence, Cauchy sequences, boundedness and subsequences",
        "statement": "Let (X,d) be a metric space. Prove the following statements:",
        "parts": [
            "Every convergent sequence is a Cauchy sequence.",
            "Every Cauchy sequence is bounded.",
            "Every subsequence of a Cauchy sequence is a Cauchy sequence.",
            "If a Cauchy sequence has a convergent subsequence, then the sequence itself converges."
        ],
        "solutions": [
            "Suppose xₙ→x. Let ε>0. Choose N such that n≥N implies d(xₙ,x)<ε/2. For m,n≥N, the triangle inequality gives d(xₙ,xₘ)≤d(xₙ,x)+d(x,xₘ)<ε. Hence (xₙ) is Cauchy.",
            "Choose N such that m,n≥N implies d(xₙ,xₘ)<1. In particular, d(xₙ,x_N)<1 for n≥N. The finitely many earlier terms have a finite maximum distance from x_N. A sufficiently large ball centred at x_N therefore contains the entire sequence.",
            "Let (x_{nₖ}) be a subsequence and ε>0. Choose N such that m,n≥N implies d(xₙ,xₘ)<ε. Since nₖ is increasing, choose K with n_K≥N. Then k,l≥K implies nₖ,n_l≥N, so d(x_{nₖ},x_{n_l})<ε.",
            "Suppose x_{nₖ}→x. Given ε>0, choose N such that m,n≥N implies d(xₙ,xₘ)<ε/2. Choose k with nₖ≥N and d(x_{nₖ},x)<ε/2. For every n≥N, d(xₙ,x)≤d(xₙ,x_{nₖ})+d(x_{nₖ},x)<ε. Thus xₙ→x."
        ]
    },
    {
        "id": "n3-e2", "sheet": "N3", "number": 2,
        "title": "Completeness of the real line and the open unit interval",
        "topic": "Complete metric spaces and induced metrics",
        "statement": "Prove that ℝ, equipped with the usual metric d(x,y)=|x−y|, is a complete metric space. Show also that (0,1), equipped with the induced metric, is not complete.",
        "parts": [
            "Prove that (ℝ,|x−y|) is complete.",
            "Prove that ((0,1),|x−y|) is not complete."
        ],
        "solutions": [
            "Let (xₙ) be Cauchy in ℝ. It is bounded. For each n put aₙ=inf{xₖ:k≥n} and bₙ=sup{xₖ:k≥n}. The sequence aₙ increases and bₙ decreases, and both are bounded, so by the least-upper-bound property they converge to a and b. The Cauchy condition implies bₙ−aₙ→0: for any ε>0, all sufficiently late terms lie within ε of each other, so the diameter of each sufficiently late tail is at most ε. Thus a=b=L. Since aₙ≤xₙ≤bₙ, the squeeze theorem gives xₙ→L∈ℝ.",
            "Take xₙ=1/(n+1), n≥1. All terms lie in (0,1), and xₙ→0 in ℝ, so it is Cauchy for the induced metric because that metric uses the same distances. Its only possible limit in ℝ is 0, which does not belong to (0,1). Therefore it has no limit in (0,1), and the space is not complete."
        ]
    },
    {
        "id": "n3-e3", "sheet": "N3", "number": 3,
        "title": "Complete subsets and closed subsets",
        "topic": "Completeness, closedness and induced metrics",
        "statement": "Let (X,d) be a metric space and let A⊆X, equipped with the induced metric. Prove the following statements:",
        "parts": [
            "If A is complete, then A is closed in X.",
            "If X is complete and A is closed in X, then A is complete."
        ],
        "solutions": [
            "Let x∈cl(A). Choose aₙ∈A with d(aₙ,x)<1/(n+1). Then aₙ→x in X, hence (aₙ) is Cauchy. It is Cauchy in A as well. Since A is complete, aₙ→a for some a∈A. Uniqueness of limits in a metric space gives a=x, so x∈A. Thus cl(A)⊆A and A is closed.",
            "Let (aₙ) be Cauchy in A. Because the metric is induced, it is Cauchy in X. Completeness of X gives x∈X with aₙ→x. Since A is closed and every aₙ belongs to A, x∈A. Hence the sequence converges in A, proving that A is complete."
        ]
    },

]

def get_exercises(sheet: str = "ALL") -> list[dict]:
    """Return defensive copies of exercises for the requested sheet."""
    import copy
    if sheet not in {"ALL", "N1", "N2", "N3", "CH2", "CH3"}:
        raise ValueError("Sheet must be ALL, N1, N2, N3, CH2, or CH3.")
    return copy.deepcopy([e for e in EXERCISES if sheet == "ALL" or e["sheet"] == sheet])
