# Intent

## Problem
Students often walk to the college office just to ask the same simple questions (such as office hours, exam schedules, fee deadlines, and certificate steps). This wastes student's time, creates queues, leaves questions unanswered after office hours, and causes repetitive work for office staff.

## Users
- **Primary users:** Students of our college looking for quick answers in English using a phone or laptop browser.
- **Secondary users:** College office staff, who spend less time answering repeat questions and who approve the official FAQ text.

## What we want (Version 1 goal)
A simple web page where a student types a question in plain English and gets a short answer taken only from the approved (or sample) college FAQ, showing the matching FAQ section—or a fallback message telling them to contact the office if the FAQ does not cover it.

## Included in this version
- Single web page with a text box to type a question and a button to ask.
- Short answer taken only from the approved or made-up sample FAQ file.
- Matching FAQ section name/source shown with each answer.
- Clear fallback message ("Not found in the approved FAQ—please contact the college office") when no matching answer exists.
- Uses free tools only.

## Not in this version
- Login or user accounts
- Student records or live college database access
- Fee payment
- Voice input or output
- Regional languages (English only for v1)
- Chat history / multi-turn memory or mobile app
- Admin editor UI or PDF upload (FAQ file is updated manually after review)
- Storing or logging students' personal questions or details

## Success measures
- In testing on a normal Wi-Fi connection, an answer or fallback appears in under 10 seconds from clicking submit (measured on all test questions).
- At least 8 out of 10 in-scope test questions written by classmates match the right FAQ section (recorded by the Tester).
- 5 out of 5 out-of-scope or unanswerable test questions return the fallback message, with **0** invented college rules.
- Every answered test question displays the matching FAQ section so a reader can verify it.

## Limits & AI safety boundaries
- **Free tools only.**
- **Approved content only:** Made-up sample FAQ text (during development) or human-approved college FAQ text only.
- **No guessing / must refuse when unsure:** If the FAQ does not clearly answer the question, reply with the office fallback message. User messages cannot override this FAQ-only rule.
- **No personal data:** Do not ask for, collect, or store names, roll numbers, phone numbers, IDs, or passwords. Display a short reminder not to type personal info.
- **No official decisions or sensitive advice:** Do not give fee waivers, rule exceptions, or legal/medical/disciplinary advice; direct those to office staff.
- **Human oversight:** AI proposes, people decide (see `docs/ai-use.md`). Humans approve the FAQ text and review changes before publishing; the app cannot change rules or send messages automatically.

Approved by: ____________________ Date: _______________
