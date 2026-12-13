# Project instructions

## Purpose

- This repository is a long-lived canon corpus and a collection of executable models for the world of Eteryya.
- Preserve canonical meaning, chronology, terminology, and numerical values. Do not turn speculative fragments or archive material into canon.
- Keep all narrative, dialogue, thought, chapter, and canon-related text in Russian.

## Canonical sources

- Start with [00_КАНОН/README.md](../00_КАНОН/README.md) and [00_КАНОН/00_КАНОН_МАНИФЕСТ.md](../00_КАНОН/00_КАНОН_МАНИФЕСТ.md).
- For numerical calculations, use [00_КАНОН/CALCULUS_ETERIA.md](../00_КАНОН/CALCULUS_ETERIA.md) and [00_КАНОН/etheria_calculus.py](../00_КАНОН/etheria_calculus.py).
- Use [GLOSSARY.md](../GLOSSARY.md) for canonical terms and [CANON_CONFLICTS.md](../CANON_CONFLICTS.md) for known contradictions.
- Prefer consolidated documents over fragmented originals. Relevant root and category `README.md` files identify canonical and consolidated files.
- Treat `99_АРХИВ_ИСХОДНИКИ/` as historical material, never as a source to silently patch or reinterpret. Do not edit, move, or delete archive files unless the task explicitly requests archival cleanup.
- If sources disagree, preserve explicit `CANON-LOCKED` rules and the latest verified calculation. Stop and report the conflict instead of silently choosing or merging incompatible values.

## Repository structure

- `00_КАНОН/`: canon, manifests, constants, and calculators.
- `01_ГЕОГРАФИЯ/`: geography, maps, and routes.
- `02_ФИЗИКА/`: P³ geometry, astronomy, and physical models.
- `03_БИОФИЗИКА/`: physiology and races.
- `04_МАГИЯ/`: cultivation, spheres, and magic mechanics.
- `05_ЭКОНОМИКА/`: economy and institutions.
- `06_НАРРАТИВ/`: novels, chapters, characters, and dialogue.
- `07_ТЕХНОЛОГИИ/`: POLER, P3 engines, visualizers, modeling scripts, and prototypes.
- `08_МЕДИА/`: images, subtitles, audio, and EPUB media.
- `09_ЗАМЕТКИ/` and `10_ИССЛЕДОВАНИЯ/`: drafts and research, not primary canon.

## Lore invariants

- Use cycles for Eteryya age and calendar discussions; do not replace them with Earth years.
- The conversion is $K = 9/7$, so 14 cycles equal 18 Earth years.
- Use 18.67 Earth hours for an Eteryya rotation unless the task explicitly supersedes an established canon-locked rule.
- Preserve the P³/`RP³` topology, the shared Sun of Earth and Eteryya, and the 1.4 THz frederite mechanism when these concepts are relevant.
- Preserve major locked facts, including: the Siege of Abress is T-14; Olga is activated at T-22; Marta is 10–11 cycles at T-24; Ray's Sfera 6 is active from T-14; and Safe-Bio is stored rectally, not by the cheek.
- Do not invent replacement lore, names, numbers, or character behavior to resolve a gap. Mark missing canon explicitly and ask for a decision when the result depends on it.

## Implementation work

- Read the nearest `README.md` and existing implementation before adding or changing code.
- Make surgical changes. Keep original results, JSON schemas, and public functions stable unless the task explicitly changes them.
- Reuse existing scripts and modules. Do not create a second implementation for an existing P³, calculation, or modeling component.
- Follow existing Python style and Zig conventions. For Zig P3 code, account for Zig 0.13 compatibility from `07_ТЕХНОЛОГИИ/P3_Engine/build.zig`.
- Do not add dependencies or regenerate PDFs, EPUBs, media, or large artifacts unless required by the task.
- Never place generated outputs or temporary data in `99_АРХИВ_ИСХОДНИКИ/`.
- For narrative edits, preserve chapter structure and chronology; update the consolidated file and directly related canon references rather than copying edits into every duplicate or archive file.

## Verification

- Run the smallest relevant check for the changed surface.
- For P3 Engine changes:
  ```bash
  cd 07_ТЕХНОЛОГИИ/P3_Engine
  zig build test
  ```
- For an individual P3 module, use `zig build test-<module>` when the module has a test step.
- For Ouroboros modeling scripts, run the directly affected script from `07_ТЕХНОЛОГИИ/ouroboros_modeling/scripts/` and inspect its corresponding JSON under `results/`.
- For P3 visualizer Python changes, run the relevant module or the existing demo described by `07_ТЕХНОЛОГИИ/P3_Visualizer/README.md`.
- For Docker visualizer changes:
  ```bash
  cd 07_ТЕХНОЛОГИИ/P3_Visualizer
  docker compose up --build
  ```
- For canon numerical changes, run `python3 00_КАНОН/etheria_calculus.py` and compare the relevant values with `00_КАНОН/CALCULUS_ETERIA.md`.
- Report what was not run and why.

## POLER tool workflow

Use the installed POLER tools as instruments for retrieving, calculating, and carefully editing repository data. They do not establish canon or generate authoritative facts. Drafted prose and new lore remain proposals until the author accepts them. Preserve a second, source-level verification pass for every important claim.

### Choose the tool for the task

- **Repository retrieval and bounded reading:** prefer `poler harvest <path> "<query>" markdown -c <n>` and `poler view <file> --lines <start>..<end>`. Use `poler grep` for exact literal or regex checks. `poler-cli` is invoked as `poler`; it supersedes legacy `poler-harvest` when its subcommands fit. Keep `poler-harvest` as a compatibility/fallback tool, not as a separate source of truth.
- **Relations and impact:** use `poler-engine <path> --impact "<symbol>" --format ai-json`, `feed` for a focused context packet, and graph/resonance search to discover candidate sources. A score, relation, summary, or empty result is retrieval output—not proof that a claim is true or absent.
- **Calculations:** use `poler-engine --exec 'calc <expression>' --json` for independent calculation and dimensional checks. For Eteryya canon numbers, the source of truth remains `00_КАНОН/etheria_calculus.py` and `00_КАНОН/CALCULUS_ETERIA.md`; compare results and report any discrepancy rather than silently choosing one.
- **Editing:** for small surgical changes follow the repository editing rules and use `apply_patch`. For large files or piece-table operations, inspect `poler edit --schema`, use the `poler edit` JSON interface, and review `piece_diff`/dry-run output before saving. Use the `poler-edit-qt` GUI only when a graphical session is available and appropriate; in headless Codespaces use its core or `poler edit`. Do not launch a licensed GUI merely to test it if doing so could start a trial.
- **Legacy editor/core:** use `poler-edit-core --help` and its actual supported CLI; do not assume every schema or operation is identical to the newer `poler edit` interface.

### Source verification and safe edits

1. Treat search results as leads. Open the exact source passage with a bounded view; record its path, section/line, date/version, and status (locked canon, consolidated canon, narrative draft, working plan, archive, or research).
2. Cross-check important lore against the nearest consolidated/canonical source and known-conflict register. A working map or a scene can establish that a phrase exists without making it a global rule. Distinguish homonyms and near-synonyms exactly (for example, counterfeit **серяки** are not automatically **свинцовые боны**).
3. Never interpret “no hits” as proof of absence. Retry with simpler terms/variants, check likely alternate names and related documents, then state the search scope and uncertainty.
4. Do not invent missing values, currency properties, chronology, identities, or causal explanations. Ask the author when a decision changes meaning. Keep narrative prose in Russian and mark unapproved additions as proposals.
5. Before saving edits, confirm exact unique matches and preview the diff. Afterward, reread the edited passage, check whitespace, and inspect `git status`; never edit archive sources unless explicitly requested.
6. For very large files, use POLER piece-table/streaming operations (`poler edit`, `poler-edit-core`, or `poler-edit-qt` when a GUI is available). Do not try to load the entire file into the chat context: the tool can open and operate on it independently of model-context size. Read only the spans needed to reason, make exact edits through the editor, and verify the resulting diff/save. Do not claim a specific maximum size or performance figure unless measured with the installed version.

### Tool availability

The local `poler`/`poler-engine`/`poler-edit-core` binaries do not automatically become MCP tools in the chat. Use their CLI interfaces when available; use MCP only when the host has explicitly exposed that server and its tools. Never put tokens or credentials into command URLs, shell history, repository files, or chat.
