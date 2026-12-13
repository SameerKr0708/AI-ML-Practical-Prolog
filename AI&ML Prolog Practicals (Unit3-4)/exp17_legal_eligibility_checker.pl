% ============================================================
% Exp 17 (description) : Legal Eligibility Checker
% Voting, driving and employment eligibility using rule-based reasoning.
% NOTE: Simplified sample rules for learning, not legal advice.
% Run   : swipl -s exp17_legal_eligibility_checker.pl
% Try   : ?- eligible(amit, voting).     ?- report(riya).
% ============================================================

% person(Name, Age, IsCitizen)
person(amit,   25, yes).
person(riya,   17, yes).
person(neha,   19, no).
person(karan,  16, yes).
person(pooja,  45, yes).

% extra facts
has_driving_test(amit).
has_driving_test(pooja).
has_learner_licence(riya).
has_id_proof(amit).
has_id_proof(neha).
has_id_proof(pooja).
has_id_proof(riya).

% ---------- Rules ----------
eligible(P, voting) :-
    person(P, Age, yes),
    Age >= 18.

eligible(P, driving) :-
    person(P, Age, _),
    Age >= 18,
    has_driving_test(P).

eligible(P, learner_licence) :-
    person(P, Age, _),
    Age >= 16.

eligible(P, employment) :-
    person(P, Age, _),
    Age >= 18,
    has_id_proof(P).

eligible(P, part_time_work) :-
    person(P, Age, _),
    Age >= 15, Age < 18,
    has_id_proof(P).

% ---------- Reasons for rejection ----------
reason(P, voting, 'must be 18+ and a citizen') :- \+ eligible(P, voting).
reason(P, driving, 'must be 18+ and have passed the driving test') :- \+ eligible(P, driving).
reason(P, employment, 'must be 18+ and have an ID proof') :- \+ eligible(P, employment).
reason(P, part_time_work, 'must be aged 15-17 and have an ID proof') :- \+ eligible(P, part_time_work).

check(P, Right) :-
    (   eligible(P, Right)
    ->  format("  ~w: ELIGIBLE for ~w~n", [P, Right])
    ;   reason(P, Right, Why)
    ->  format("  ~w: NOT eligible for ~w (~w)~n", [P, Right, Why])
    ;   format("  ~w: NOT eligible for ~w~n", [P, Right])
    ).

report(P) :-
    person(P, Age, Citizen),
    format("--- ~w (age ~w, citizen: ~w) ---~n", [P, Age, Citizen]),
    forall(member(R, [voting, driving, employment, part_time_work]), check(P, R)).

main :- forall(person(P, _, _), report(P)).

:- initialization(main).
