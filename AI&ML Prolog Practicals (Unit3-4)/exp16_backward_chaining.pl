% ============================================================
% Exp 16 (title) : Backward Chaining (goal-driven reasoning)
% Animal identification rule base. To prove a goal we look for a rule
% whose conclusion matches it and then try to prove its conditions.
% Run   : swipl -s exp16_backward_chaining.pl
% Try   : ?- prove(is_a(tiger)).    ?- identify(What).
% ============================================================

% ---------- Observed facts ----------
observed(has_hair).
observed(eats_meat).
observed(tawny_colour).
observed(black_stripes).

% ---------- Rules: rule(Conclusion, [Conditions]) ----------
rule(mammal,    [has_hair]).
rule(mammal,    [gives_milk]).
rule(bird,      [has_feathers]).
rule(bird,      [flies, lays_eggs]).
rule(carnivore, [eats_meat]).
rule(cheetah,   [mammal, carnivore, tawny_colour, dark_spots]).
rule(tiger,     [mammal, carnivore, tawny_colour, black_stripes]).
rule(penguin,   [bird, does_not_fly, swims, black_and_white]).
rule(albatross, [bird, flies_well]).

% ---------- Backward chaining ----------
prove(Goal) :- prove(Goal, 0).

prove(Goal, D) :-
    observed(Goal),
    indent(D), format("~w is an observed FACT~n", [Goal]).
prove(Goal, D) :-
    rule(Goal, Conds),
    indent(D), format("To prove ~w we need ~w~n", [Goal, Conds]),
    D1 is D + 1,
    prove_all(Conds, D1),
    indent(D), format("=> ~w is PROVED~n", [Goal]).

prove_all([], _).
prove_all([C|Cs], D) :- prove(C, D), prove_all(Cs, D).

indent(D) :- N is D * 3, forall(between(1, N, _), write(' ')).

is_a(Animal) :- prove(Animal).

identify(What) :-
    member(What, [cheetah, tiger, penguin, albatross]),
    prove(What), !.

main :-
    writeln('Goal: is the animal a tiger?'),
    ( is_a(tiger) -> writeln('RESULT: yes, it is a tiger') ; writeln('RESULT: cannot prove tiger') ),
    nl,
    writeln('Goal: is the animal a cheetah?'),
    ( is_a(cheetah) -> writeln('RESULT: yes, it is a cheetah') ; writeln('RESULT: cannot prove cheetah (no dark_spots observed)') ).

:- initialization(main).
