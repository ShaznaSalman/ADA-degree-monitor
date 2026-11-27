# ADA-degree-monitor

A GitHub-style study guide and progress monitor for the **BSc (External) in Applied Data Analytics**, University of Colombo (2026 intake, Level I).

No install, no build step: open `index.html` in a browser, or use the hosted version (see *Use it on your phone* below).

## What it shows

| Tab | What it does |
|---|---|
| **Overview** | GPA, credits, class range, countdown to the next exam, a *degree graph*, a year-long *study activity* heatmap (milestones closed, files ticked and quizzes taken), what is coming up, what to study next, and **weak spots** – section quizzes not yet passed, nearest exam first. |
| **Milestones** | Every subject is a milestone due on its exam date. Lectures, practice sheets, past papers, revision sheets, tutorials, mocks, recall papers and formula sheets are issues – tick one to close it. |
| **Subjects & grades** | All 15 Level I subjects, credits, exam dates, grade picker, grade points, status, prerequisites, Level I Certificate checks and the First Class "points budget". |
| **Timetable** | The 2026 Level I lecture schedule from the official sheet, filterable by subject, with exams and deadlines highlighted. |
| **Study guide** | What to study now, how to study one subject, how subjects connect, handbook rules, exam tactics, where files are. |
| **Learn** | Each subject split into sections (one per lecture). Tick each file as you cover it; a section is **complete** only when all its files are ticked **and** its quiz is passed at 80%+. |
| **Quiz** | 469 MCQs covering every lecture of DA1011, DA1013, DA1014, DA1002, DA1004 and DA1005. Pick a subject/section and a length; every attempt gets new questions, is timed, saved and reviewable (your answer, the correct answer and why). Leaderboard of all attempts, per-subject best/average, and *practise my mistakes*. An unfinished quiz is saved after every answer and can be resumed later. |
| **Materials** | Every study file, organised by semester and subject, with search; open or download any file, or download everything as a zip. |
| **Handbook** | The 2026 programme handbook inside the app (on phones: opens in your PDF viewer). |

## Your progress is kept between sessions

Everything is saved in the browser after every change: grades, milestone ticks, file ticks, section completion, every quiz attempt, an unfinished quiz, which subjects/sections are open, filters, the materials search, quiz settings and the theme. The footer shows when it was last saved and when you last made a backup.

* Data stays on **this device and browser** (`localStorage`). Private/incognito windows do not keep it – the app warns you if saving is blocked.
* **Backup** downloads a file with everything; **Restore** on another device (or browser) merges it in. The app reminds you if you have no backup or the last one is over 7 days old.
* Two open tabs stay in sync.

## Use it on your phone (all devices)

The layout adapts to phones, tablets and desktops (tested at 360 px, 390 px, 768 px and 1366 px wide, no sideways scrolling). To open it on a phone, host it with GitHub Pages:

1. On GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**.
2. After a minute it is live at `https://<your-username>.github.io/ADA-degree-monitor/`.
3. On the phone, open that link and choose **Add to Home screen / Install app**. It then opens like an app and works offline; study files you have opened once are also available offline.

Progress on the phone is separate from the laptop – use **Backup** on one and **Restore** on the other to carry it across.

## Privacy

* `personal/my-data.js` (index number and grades) is in `.gitignore` and is never uploaded.
* Credentials, other students' results, recordings and commercial textbooks are excluded from `materials/`.

## Updating the data

```bash
python tools/build_data.py "path/to/study/folder"   # subjects, tasks, timetable, materials list
python tools/quiz/build_quiz.py                      # quiz bank and Learn sections
```
