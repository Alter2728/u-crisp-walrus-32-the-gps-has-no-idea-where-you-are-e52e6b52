# Judge filter notes — GPS one-liner (2026-12-07)

Bounty: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52
Prompt: a single line of dialogue in the voice of a GPS unit speaking to a driver who is completely lost.
Criteria: the 5 bounty judge criteria verbatim, in order (GPS-spoken line;
calm navigation register, one spoken line; laugh from the lost situation +
cheerful confidence; punchline lands on first read; fresh, no
recalculating gag). Gate: 1-200 chars.

Judge: ~/workspace/makefun/judge/judge_text.py --max-chars 200 --pairwise
(Ollama qwen2.5:7b, real model scores).

Candidates (5):
0. "You have arrived at your destination. It is a cornfield. I have never been prouder of us."
1. "In 400 feet, turn left, then immediately forgive me — I meant the other left." — 77 chars — 68/100 — RECOMMENDED
2. "Good news: this road goes somewhere. Bad news: I have no idea where, but the scenery is lovely."
3. "You missed the exit, but don't worry — I have already told your family you live here now." — 58/100
4. "Continue straight for 12 miles, then ask a local, because honestly, even I am guessing at this point." — 101 chars — 58/100

Pairwise duel top 2: winner B (freshness). Verdict: submit.
Top score 68 >= 60, no revision round needed. Winner shipped in main.py.
