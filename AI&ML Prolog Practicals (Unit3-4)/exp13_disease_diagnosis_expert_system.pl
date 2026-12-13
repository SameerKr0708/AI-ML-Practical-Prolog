% ============================================================
% Exp 13 (title) : Rule-based Expert System for Disease Diagnosis
% using IF-THEN rules.
% NOTE: Educational demo only - NOT a substitute for a doctor.
% Run         : swipl -s exp13_disease_diagnosis_expert_system.pl
% Interactive : ?- diagnose.     (answer with  yes.  or  no.  )
% ============================================================

:- dynamic known/2.

symptom(sneezing).
symptom(runny_nose).
symptom(sore_throat).
symptom(fever).
symptom(body_ache).
symptom(cough).
symptom(fatigue).
symptom(chills_and_sweating).
symptom(severe_headache).
symptom(joint_pain).
symptom(skin_rash).
symptom(abdominal_pain).

% ---------- IF symptoms THEN disease ----------
disease(common_cold) :- ask(sneezing), ask(runny_nose), ask(sore_throat), \+ ask(fever).
disease(flu)         :- ask(fever), ask(body_ache), ask(cough), ask(fatigue).
disease(malaria)     :- ask(fever), ask(chills_and_sweating), ask(severe_headache).
disease(dengue)      :- ask(fever), ask(severe_headache), ask(joint_pain), ask(skin_rash).
disease(typhoid)     :- ask(fever), ask(abdominal_pain), ask(fatigue), \+ ask(cough).

advice(common_cold, 'Rest, drink warm fluids. Usually clears on its own.').
advice(flu,         'Rest, fluids, and see a doctor if symptoms are severe.').
advice(malaria,     'See a doctor immediately for a blood test.').
advice(dengue,      'See a doctor immediately; avoid self-medicating with aspirin.').
advice(typhoid,     'Consult a doctor for a blood/culture test.').

% ---------- Ask the user (answers are remembered) ----------
ask(Q) :- known(Q, yes), !.
ask(Q) :- known(Q, no),  !, fail.
ask(Q) :-
    format("Do you have: ~w? (yes. / no.) ", [Q]),
    read(Ans),
    assertz(known(Q, Ans)),
    Ans == yes.

report :-
    findall(D, disease(D), L0), sort(L0, L),
    (   L == []
    ->  writeln('No disease matches these symptoms. Please consult a doctor.')
    ;   forall(member(D, L),
               ( advice(D, A),
                 format("Possible disease: ~w~n  Advice: ~w~n", [D, A]) ))
    ).

diagnose :-
    retractall(known(_, _)),
    writeln('--- Disease Diagnosis Expert System ---'),
    report.

% ---------- Non-interactive demo ----------
demo_case(YesList) :-
    retractall(known(_, _)),
    forall(symptom(S),
           ( memberchk(S, YesList) -> assertz(known(S, yes)) ; assertz(known(S, no)) )),
    format("Symptoms: ~w~n", [YesList]),
    report, nl.

main :-
    demo_case([sneezing, runny_nose, sore_throat]),
    demo_case([fever, body_ache, cough, fatigue]),
    demo_case([fever, chills_and_sweating, severe_headache]),
    demo_case([fever, severe_headache, joint_pain, skin_rash]),
    demo_case([cough]),
    writeln('Type  ?- diagnose.  for the interactive version.').

:- initialization(main).
