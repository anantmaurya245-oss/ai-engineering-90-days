# Daily mentor system

## Every day
1. **Teach:** concept + real example + common trap.
2. **Code:** exercise first, hints before solution.
3. **Assignment:** one artefact that can be shown on GitHub.
4. **Assess:** 5 questions — 2 theory, 2 coding/debugging, 1 explanation in plain English/Hinglish.
5. **Review:** mentor checks submitted code/output, names bugs, suggests refactor.
6. **Commit:** notes + code + honest status. No fake completion.

## Submission format
Send: code file/notebook link or paste, output screenshot/text, answers to 5 questions, one line: "sabse confusing part ___ tha".

## Weekly assessment (Days 7, 14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84; final Day 89–90)
- Timed coding test
- Theory questions
- GitHub review: commits, README, structure, tests
- Score /100: Theory 25, Coding 35, Project/GitHub 25, Communication 15
- Weak areas + repair tasks before next heavy topic

## Git workflow taught in this sprint
```bash
git switch -c day-XX-topic
git status
git add <specific files>
git commit -m "Day XX: topic"
git push -u origin day-XX-topic
# open PR on GitHub, review diff, merge, then:
git switch main
git pull
```
Small daily notes may go directly to `main` once the workflow is learned; project features use branches + PRs.
