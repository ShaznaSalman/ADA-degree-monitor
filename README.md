# ADA-degree-monitor

A GitHub-style study guide and progress monitor for the **BSc (External) in Applied Data Analytics**, University of Colombo (2026 intake, Level I).

No install, no build step: open `index.html` in a browser, or use the hosted version (see *Use it on your phone* below).

## What it shows

| Tab | What it does |
|---|---|
| **Overview** | GPA, credits, class range, countdown to the next exam, a *degree graph*, a year-long *study activity* heatmap (milestones closed, files ticked and quizzes taken), what is coming up, what to study next, **weak spots** (section quizzes not yet passed – next exam first, then re-sits), an **awaiting results** prompt, a **Re-sits** card (exam date per re-sit, countdown, readiness from quizzes, daily papers, Steps and tasks, today's plan; daily reminder and a weekly nudge while dates are missing), the **DA1015 report checklist** (25 steps for the commuting-survey report, with a deadline pace), a **study timer** (Pomodoro, logs minutes per subject; ‘Study this week’ KPI) and **exam readiness** per upcoming exam (milestones, sections, quiz scores and flashcards combined). |
| **Milestones** | Every subject is a milestone due on its exam date. Lectures, practice sheets, past papers, revision sheets, tutorials, mocks, recall papers and formula sheets are issues – tick one to close it. |
| **Subjects & grades** | All 15 Level I subjects, credits, exam dates, grade picker, grade points, status, prerequisites, Level I Certificate checks and the First Class "points budget". |
| **Timetable** | The 2026 Level I lecture schedule from the official sheet, filterable by subject, with exams and deadlines highlighted. |
| **Study guide** | What to study now, how to study one subject, how subjects connect, handbook rules, exam tactics, where files are. |
| **Learn** | Each subject split into sections (one per lecture). Tick each file as you cover it; a section is **complete** only when all its files are ticked **and** its quiz is passed at 80%+. |
| **Quiz** | 591 MCQs (every section has at least 8 question types) covering every lecture of DA1011, DA1013, DA1014, DA1002, DA1004 and DA1005. Pick a subject/section and a length; every attempt gets new questions, is timed, saved and reviewable (your answer, the correct answer and why). Leaderboard of all attempts, per-subject best/average, and *practise my mistakes*. An unfinished quiz is saved after every answer and can be resumed later. **Exam mode**: timed at 1.2 min per question and submitted automatically when time runs out. |
| **Flashcards** | 556 cards from the recall papers, worked examples, formula sheets and the DA1013 method guide (spot it · rule · why), by subject, lesson and type. Spaced repetition: Again / Hard / Good / Easy decide when each card returns. Keyboard: Space, 1–4. |
| **Daily ⚔** | A new paper for every chosen subject every day (10, 15 or 20 questions). Numeric questions for DA1002, DA1005, DA1011, DA1013 and DA1014 (68 question types: probability, counting, Excel functions, distributions, IR metrics) are generated from new numbers each day (same paper on every device); concept questions come from the bank, never-seen ones first. Finish a paper the same day for +10 to +30 rating; each missed paper costs −25. Leagues (Iron → Bronze → Silver → Gold → Platinum → Diamond), day streaks, XP and levels from everything you do, 28 badges, a rating graph and an evening reminder. |
| **Steps** | 53 calculation types – DA1013 (33) and the re-sits DA1002 (10: counting, sets, probability rules, Bayes) and DA1005 (10: references, IF/AND/OR, COUNTIF family, text, rounding, dates): how to spot it, the rule, why it works, a worked example, and a do-along with blanks that are checked as you type (z to 2 d.p., probabilities to 4 d.p.). |
| **Materials** | Every study file, organised by semester and subject, with search; open or download any file, or download everything as a zip. |
| **Handbook** | The 2026 programme handbook inside the app (on phones: opens in your PDF viewer). |

## Same progress on every device (Sync)

Press **Sync** in the top bar. Your progress is stored in a **private** GitHub repository that only you can see (`progress.json`), and every connected laptop, phone and tablet reads and writes it:

* syncs when the app opens, whenever it comes back on screen, when the device is back online, every minute while open, and 2–3 seconds after any change;
* grades, milestone ticks, file ticks, completed sections, every quiz attempt, an unfinished quiz, flashcard progress and study-timer sessions are shared (layout preferences such as open sections stay per device);
* changes made on two devices are merged item by item – the newest change wins (including un-ticking), quiz attempts from all devices are kept, and simultaneous saves are retried automatically;
* the access key is stored only on the device, sent only to GitHub, never put in Backup files, and can only reach that one private repository.

One-time setup (the Sync window shows these steps with links): create a private repository `ADA-progress` with a README → create a fine-grained token with access to only that repository and **Contents: Read and write** → paste username, repository and token into the Sync window on each device.

Without Sync, progress is still saved on the device after every change, and **Backup / Restore** can carry it to another device.

## Use it on your phone

The layout adapts to phones, tablets and desktops (tested at 360, 390, 768 and 1366 px wide). Host it with GitHub Pages (**Settings → Pages → Deploy from a branch → `main` / root**), open `https://<username>.github.io/ADA-degree-monitor/` on the phone and choose **Add to Home screen** – it then opens like an app and works offline.

## Privacy

* `personal/my-data.js` (index number and grades) is in `.gitignore` and is never uploaded.
* Credentials, other students' results, recordings and commercial textbooks are excluded from `materials/`.

## Updating the data

```bash
python tools/build_data.py "path/to/study/folder"   # subjects, tasks, timetable, materials list
python tools/quiz/build_quiz.py                      # quiz bank and Learn sections
python tools/cards/build_cards.py                    # flashcards
python tools/gen/build_gen.py                        # daily-paper question generators (+ z-table)
```
