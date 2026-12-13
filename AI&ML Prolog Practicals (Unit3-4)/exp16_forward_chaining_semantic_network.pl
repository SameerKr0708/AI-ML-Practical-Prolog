% ============================================================
% Exp 16 (description) : Semantic Network + Forward Chaining
% Knowledge is stored as a network of is_a / has / can links and
% new facts are inferred by repeatedly applying rules (forward chaining)
% until nothing new can be derived.
% Run   : swipl -s exp16_forward_chaining_semantic_network.pl
% ============================================================

:- dynamic fact/1.

% ---------- Semantic network (initial facts) ----------
%   animal --- has: skin, can: breathe
%     |-- bird --- has: wings, can: fly
%     |     |-- canary --- color: yellow, can: sing
%     |     '-- penguin --- can: swim   (cannot fly)
%     '-- fish --- has: gills, can: swim
%           '-- shark --- eats: fish
base(isa(bird, animal)).
base(isa(fish, animal)).
base(isa(canary, bird)).
base(isa(penguin, bird)).
base(isa(shark, fish)).
base(has(animal, skin)).
base(can(animal, breathe)).
base(has(bird, wings)).
base(can(bird, fly)).
base(has(fish, gills)).
base(can(fish, swim)).
base(color(canary, yellow)).
base(can(canary, sing)).
base(can(penguin, swim)).
base(cannot(penguin, fly)).      % exception to the 'birds can fly' default
base(eats(shark, fish)).

% ---------- Inference rules: rule(Name, Conditions, Conclusion) ----------
rule(transitive_isa, [isa(X, Y), isa(Y, Z)], isa(X, Z)).
rule(inherit_has,    [isa(X, Y), has(Y, P)], has(X, P)).
rule(inherit_can,    [isa(X, Y), can(Y, A), \+ cannot(X, A)], can(X, A)).

% ---------- Forward chaining engine ----------
holds([]).
holds([\+ C|Cs]) :- !, \+ fact(C), holds(Cs).    % negation as failure (for exceptions)
holds([C|Cs]) :- fact(C), holds(Cs).

new_inference :-
    rule(Name, Conds, Head),
    holds(Conds),
    \+ fact(Head),
    assertz(fact(Head)),
    format("  [~w] infers ~w~n", [Name, Head]).

forward_chain :-
    (   new_inference -> forward_chain ; true ).

load_facts :-
    retractall(fact(_)),
    forall(base(F), assertz(fact(F))).

main :-
    load_facts,
    writeln('Forward chaining over the semantic network:'),
    forward_chain,
    nl,
    writeln('Everything a canary is / has / can do:'),
    forall(( fact(isa(canary, X)) ),  format("  canary is a ~w~n", [X])),
    forall(( fact(has(canary, X)) ),  format("  canary has ~w~n", [X])),
    forall(( fact(can(canary, X)) ),  format("  canary can ~w~n", [X])),
    nl,
    writeln('Queries:'),
    ( fact(can(canary, fly))   -> writeln('  Can a canary fly?   yes') ; writeln('  Can a canary fly?   no') ),
    ( fact(has(shark, gills))  -> writeln('  Does a shark have gills?   yes') ; writeln('  Does a shark have gills?   no') ),
    ( fact(can(shark, fly))    -> writeln('  Can a shark fly?   yes') ; writeln('  Can a shark fly?   no') ),
    ( fact(can(penguin, fly))  -> writeln('  Can a penguin fly?   yes') ; writeln('  Can a penguin fly?   no (exception rule)') ).

:- initialization(main).
