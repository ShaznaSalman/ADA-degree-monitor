# ADA-degree-monitor

A small, GitHub-style study guide and progress monitor for the **BSc (External) in Applied Data Analytics**, University of Colombo (2026 intake, Level I).

No install, no build step: open `index.html` in a browser.

## What it shows

| Tab | What it does |
|---|---|
| **Overview** | GPA, credits, class range, countdown to the next exam, a *degree graph* (every subject is a commit on the Level I branch), a year-long *study activity* heatmap, what is coming up and what to study next. |
| **Milestones** | Every subject is a milestone due on its exam date. Lectures, lecturer practice sheets, past papers, revision sheets, tutorials and mock papers are issues - tick one to close it. Progress bars fill as you go. |
| **Subjects & grades** | All 15 Level I subjects by semester and part, credits, exam date, grade picker, grade points, status, prerequisites. Level I Certificate checks and the First Class "points budget". |
| **Timetable** | The 2026 Level I lecture schedule, read from the official sheet, filterable by subject, with exams and deadlines highlighted. |
| **Study guide** | What to study now, how to study one subject, how the subjects connect, the handbook rules that matter, exam tactics. |

## Privacy

* Progress (grades, closed tasks, theme) is stored **in your browser only** (`localStorage`). Use **Backup** / **Restore** to move it between devices.
* `personal/my-data.js` (index number and grades) is in `.gitignore` and is never uploaded.
* No study PDFs are in this repository - only their titles, used as task names.

## Updating the data

```bash
python tools/build_data.py "path/to/study/folder"
```

Rebuilds `data/degree.js` (subjects and tasks from the study folder) and `data/timetable.js` (from the public lecture-schedule sheet).
