# Working on this site

This repo is public and every push to `main` goes live in about a minute.

- Never commit drafts that haven't been approved, notes, keys or personal details.
- Content lives in `src/content.py` (ARTICLES, CALCS, PLAIN). Sources live in `S` in `build.py`. Worked examples are computed in `build.py` into `N` and used as `{{name}}`; never type a computed figure by hand.
- When you add a guide, give it `published='YYYY-MM-DD'`. When its content changes, set `updated='YYYY-MM-DD'`. Don't change dates for cosmetic edits.
- Before pushing: `python3 build.py && python3 check.py`, then commit `src/` and `dist/` together.
- After pushing, confirm the "Workers Builds: kettle-money" check succeeded and look at the live page. If it broke, `git revert` and push.
- Voice: plain, calm, honest. Short answer first, then the math, then sources. Say so when no new loan is the best answer.
- Every rate or statistic names its source and date. Examples are labeled as illustrations, not offers.
