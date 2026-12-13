% ============================================================
% Exp 14 : University Course Advisory Expert System
% Recommends elective courses based on student interests and skills
% Run   : swipl -s exp14_course_advisory_expert_system.pl
% Try   : ?- recommend(amit, C).     ?- advise(riya).
% ============================================================

% ---------- Student profiles ----------
interest(amit,  ai).
interest(amit,  data).
interest(riya,  web).
interest(riya,  design).
interest(neha,  security).
interest(neha,  cloud).
interest(karan, mobile).
interest(karan, ai).

has_skill(amit,  python).
has_skill(amit,  maths).
has_skill(amit,  statistics).
has_skill(riya,  html).
has_skill(riya,  css).
has_skill(riya,  javascript).
has_skill(neha,  networking).
has_skill(neha,  linux).
has_skill(karan, java).
has_skill(karan, python).

% ---------- Elective courses ----------
% course(Name, Area-of-interest)
course(machine_learning,  ai).
course(data_science,      data).
course(web_development,   web).
course(ui_ux_design,      design).
course(cyber_security,    security).
course(cloud_computing,   cloud).
course(app_development,   mobile).

% requires(Course, Skill): every listed skill is needed
requires(machine_learning, python).
requires(machine_learning, maths).
requires(data_science,     python).
requires(data_science,     statistics).
requires(web_development,  html).
requires(web_development,  css).
requires(web_development,  javascript).
requires(ui_ux_design,     html).
requires(ui_ux_design,     css).
requires(cyber_security,   networking).
requires(cloud_computing,  linux).
requires(app_development,  java).

% ---------- Inference rules ----------
% Fully recommended: interest matches AND all required skills present
recommend(S, C) :-
    interest(S, I),
    course(C, I),
    forall(requires(C, Sk), has_skill(S, Sk)).

% Interested but missing some skills
missing_skills(S, C, Missing) :-
    interest(S, I),
    course(C, I),
    findall(Sk, ( requires(C, Sk), \+ has_skill(S, Sk) ), Missing),
    Missing \== [].

advise(S) :-
    format("--- Advice for ~w ---~n", [S]),
    (   recommend(S, _) -> true ; writeln('  No fully matching course yet.') ),
    forall(recommend(S, C), format("  RECOMMENDED : ~w~n", [C])),
    forall(missing_skills(S, C, M),
           format("  LATER       : ~w (first learn: ~w)~n", [C, M])).

main :-
    forall(member(S, [amit, riya, neha, karan]), advise(S)).

:- initialization(main).
