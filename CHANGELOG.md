# Changelog

All notable changes to the `modello-di-gioco-4231` skill. Versions follow
[semantic versioning](https://semver.org/): a new minor version adds features, a patch fixes.

## [1.6.4] - 2026-12-26

### Added
- Sources: the README ("Where the method comes from", in English and Italian) and the top of
  `references/linguaggio-comune.md` name the authors whose vocabulary the method uses:
  R. Verheijen, R. Marić and M. Lucassen, with J. Tamboer, F. Seirul·lo and J. Couto Reis.

### Changed
- README animations, demo video and social preview image: the closing line shows the new subtitle of
  the book (*The Game Model* in the English animation).

## [1.6.3] - 2026-12-26

### Fixed
- Tension day: the space is about 150 m² per player, no longer under 80, as in the book. The drill
  table, the weeks, the match-analysis module and two example answers follow it.
- 3-session week: the minutes now include changeovers, water and explanations.
- 2-session week: speed comes before duration, while the legs are fresh. The note no longer says
  that the book has no 2-session week.

### Changed
- English answers count the days from matchday (MD+2, MD-1), as in *The Game Model*; Italian
  answers keep G+2, G-1.
- One table and some sentences that were too close to the wording of the book are rewritten.

### Added
- Behaviour tests on the space of the tension block, in English and Italian.

## [1.6.2] - 2026-12-26

### Changed
- The book has a new subtitle. The closing line of every card, the example answers, the example
  boards and the checks now use it; English answers cite the English edition, *The Game Model*.
- README: the note about the free version announces the book, no longer a complete edition of the skill.

## [1.6.1] - 2026-12-24

### Added
- Guides for Gemini and ChatGPT in `docs/guides/` (English and Italian), with a three-file pack
  for ChatGPT accounts that cannot upload skills, and a version for Gemini without the tactical
  boards, because Gemini refuses skills that contain a script.
  Both guides follow a test with a free account; uploading the skill to ChatGPT is still untested.

### Changed
- Interactive board: the side without the ball no longer stands still. Its block slides with the
  ball, the closest dot goes towards the ball carrier and the dots left behind run back. No arrows
  or labels are added, existing JSON boards need no change, and `"react": false` switches it off.

## [1.6.0] - 2026-12-19

### Added
- README: a note that this is the free version, with a complete edition planned
  alongside the book, and a Substack link to be notified.
- Install from claude.ai (web and desktop app) with the skill-only zip of each release.
- One-line install with `npx skills add Boss19811/modello-di-gioco-4231`, and a Claude Code
  plugin marketplace (`.claude-plugin/`).
- Paths for Codex, Gemini CLI, OpenCode and Amp in the installation table.
- Drill cards: an **Equipment** line and a **With 2 fewer / 2 more** line (Italian: «Materiale»,
  «Con 2 in meno / 2 in più»).
- Optional team file (`assets/squadra.md`): the skill reads `squadra.md` or `team.md` and asks
  fewer questions.
- Generic season map (`references/mappa-stagione.md`), an adaptation of the skill.
- Privacy, minors and health rules in the skill and in the README.
- "Where the method comes from" section in the README.
- Behaviour tests in `evals/` for `claude plugin eval`, and `tools/check_answer.py`, which
  checks a saved answer against the skill's rules. `check_repo.py` now also checks the example
  answers, the plugin files and this changelog.
- Release workflow: pushing a `v*` tag builds the skill-only zip and publishes a GitHub release.
- CONTRIBUTING, issue templates, social preview image, short demo video.

### Changed
- Themed matches describe the next opponent's shape and rules of one side, never who plays as
  the opponent (examples updated).

## [1.5.0] - 2026-12-19

### Added
- Match analysis and opponent adaptation (`references/analisi-partita-e-avversario.md`): a
  compact two-line input, symptom → solution → day table, corrective week, counter-moves,
  absences and rotation.
- Interactive board: touch dragging on tablets and phones, bib colour selector for each team,
  Undo button.

## [1.4.0] - 2026-12-18

### Added
- Interactive board: "one step" and Print buttons; `--sheet` writes one printable page with all
  the boards; several files and globs in one run; title-length check.
- Animated boards at the top of the README (English and Italian).

### Changed
- Neutral colour names in board legends; wording on original drills, goalkeepers without a
  goalkeeper coach and the game-plan walk-through.

## [1.3.2] - 2026-12-18

### Added
- Geometric checks of every board (overlaps, covered numbers, hidden arrowheads, runs that move
  nobody, player counts) with `--check` and `--strict`.
- `tools/check_repo.py` and the GitHub workflow that runs it at every push.

## [1.3.1] - 2026-12-18

### Added
- Animated runs and dribbles on drill boards (unlabelled dots, at most three).

## [1.3.0] - 2026-12-17

### Added
- Tactical board: `scripts/lavagna.py` writes a static SVG and an interactive HTML board.

## [1.2.0] - 2026-12-17

### Changed
- External review applied: block formats, closing-line reminders, filled-in example card,
  minutes sums, odd numbers, assumed category, role codes never in drill card fields.

## [1.1.0] - 2026-12-15

### Added
- Professional teams: 5-session week with the Wednesday double session.

## [1.0.0] - 2026-12-15

- First release: skill, references, Italian reading copy, bilingual README, CC BY-NC-ND 4.0.
