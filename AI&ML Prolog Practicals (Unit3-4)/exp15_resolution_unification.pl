% ============================================================
% Exp 15 : Resolution Principle and Unification (First Order Logic)
% Part A : Unification examples
% Part B : A small resolution-refutation theorem prover
% Run    : swipl -s exp15_resolution_unification.pl
% ============================================================

% ------------------------------------------------------------
% PART A : UNIFICATION
% ------------------------------------------------------------
unify_demo(T1, T2) :-
    copy_term(T1-T2, C1-C2),
    numbervars(C1-C2, 0, _),
    (   unify_with_occurs_check(T1, T2)
    ->  numbervars(T1, 0, _),
        format("~W  and  ~W  UNIFY -> ~W~n",
               [C1, [numbervars(true)], C2, [numbervars(true)], T1, [numbervars(true)]])
    ;   format("~W  and  ~W  do NOT unify~n",
               [C1, [numbervars(true)], C2, [numbervars(true)]])
    ).

part_a :-
    writeln('=== Part A: Unification ==='),
    unify_demo(likes(john, _), likes(john, pizza)),                  % X = pizza
    unify_demo(f(_, g(_)), f(a, g(b))),                              % X = a, Y = b
    unify_demo(parent(_, bob), parent(tom, _)),                      % X = tom, Y = bob
    unify_demo(p(a, b), p(a, c)),                                    % fails (b \= c)
    unify_demo(f(a), g(a)),                                          % fails (different functors)
    unify_demo(X, f(X)),                                             % fails (occurs check)
    nl.

% ------------------------------------------------------------
% PART B : RESOLUTION REFUTATION
% A clause is a list of literals:  p(Atom) = positive, n(Atom) = negated.
% To prove Goal: add the NEGATION of the goal and derive the empty clause [].
% ------------------------------------------------------------

% resolvent(+Clause1, +Clause2, -Resolvent)
resolvent(C1, C2, R) :-
    copy_term(C1, D1),                 % rename variables apart
    copy_term(C2, D2),
    select(p(A), D1, R1),
    select(n(B), D2, R2),
    unify_with_occurs_check(A, B),
    append(R1, R2, R0),
    sort(R0, R).                       % remove duplicate literals

% Clause store entries: cl(Id, Literals, Origin)
refute(Clauses) :-
    findall(cl(Id, C, given), nth1(Id, Clauses, C), Store),
    length(Clauses, N), Next is N + 1,
    loop(Store, Next, 8).

loop(Store, Id, Depth) :-
    Depth > 0,
    findall(R-(I, J),
            ( member(cl(I, C1, _), Store),
              member(cl(J, C2, _), Store),
              I < J,
              resolvent(C1, C2, R) ),
            Rs),
    add_new(Rs, Store, Id, Store1, Id1),
    (   memberchk(cl(EId, [], _), Store1)
    ->  writeln('Proof (steps used):'),
        print_proof(Store1, EId),
        writeln('Empty clause [] derived  =>  the goal is PROVED (KB and negated goal are inconsistent).')
    ;   Id1 == Id
    ->  writeln('No refutation found  =>  goal cannot be proved.')
    ;   D1 is Depth - 1,
        loop(Store1, Id1, D1)
    ).
loop(_, _, 0) :- writeln('Depth limit reached  =>  goal not proved.').

add_new([], S, Id, S, Id).
add_new([R-(I, J)|T], S0, Id0, S, Id) :-
    (   member(cl(_, R2, _), S0), R2 =@= R
    ->  add_new(T, S0, Id0, S, Id)
    ;   append(S0, [cl(Id0, R, from(I, J))], S1),
        Id1 is Id0 + 1,
        add_new(T, S1, Id1, S, Id)
    ).

% Print only the clauses that contribute to the empty clause
print_proof(Store, EId) :-
    needed(Store, [EId], [], Ids0),
    sort(Ids0, Ids),
    forall(member(Id, Ids),
           ( memberchk(cl(Id, C, Org), Store), show_step(Id, C, Org) )).

needed(_, [], Acc, Acc).
needed(S, [Id|T], Acc, Out) :-
    (   memberchk(Id, Acc)
    ->  needed(S, T, Acc, Out)
    ;   memberchk(cl(Id, _, Org), S),
        (   Org = from(I, J) -> append(T, [I, J], T2) ; T2 = T ),
        needed(S, T2, [Id|Acc], Out)
    ).

show_step(Id, C, Org) :-
    copy_term(C, C2), numbervars(C2, 0, _),
    (   Org = from(I, J)
    ->  format("  ~w. ~W   [resolve ~w and ~w]~n", [Id, C2, [numbervars(true)], I, J])
    ;   format("  ~w. ~W   [given]~n", [Id, C2, [numbervars(true)]])
    ).

% ---------- Example 1 ----------
% All humans are mortal.  Socrates is a human.  Prove: Socrates is mortal.
example1 :-
    writeln('=== Example 1: Socrates ==='),
    KB = [ [n(human(X)), p(mortal(X))],        % human(x) -> mortal(x)
           [p(human(socrates))],               % human(socrates)
           [n(mortal(socrates))]               % negated goal
         ],
    refute(KB), nl.

% ---------- Example 2 ----------
% parent(tom,bob). parent(bob,ann).
% parent(x,y) & parent(y,z) -> grandparent(x,z).  Prove: grandparent(tom, ann).
example2 :-
    writeln('=== Example 2: Grandparent ==='),
    KB = [ [p(parent(tom, bob))],
           [p(parent(bob, ann))],
           [n(parent(X, Y)), n(parent(Y, Z)), p(grandparent(X, Z))],
           [n(grandparent(tom, ann))]
         ],
    refute(KB), nl.

% ---------- Example 3 (cannot be proved) ----------
example3 :-
    writeln('=== Example 3: Unprovable goal (Socrates is a god) ==='),
    KB = [ [n(human(X)), p(mortal(X))],
           [p(human(socrates))],
           [n(god(socrates))]
         ],
    refute(KB), nl.

main :- part_a, example1, example2, example3.

:- initialization(main).
