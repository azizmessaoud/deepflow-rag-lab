# Instructor files live outside the workshop repo

The workshop repo is published as a public GitHub repository and GitHub Pages site, so anything inside it reaches students. The instructor pack, the facilitator solution notebook, the leaderboard spreadsheet and the slide speaker notes therefore stay in the parent `Desktop\rag` folder, never inside `deepflow-rag-workshop/`. The parent folder's own `.git` is left untouched, and nothing in it is pushed. We chose a separate location over keeping the files in the repo behind `.gitignore`, because a single `git add -A` (which `scripts/push.ps1` runs) or a removed ignore rule would publish the answer keys, and a published commit cannot be fully taken back.

## Consequences

- Facilitators get the answer keys from the parent folder, not from the site or repo.
